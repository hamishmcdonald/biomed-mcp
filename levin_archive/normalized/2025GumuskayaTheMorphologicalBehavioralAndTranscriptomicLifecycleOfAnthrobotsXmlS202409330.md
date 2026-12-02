---
title: "The Morphological, Behavioral, and Transcriptomic Life Cycle of Anthrobots"
year: "2025"
doi: "10.1002/advs.202409330"
source_format: "xml"
source_path: "levin_archive\papers\2025GumuskayaTheMorphologicalBehavioralAndTranscriptomicLifecycleOf.xml"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---

# The Morphological, Behavioral, and Transcriptomic Life Cycle of Anthrobots

## Abstract

Fascinating aspects of morphogenetic and behavioral plasticity of living material are revealed by novel constructs that self‐construct from genetically wild‐type cells. Anthrobots arise from cultured adult human airway epithelial cells, developing, becoming self‐motile, and acquiring neural repair capabilities without exogenous genetic circuits or inorganic scaffolds. Progress in bioengineering and regenerative medicine depends on developing a predictive understanding of collective cell behavior in novel circumstances. Toward that end, here a number of life cycle properties of Anthrobots, including their morphogenesis, maturation, and demise, are quantitatively characterized. A self‐healing capacity and a remarkable reduction of epigenetic age upon morphogenesis are uncovered. Transcriptomic analysis reveals that assembling into Anthrobots drives a massive remodeling of gene expression relative to their cellular source, including several embryonic patterning genes, and a shift toward more evolutionarily ancient gene expression. These data reveal new aspects of engineered multicellular configurations, in which wild‐type adult human cells self‐assemble into an active living construct with its own distinct transcriptome, morphogenesis, and life history.

## Introduction

Biobots have significant potential to impact discovery in biology, biomedical engineering, and biomedicine, emerging as a unique blend of biological and robotic concepts. Their relevance broadly falls across 3 categories. First, they contribute to basic evolutionary, cell, and developmental biology by revealing the developmental plasticity of cellular and tissue‐level morphogenesis in novel contexts, which are not apparent from stereotypical wild‐type development. Second, they can be used as a sandbox for bioengineering, active matter, and synthetic morphology efforts to understand the rules of self‐assembly of living materials for creation of novel synthetic living machines.[
{{cite key="advs11772-bib-0001" doi="10.1016/j.stemcr.2021.04.007" pmid="33979593" label="1." text="1."}}
] Finally, they show promise as a technology for sensing and delivery of stimuli and cargo in vivo, in biomedical settings.[
{{cite key="advs11772-bib-0002" doi="10.1007/s00280-024-04747-4" pmid="39754614" label="2." text="2."}}
]

Biobots can be categorized into three types: noncellular biobots, hybrid biobots, and fully cellular biobots.[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] Noncellular biobots are entirely robotic but inspired by biological forms or behaviors. Examples include Wehner et al.’s fully autonomous soft “octobot,”[
{{cite key="advs11772-bib-0004" doi="10.1038/nature19100" pmid="27558065" label="4." text="4."}}
] Ze et al.’s origami millibots,[
{{cite key="advs11772-bib-0005" doi="10.1038/s41467-022-30802-w" pmid="35701405" label="5." text="5."}}
] Dillinger et al.’s micrometer‐scale ciliary biobots,[
{{cite key="advs11772-bib-0006" doi="10.1038/s41467-021-26607-y" pmid="34753910" label="6." text="6."}}
] Miskin et al.’s electromicroscopic robots,[
{{cite key="advs11772-bib-0007" doi="10.1038/s41586-020-2626-9" pmid="32848225" label="7." text="7."}}
] and several others[
{{cite key="advs11772-bib-0007" doi="10.1038/s41586-020-2626-9" pmid="32848225" label="7." text="7."}}, {{cite key="advs11772-bib-0008" doi="10.1038/nature25443" pmid="29364873" label="8." text="8."}}
] that can be controlled via magnetic, ultrasonic, or electrochemical actuation. A prime feature of noncellular biobots is their reductionist design approach, which seeks full control over structure and behavior. Hybrid biobots, a combination of biological and inanimate components,[
{{cite key="advs11772-bib-0009" doi="10.1063/5.0014918" pmid="32596624" label="9." text="9."}}
] are exemplified by Nawroth et al.’s 2012 tissue‐engineered jellyfish[
{{cite key="advs11772-bib-0010" doi="10.1038/nbt.2269" pmid="22820316" label="10." text="10."}}
] as well as Park et al.’s 2016 biohybrid ray.[
{{cite key="advs11772-bib-0011" doi="10.1126/science.aaf4292" pmid="27387948" label="11." text="11."}}
] These and other following examples of biobots[
{{cite key="advs11772-bib-0007" doi="10.1038/s41586-020-2626-9" pmid="32848225" label="7." text="7."}}, {{cite key="advs11772-bib-0009" doi="10.1063/5.0014918" pmid="32596624" label="9." text="9."}}, {{cite key="advs11772-bib-0010" doi="10.1038/nbt.2269" pmid="22820316" label="10." text="10."}}, {{cite key="advs11772-bib-0011" doi="10.1126/science.aaf4292" pmid="27387948" label="11." text="11."}}, {{cite key="advs11772-bib-0012" doi="10.1073/pnas.1516139113" pmid="26976577" label="12." text="12."}}
] integrate specialized tissues (e.g., muscle) with inert scaffolds, e.g., Polydimethylsiloxane (PDMS) gels, leveraging this synergy to drive form and function. By contrast, fully cellular biobots do not use inanimate material to shape and support the structure and resulting function, instead relying solely on the inherent capacity of biological cells to autonomously adopt new forms and functions, such as self‐motility. The first examples of these fully cellular biobots were Blackiston et al.’s different types of Xenobots,[
{{cite key="advs11772-bib-0013" doi="10.1126/scirobotics.abf1571" pmid="34043553" label="13." text="13."}}
] self‐motile ciliated spheroids derived from frog embryo cells. These bots were followed by Gumuskaya et al.’s first fully cellular human‐derived nonembryonic biobots in 2023, dubbed “Anthrobots.”[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
]

Anthrobots are self‐constructing fully cellular biobots derived from human tracheal epithelia by reprogramming the development of an airway organoid. Airway organoids are 3D structures grown in vitro that mimic the architecture and function of the human airway.[
{{cite key="advs11772-bib-0014" doi="10.1242/dev.140103" pmid="28292845" label="14." text="14."}}
] These organoids can derive from multiple sources, including stem cells, normal human bronchial epithelial cells (NHBEs), and human donors. Airway organoids are commonly characterized by their ability to replicate the cellular diversity of the airway epithelium, including ciliated cells, goblet cells, and basal cells. They exhibit key functional properties of the airway, such as mucus production, ciliary beating, and response to external stimuli, making them accurate models for studying respiratory physiology and pathophysiology—or, in our case, ciliated synthetic biological constructs. The main difference between Anthrobots and airway organoids is that while the primary goal of the organoids is to recapitulate the native tissue architecture and physiology, Anthrobots and other biobots demonstrate new living form and function that is not explored by evolution but is useful for engineering purposes. They are used not only to make useful synthetic living machines but also to explore motility‐enabled behavior that reveals plasticity and emergent features not apparent in organoid assays but may be of relevance to studies of evolution of behavior in basal forms of life and the emerging field of diverse (nonneural) intelligence.[
{{cite key="advs11772-bib-0015" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="15." text="15."}}
]

During maturation, various environmental cues can guide airway organoids toward certain morphologies, of which one of the most relevant is the topology of the cell's apicobasal polarity; this is important because active structures known as cilia form on the cells’ apical surface, and these can be oriented toward the inside of the sphere or the outside. By maintaining cell aggregates in growth media and Matrigel, airway organoids will develop a membrane with its apical (ciliated) surface facing inward. However, an apical‐out phenotype has recently been shown, resulting in cilia covering the exterior of the organoids. This phenotype has been accomplished using a variety of techniques, including air–liquid interfaces (ALI) with cells embedded in collagen,[
{{cite key="advs11772-bib-0016" doi="10.1152/ajplung.00536.2020" pmid="35080188" label="16." text="16."}}
] microwells that mold individual cell aggregates,[
{{cite key="advs11772-bib-0017" doi="10.1038/s41598-022-11700-z" pmid="35538146" label="17." text="17."}}
] U‐bottom wells without any extracellular matrix present,[
{{cite key="advs11772-bib-0018" doi="10.1016/j.isci.2022.104730" pmid="35942088" label="18." text="18."}}
] as well as in the case of Anthrobots, by way of sudden environmental phase shift from a semisolid to a liquid state.[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] All these different approaches can trigger bronchial epithelium samples from humans to spontaneously form ciliated spheroids with self‐motility.

Anthrobots acquire shapes and behaviors quite different from any stage of human development or organogenesis; thus, they represent a fascinating opportunity to study the form and function of a new living configuration that had never been the subject of evolutionary selection in this form factor. Learning to predict and exploit emergent functionality of cellular materials is of critical importance to developing rational control in bioengineering and regenerative medicine contexts; Anthrobots are a new model system in which our nascent ability to predict novel life functions can be improved, specifically using an adult human cell source to study how much of the plasticity remains and can be functionally recovered in nonembryonic, complex life forms. Such synthetic examples of life are also interesting model systems from the perspective of evolutionary developmental biology and exobiology, as they are a unique context in which to understand “life as it could be,” as they differ from any known naturally evolved organism. Finally, because their morphogenesis and behavior are emergent in the context of wild‐type human cells, and not under control of exogenous synthetic circuits, molecular reprogramming factors, or nanomaterials, they can teach us much about the plasticity of the molecular hardware encoded by the genome.

Past work[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] characterized Anthrobots’ shape, motility, and most strikingly, ability to induce repair in neural wounds in vitro. However, many aspects of their life history remained unknown, including the details of their formation process, the dynamics of their maturation and death, and their ability to respond to mechanical damage (regenerative capacity, as occurs in numerous organisms). While the bots come from adult (including elderly) donors, we wondered what their age was: could the process of morphogenesis reverse the clock? Epigenetic clock analysis[
{{cite key="advs11772-bib-0019" doi="10.1186/gb-2013-14-10-r115" pmid="24138928" label="19." text="19."}}
] revealed a significant reduction of age in the bots compared to their cellular source.

We also sought to characterize their transcriptome. While others study airway organoids as a model of human in vivo biology, we pursued a complementary perspective: as a new type of creature navigating an environment for which it was not directly selected, what genes would it express? We found massive alterations in the transcriptome of Anthrobots compared to their cells of origin, notably the upregulation of evolutionarily ancient genes. This reveals unexpected ways in which emergent morphogenesis regulates gene expression, including the appearance of embryonic patterning genes despite the adult origin of the cells and lack of genomic editing or transgenes. Taken together, these data shed light onto the natural history, at the molecular, cellular, tissue, physiological, and behavioral levels, of this novel synthetic architecture.

## Results

## Anthrobots Have Three Different Developmental Fates

We first wanted to learn more about Anthrobots' self‐construction process and specifically investigated whether this process unfolds through a single path or whether there are different ways for Anthrobots to self‐construct as embedded in Matrigel, which may shine light onto their emergent morphological and behavioral differences.[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] To this end, we collected microscopy images of 28 Anthrobots every 2 days to track their growth in Matrigel throughout a 14 days developmental process. We analyzed these time‐course data through three major metrics: number of cellular collisions (“merge_events”), final spheroid area (“fin_area”), and the average standard deviation of area across the entire growth process (“sd_area”), as shown in **Figure**
**1**A. When this 3D data cloud was clustered with the WardD2 unsupervised clustering algorithm, we observed the emergence of three statistically orthogonal (Figure 1B) groups, each representing an Anthrobot growth type, which we named as dormant, merger expander, and monoclonal expander. The dormant typology consists of progenitor cells that start out as individual cells and never proliferate and develop into a multicellular spheroid (Figure 1C,c‐1). The merger expanders consist of the spheroids that result from the merging of one or multiple spheroids, each expanding from single cells through cellular proliferation (Figure 1C,c‐2). Finally, the monoclonal expanders are multicellular spheroids that can be tracked to a single ancestral cell (Figure 1C,c‐3). These classes are statistically distinct (as determined by the unsupervised WardD2 algorithm, *p* < 0.01). Thus, we conclude that Anthrobots have three different developmental fates.

## Anthrobots Exhibit a Highly Altered, More Ancient, Transcriptome Including Upregulation of Embryonic Patterning Genes

Anthrobots undergo morphogenesis into a unique functional form despite their completely wild‐type human genome. What genes do Anthrobots express, and how do they compare to those of their parent tissue (airway epithelium) or to human embryos? To understand the plasticity of cell groups in the absence of genomic editing, we next sought to characterize their transcriptome. We first performed RNA‐seq on progenitor cells and day 0 Anthrobots (**Figure**
**2**A), and computationally identified differentially expressed genes (DEGs) that were unique to Anthrobots. Biological replicates of the samples clustered tightly, but showed very clear separation between the source cells and Anthrobots (Figure 2B). Remarkably, plotting the transcripts with a strict cutoff (log2 FC > 4) for significance revealed massive remodeling of the transcriptome (Figure 2C). Out of 22 518 transcripts, 8992 showed significant up‐ or downregulation. Thus, becoming an Anthrobot has a major effect on the expressed genetic information.

Anthrobots self‐assemble, but they are made of adult, not embryonic, cells. Does this process involve any transcriptional programs normally driving embryonic development? We applied pathway analysis through the Gene Ontology (GO) database[
{{cite key="advs11772-bib-0020" doi="10.1093/nar/gkh036" pmid="14681407" label="20." text="20."}}
] and found that the “embryonic patterning” gene category was highly represented when Anthrobot DEGs were compared to transcriptomic data of a human morula. We found that 13.4% of the overexpressed genes in Day0 bots compared to progenitor cells are genes activated at the morula stage. In addition, we found an enrichment in “multicellular organism development” (*p* < 0.005). We conclude that the formation of Anthrobots involves the activation of some embryonic transcriptional programs.

While Anthrobots appear to be spherically symmetric, and their source cells originate from the endodermal lineage, the embryonic‐like transcriptional signature led us to ask whether they expressed any embryonic markers of axial patterning[
{{cite key="advs11772-bib-0021" doi="10.1016/s0092-8674(00)80560-7" pmid="9988215" label="21." text="21."}}
] and germ layer formation[
{{cite key="advs11772-bib-0022" pmid="32119281" label="22." text="22."}}
] (Figure 2D). We observed the differential expression of both endoderm‐driver genes like Forkhead Box A1 (*FOXA1*) and Forkhead Box A2 (*FOXA2*)[
{{cite key="advs11772-bib-0023" doi="10.1074/jbc.M414122200" pmid="15668254" label="23." text="23."}}
] as well as mesoderm drivers such as Forkhead Box C1 (*FOXC1*)[
{{cite key="advs11772-bib-0024" doi="10.1016/j.ydbio.2004.03.034" pmid="15196959" label="24." text="24."}}
] and Bone Morphogenetic Protein 7 (*BMP7*)[
{{cite key="advs11772-bib-0025" doi="10.3389/fcell.2021.799772" pmid="35036406" label="25." text="25."}}
] in the earlier phase of the developmental process from progenitor cells to a 3D Anthrobot precursor spheroid. Key genes associated with ectoderm formation, such as Forkhead Box P2 (*FOXP2*),[
{{cite key="advs11772-bib-0026" doi="10.1073/pnas.1002077107" pmid="20643952" label="26." text="26."}}
] were not yet upregulated. Furthermore, while *BMP7*,[
{{cite key="advs11772-bib-0025" doi="10.3389/fcell.2021.799772" pmid="35036406" label="25." text="25."}}
] which is also a marker of dorsal–ventral (DV) patterning, as well as the Homeobox Gene Expressed in ES Cells (*HESX*),[
{{cite key="advs11772-bib-0027" doi="10.1242/dev.02829" pmid="17360769" label="27." text="27."}}
] driver of anterior–posterior (AP) patterning, were seen to be upregulated in this stage, Sonic Hedgehog (*SHH*),[
{{cite key="advs11772-bib-0028" doi="10.1016/s0092-8674(00)81143-5" pmid="9546389" label="28." text="28."}}
] driver of left–right (LR) patterning, remained silenced. These findings indicate that Anthrobots, although not initiated from embryonic cells, demonstrate some molecular hallmarks of embryonic development as they display transcriptomic signatures that align with endoderm and mesoderm induction, as well as DV and AP patterning during this initial developmental stage, while the ectoderm genes, along with a LR patterning marker continuing to stay downregulated.

Next, we wondered whether the global transcriptomic changes associated with Anthrobot formation were associated with any phylogenetic shifts. To understand the age distribution of DEGs in Anthrobots under various conditions, we conducted a phylostratigraphic analysis[
{{cite key="advs11772-bib-0029" doi="10.1016/j.tig.2007.08.014" pmid="18029048" label="29." text="29."}}
] (see also Supplement S1 in the Supporting Information), which revealed important differences in the expression of ancient genes across conditions. We found that progenitor cells express 3812 and 1360 genes, respectively, in the evolutionary ages “All living organisms” and *Eukaryota*. For Day 0 and Day 10 bots, it is, respectively, 3987 and 1375, and 4004 and 1398 genes that are expressed in these two evolutionary ages. Thus, we observed an increase in the genetic expression for unicellular genes ranging from 175 to 209 genes in the category “All living organisms” age and from 15 to 38 in *Eukaryota* genes (see Figure 2E). In addition, we observed that this effect is even more pronounced when we analyzed the DEGs between the anthrobots and their progenitor cells. Indeed, in the “Day0 Bots versus Progenitor Cells” and “Day10 Bots versus Progenitor Cells” conditions, we observed, respectively, 429 and 602 overexpressed genes (logFC > 2) for “All living organisms” evolutionary age and 93 and 107 overexpressed genes (log fold change (FC) > 2) in the *Eukaryota* evolutionary age (see Figure 2F).

Thus, phylostratigraphic analysis reveals that in addition to their transcriptome becoming more similar to that of embryos (moving backward in an ontogenetic sense), they also shift toward more ancient gene expression (moving backward in a phylogenetic sense).

## Anthrobots Display Different Modes of Eversion during Their Self‐Assembly and Morphogenesis

Anthrobots undergo eversion as they mature, which brings the cilia into an outward‐facing orientation.[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] To better characterize this process (Figure 1A), we next investigated whether this process unfolds through a single behavioral pattern or whether there are different paths for Anthrobots to undergo eversion upon their dissolution from Matrigel. We collected time‐lapse microscopy images from 27 Anthrobots during the first 48 h upon their dissolution from Matrigel with the goal of ascertaining its behavior over its entire trajectory. We analyzed these time course data (**Figure**
**3**A) through a principal components analysis (PCA) composed of 14 axes featuring major metrics: the mean, median, and standard deviation of the angular speed, linear distance, heading and linear speed, as well as the movement straightness and gyration. When this 3D data cloud was clustered using the WardD2 unsupervised clustering algorithm, we observed two statistically orthogonal (Figure 3B) groups, each representing a distinct Anthrobot behavior during the eversion process, which we called displacers and statics (Figure 3C). The main distinguishing factor between these two different modes of eversion is the fact that while one group (group#1: displacers) consists of bots that show some degree of motility during the eversion process (Figure 3D‐1), the other group (group #2: static bots) show no motility during this process (Figure 3D‐2). Displacement during eversion is a surprising behavior given Anthrobot motility is generated by ciliary activity, which only surfaces at the end of the eversion process. This unexpected behavior, which may be due to some bots’ ability to displace mid‐eversion, thanks to partial localization of ciliated cells in the bot surface could grant Anthrobots with new capabilities, such as efficient engulfment of agents of interest in the environment, (e.g., particles, filament, or debris), as shown in Figure 3E.

## Late‐Stage Anthrobots Express Markers of Maturing Embryonic Development despite Their Adult Tissue Origin

Having characterized morphogenetic rearrangements in the maturing Anthrobots, we next sought to better understand the transcriptomic landscape of this synthetic self‐assembly process, as day 0 Anthrobots progress toward day 10 Anthrobots. RNA‐seq analysis (**Figure**
**4**A) revealed significant differences (Figure 4B) that show significant changes (Figure 4C) in the expression of *FOXA1*, *FOXA2*, Fibroblast Growth Factor 8 (*FGF8*), *FOXP2*, Homeobox Gene Expressed in ES Cells 1 (*HESX1*), *SHH* genes – a further remodeling of gene expression past the initial changes compared to their tissue of origin (Figure 2). We conclude that Anthrobots undergo a second massive transcriptomic rearrangement, during their maturation.

Although the Anthrobots are made of adult human donor cells, they undergo significant morphogenetic processes, which raised the question of whether they expressed any genes associated with embryonic development despite their advanced age. The genes we were especially interested in were those involved in germ layer specification and establishment of primary body axes (Figure 4D). In this middle stage of Anthrobot development from day 0 to day 10, we observed no considerable change in the expression of endoderm‐associated genes such as *FOXA1* and *FOXA2*, as well as a downregulation of mesoderm‐driver genes such as *FOXC1*,[
{{cite key="advs11772-bib-0024" doi="10.1016/j.ydbio.2004.03.034" pmid="15196959" label="24." text="24."}}
]
*BMP7*.[
{{cite key="advs11772-bib-0025" doi="10.3389/fcell.2021.799772" pmid="35036406" label="25." text="25."}}
] We did, however, find upregulation of the key genes associated with ectoderm such as *FOXP2*
[
{{cite key="advs11772-bib-0026" doi="10.1073/pnas.1002077107" pmid="20643952" label="26." text="26."}}
] in day 10 bots. Furthermore, *HESX11*,[
{{cite key="advs11772-bib-0027" doi="10.1242/dev.02829" pmid="17360769" label="27." text="27."}}
] a gene involved in anterior–posterior differentiation, becomes further upregulated in day 10 Anthrobots as well. Likewise, a key regulator of left–right patterning and neurogenesis – *SHH*
[
{{cite key="advs11772-bib-0028" doi="10.1016/s0092-8674(00)81143-5" pmid="9546389" label="28." text="28."}}
] – which had been silent throughout earlier stages of Anthrobot formation, also gets upregulated at this later stage. Taken together, these findings indicate that Anthrobots, although not initiated from embryonic cells, demonstrate molecular hallmarks of embryonic development as they mature, including transcriptomic signatures associated with the mesoderm to ectoderm transition, as well as anterior–posterior and left–right patterning.

## Anthrobots Display Robust Behavioral Longevity and Reversal of Epigenetic Age

Having characterized the morphological and transcriptomic changes in developing and maturing Anthrobot populations, we next sought to characterize their aging profile. We collected weekly motility data from an arbitrarily chosen subset of Anthrobots to better understand behavioral profiles over time. The weekly counts of baseline behavioral activity, defined as any cilia‐induced movement, exhibited consistent levels (**Figure**
**5**A) despite the declining population. Anthrobots approaching weeks 4–8 in their life cycle experience visible structural degradation (Figure 5B; refer to **Figure**
**6** for a more comprehensive analysis). However, the frequency of motile behavior among intact bots at any given time remains steady, indicating bots do not cease their movement as they age, but only stop when they die – we found no evidence of an increasing elderly, fully immobile phase of life.

These living constructs underwent spontaneous morphogenesis and massive transcriptional remodeling with some embryonic signatures but were made of adult patients’ cells. What is their actual age? We decided to use human methylation aging clocks[
{{cite key="advs11772-bib-0019" doi="10.1186/gb-2013-14-10-r115" pmid="24138928" label="19." text="19."}}
] to better understand the impact of the Anthrobot life cycle on the age of the cells comprising them (Figure 5C). The experiment involved the use of cells from a 21 years old donor to create two sets of Anthrobots, aged 10 and 25 days, respectively. Methylation clock analysis was conducted to determine the tissue age of passage 1 primary cells, yielding a calculated tissue age of 25 years based on mean values. Remarkably, comparative analysis against the donor's recorded age and that of the cells revealed a substantial reversal in the methylation clock upon differentiation into Anthrobots. Specifically, the 10 days old Anthrobots displayed a mean age of 18.7 years, while the 25 days old Anthrobots exhibited a mean age of 20 years. These results suggest that the Anthrobots underwent a reversal in biological age – the process of development into bots reduced their epigenetic age by 25%.

## Anthrobots Self‐Repair after Mechanical Damage

Finally, we asked whether Anthrobots had the capacity to repair after damage, and if so, given that this was not a normal human target morphology for any endogenous tissue or organ, what shape would they repair to? In order to test morphogenetic robustness, we damaged Anthrobots with a hypodermic needle and collected time‐lapse videos to characterize the response (Figure 5D and Video S1 (Supporting Information)). We observed that within the first 10–20 min of damage, the Anthrobots flex, and slowly return to the original shape they were in prior to the damage. The majority of structural recovery is owed to this immediate attempt to return to the original shape. Following this immediate damage recovery, we continued imaging the damaged bots through long‐term time‐lapse over the course of 48–72 h and observed no further “healing” or return to original shape beyond what they had recovered in the first 20 min. Furthermore, we observed that Anthrobots separated into two halves by the needle do not return to a single shape by the end of the 72 h; they remain distinct bodies. However, the initial flexing is present in the first 20 min postdamage.

Out of the 23 Anthrobots that were time‐lapsed immediately after being damaged, 16 showed recovery to their original spheroid shape, and 6 remained at an intermediate state (not fully indistinguishable from their original shape). One Anthrobot clearly did not show any recovery. Anthrobots showed no further recovery during a longer 72 h time‐lapse, and if they suffered a separation or a split during this period, they did not reform into a single whole but stayed in distinct pieces.

## Regardless of Initial Size, Anthrobots Degrade at a Steady Rate, Resulting in Large Bots Living Longer

Anthrobots begin to degrade as they age, shrinking in size and losing displacement ability.[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] To better characterize Anthrobot aging and degradation, we next investigated whether this process unfolds through a single behavioral pattern or whether there are different paths for Anthrobots to degrade. We collected time‐lapse microscopy images from 36 Anthrobots during the first 35 days upon their dissolution from Matrigel with the goal of characterizing their degradation rate. We analyzed these time course data (Figure 6A) through a PCA analysis composed of 8 major metrics: Initial area (area of bot in 1st frame), fin area (area of bot in final trackable frame), change in area (difference between fin area and initial area), percent change (change in area/initial area × 100), standard deviation of difference in areas (SD of change in area between successive frames), mean of difference in areas (mean of change in area between successive frames), time to disintegrate (number of frames until the bot becomes untrackable), and changerate (the maximum difference in the difference of areas, akin to the second derivative for the area). When this 3D data cloud was clustered using the WardD2 unsupervised clustering algorithm, we observed two statistically orthogonal (Figure 6B) groups, revealing a positive correlation between bots’ initial morphology and their life span. Regardless of initial morphology, all Anthrobots are subject to a similar rate of degradation, resulting in large bots living longer than smaller Anthrobots (Figure 6C). This reveals that Anthrobot initial morphology has a significant impact on Anthrobot longevity, as opposed to there being a definite life span across the entire population.

## Discussion

Here, we focused on investigating the morphological, behavioral, and transcriptomic life stages of Anthrobots. We started by examining the self‐construction process of Anthrobots: as they mature, Anthrobots undergo eversion, bringing the cilia into an outward‐facing orientation. We found three distinct paths by which Anthrobots can self‐construct when embedded in Matrigel, illustrating a degree of variability/individuality in their morphogenesis. We also found that Anthrobots can recover their functional form after drastic mechanical injury (consistent with data in spheroids made from neonatal keratinocytes[
{{cite key="advs11772-bib-0030" doi="10.1016/j.scr.2020.102048" pmid="33128954" label="30." text="30."}}
]). The fact that they self‐repair is likely an emergent feature of generic epithelial dynamics,[
{{cite key="advs11772-bib-0031" doi="10.1016/j.tcb.2011.10.005" pmid="22130222" label="31." text="31."}}
] because Anthrobots were never part of an evolutionary process in which ability to repair themselves was selected for, which impacts our understanding of the evolution of traits such as regeneration.[
{{cite key="advs11772-bib-0032" doi="10.1016/j.tree.2009.08.005" pmid="19800144" label="32." text="32."}}
] This self‐repair process could make them a useful model for screening healing interventions or investigating the differences in self‐repair from cells of donors of different ages.[
{{cite key="advs11772-bib-0033" doi="10.1111/j.1524-475X.2011.00723.x" pmid="22092802" label="33." text="33."}}
] Moreover, it has relevance to studies of mechanisms of epithelial closure,[
{{cite key="advs11772-bib-0034" doi="10.1101/cshperspect.a041232" pmid="36376081" label="34." text="34."}}
] and also bodes well for the use of such biobots in vitro or in bioengineering settings, as they would not only be somewhat robust to damage from their environment, but could also positively affect nearby tissues via any secreted molecules that promote their own healing (as shown previously in their effects on neural scratch wounds[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
]).

A key question in evolutionary developmental biology concerns the relationship between the molecular‐genetic and morphobehavioral information, and possible bidirectional control loops between them. Given that gene expression is under strong selection forces by a history in a specific environment, what would the transcriptome of a motile, self‐assembling novel living construct look like? We explored the genes expressed by Anthrobots and compared them to those of their parent tissue (airway epithelium) or human embryos to understand the plasticity of cell groups in the absence of genomic editing. We found that Anthrobots exhibit a much‐altered transcriptome and display embryonic markers, especially genes involved in axial patterning (consistent with other studies in the field, including nonhuman and salivary gland models[
{{cite key="advs11772-bib-0035" doi="10.1038/s41556-022-01007-6" pmid="36253535" label="35." text="35."}}
]). Future studies using spatial transcriptomics will be needed to determine whether cryptic tissue‐level polarity or other kinds of biochemical patterning exist in the Anthrobots. More broadly, numerous kinds of synthetic constructs, such as more conventional scaffold‐based biobots,[
{{cite key="advs11772-bib-0001" doi="10.1016/j.stemcr.2021.04.007" pmid="33979593" label="1." text="1."}}, {{cite key="advs11772-bib-0012" doi="10.1073/pnas.1516139113" pmid="26976577" label="12." text="12."}}, {{cite key="advs11772-bib-0036" doi="10.1073/pnas.1916138116" pmid="31796592" label="36." text="36."}}
] should be examined via mRNA‐ and protein‐level omics approaches to look for novel gene expression profiles induced by morphological configuration and behavior alone.

To understand the life cycle of this novel synthetic construct, we collected weekly motility data and behavioral profiles of aging Anthrobots; they displayed robust behavioral longevity, remaining motile until the very end of their lifespan, at which point they degrade by spontaneously dissociating. We investigated the aging and degradation of Anthrobots, finding that regardless of their initial size, Anthrobots degrade at a steady rate, resulting in larger bots living longer. Information on their end of life is important for potential in vivo uses of Anthrobots in patients for proregenerative applications.[
{{cite key="advs11772-bib-0037" doi="10.1126/science.adh3073" pmid="38060660" label="37." text="37."}}
] We also believe in vitro Anthrobots provide an attractive platform for screening antiaging candidate interventions, because they can be made patient‐specific, and because unlike traditional cell culture and organoid models, they offer motility, which can be used to quantify effects of putative prolongevity reagents not only on anatomical and molecular markers, but on active behavior. Ongoing studies will characterize that behavior with respect to ability to follow gradients (preferences) and ability to learn in simple assays.[
{{cite key="advs11772-bib-0015" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="15." text="15."}}, {{cite key="advs11772-bib-0038" doi="10.1080/19420889.2021.2005863" pmid="34925687" label="38." text="38."}}
]

The Anthrobots have a somewhat unique life history because the age of their cells does not match the age of their anatomical structure: they are made of adult (even elderly) cells, but their life as a multicellular creature begins anew. Anthrobots and similar systems stand to impact the field of longevity,[
{{cite key="advs11772-bib-0039" doi="10.1038/s41591-023-02784-9" pmid="38355974" label="39." text="39."}}
] as they reveal scenarios beyond the meiosis of embryogenesis that provide the reset needed to reverse aging.[
{{cite key="advs11772-bib-0040" doi="10.3390/genes12050611" pmid="33919082" label="40." text="40."}}
] Thus, we sought to understand what impact their new morphogenetic configuration might have on cell‐level markers of aging, via an epigenetic clock approach;[
{{cite key="advs11772-bib-0041" doi="10.1186/s13059-019-1824-y" pmid="31767039" label="41." text="41."}}
] molecular clocks (and especially epigenetic clocks) have proven to be a valuable window on the aging process.[
{{cite key="advs11772-bib-0041" doi="10.1186/s13059-019-1824-y" pmid="31767039" label="41." text="41."}}, {{cite key="advs11772-bib-0042" doi="10.1016/j.cell.2024.01.049" pmid="38428398" label="42." text="42."}}
] We found that fully assembled and motile multicellular Anthrobots are younger than their cells of origin. This is notable because it did not require any of the expected rejuvenation treatment and occurred in the absence of up‐regulation (forced or natural) of the Yamanaka reprogramming factors. What might have caused it? A similar event has been found in embryos,[
{{cite key="advs11772-bib-0043" doi="10.1126/sciadv.abg6082" pmid="34172448" label="43." text="43."}}
] and it has been seen that senescence can be reduced by 3D culture.[
{{cite key="advs11772-bib-0044" doi="10.1186/s13287-023-03599-8" pmid="38111010" label="44." text="44."}}
]

Our data with adult‐derived cells reveal that reduction of epigenetic age may not be an exclusive, programmed feature of embryonic development but could be generically induced by morphogenetic processes. One way to think about this is from the perspective of the cells as information‐processing agents which integrate signals from their internal and external environment. On the one hand, these cells had molecular components consistent with decades of adult life. On the other hand, all their current evidence – transcription of embryonic axial patterning genes, mechanical stresses of morphogenesis, etc., points to being part of an embryo. In the current protocol, this conflicting information induces a moderate roll‐back of the epigenetic clock (consistent with data[
{{cite key="advs11772-bib-0045" doi="10.1038/s41563-024-01971-4" pmid="39134648" label="45." text="45."}}
] on substrates that can return pluripotent stem cells to a naïve state). Our data are consistent with psychogenic contributions to aging,[
{{cite key="advs11772-bib-0040" doi="10.3390/genes12050611" pmid="33919082" label="40." text="40."}}
] in the sense that the physiological, morphological, and behavioral inputs during self‐assembly into a coherent 3D structure provide a kind of “age evidencing” that can propagate to other cellular age endpoints. To enhance this effect, with possible implications for the field of longevity, we suggest a research roadmap that exploits recent advances in extending neural decision‐making dynamics to understand cell responses.[
{{cite key="advs11772-bib-0046" doi="10.1016/j.plrev.2019.06.001" pmid="31320316" label="46." text="46."}}
] Frameworks such as active inference could be used to guide interventions to cell signaling[
{{cite key="advs11772-bib-0047" doi="10.1083/jcb.201612094" pmid="28003330" label="47." text="47."}}
] to modify cells’ internal model of their own age.

There were a number of limitations in this study. Still unknown are metabolic profiles and consequences of this self‐assembly process. Likewise, the factors responsible for the individuality of the bots (the variety of their behaviors, life span, etc.) are unknown. With respect to behavior, at this point we do not know the rules governing their motion, but experiments in enriched environments with living and nonliving features will help to probe their behavioral repertoire and thus expand our understanding of basal cognition (especially in evolutionarily novel forms), and provide additional endpoints for screening of antiaging and nootropic compounds. Future work will also characterize Anthrobots’ biomechanical and bioelectrical properties, and the use of stimuli during their self‐construction process to guide form and function.

Synthetic living constructs made of the patient's own cells have the potential to impact biomedicine and in vitro organ bioengineering. Especially important is to augment studies of native biology in organoid models with ones that examine the emergent motile behaviors and nascent life histories, so that their properties and competencies can be predicted, exploited, and shaped toward useful applications. This technology is a positive contribution to active discussions of ethics in bioengineering and organoid research[
{{cite key="advs11772-bib-0048" doi="10.1038/s41563-020-00804-4" pmid="33199860" label="48." text="48."}}
] because they do not need to include brain tissue, are not derived from embryos, can be made from the patient's own cells with no heterologous animal material or nanomaterial components, and have a limited lifespan. This avoids some thorny issues that affect other related technologies.

By characterizing new ways in which adult somatic cells can reboot their multicellularity, and understanding the way these wild‐type cells navigate transcriptional, morphological, and behavioral spaces, novel aspects of the cell–body relationship are revealed. Novel transcriptomic profiles, driven by configurations and lifestyle, as well as behaviors not exhibited in the standard species‐specific morphological trajectory, have implications for basic evolutionary, cell, and developmental biology and the appearance of novelty and evolvability.[
{{cite key="advs11772-bib-0049" doi="10.1016/j.biosystems.2022.104694" pmid="35595194" label="49." text="49."}}
]

## Experimental Section

## Imaging for Material Growth (Growth of Bots in Matrigel with NLS)

The NHBE cells were seeded into a Matrigel suspension according to the previously established protocol.[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] Once in the Matrigel suspension, select NHBEs (15–20 beacons/points of interest) were imaged using an EVOS M7000 (AMF7000) once every 3–4 days using a 20× objective in both Brightfield and Red Fluorescent Protein (RFP) until they had been 14 days in the Matrigel, at which point they were removed from the Matrigel suspension and used in downstream applications.

## RNA Extraction

RNA was extracted from Anthrobots and NHBE cells under different time points and experimental conditions. The extractions were performed using Invitrogen's TRIzol Reagent user guide as a reference. For the NHBEs, the only additional step was to trypsinize the cell layer with. 05% Trypsin for 3–4 min until the cells had been suspended in their media. Once the material (Anthrobots and NHBEs) was in suspension, it was collected into 15 mL conical tubes and centrifuged at 300 *g* for 3 min. The supernatant was then removed, and the material was resuspended in 1 mL of TRIzol and pipetted up and down to homogenize. Next, 0.2 mL of chloroform was added and then the sample was centrifuged for 15 min at 12 000 *g* and 4 °C. After centrifugation, the aqueous phase containing the RNA was transferred to a new tube. 0.5 mL of isopropanol was added to the aqueous phase and incubated at room temperature for 10 min. After incubation, the sample was centrifuged for 10 min at 12 000 *g* and 4 °C. The RNA formed a small, white pellet on the bottom of the tube. Next, the supernatant was discarded, being careful not to disturb the RNA pellet. The pellet was then resuspended in 75% ethanol, vortexed briefly, and centrifuged again for 5 min at 7500 *g* and 4 °C. The supernatant was then discarded, and the pellet was left to dry for between 5 and 10 min. After drying, 50 µL of RNAse‐free water was added to the pellet, and the sample was incubated on a heat block at 55 °C for 10 min. Finally, the RNA concentration in the sample was measured using a NanoDrop One from Thermo Fisher Scientific.

## rRNA Depletion RNA‐Sequencing

RNA quality was assessed via bioanalyzer at the Tufts Genomic Core, and Illumina Stranded Total RNA with Ribo‐Zero Plus was used for library preparation with high‐quality RNA. Upon library multiplexing, on Illumina HiSeq 2500, an rRNA depletion run using reversely stranded, single‐end sequencing was performed.

## Next‐Generation Sequencing (NGS) and Pathway Analysis

Reads were trimmed for adapter “GATCGGAAGAGCACACGTCTGAACTCCAGTCAC” and polyX tails, then filtered by sequencing Phred quality (≥*Q*15) using fastp.[
{{cite key="advs11772-bib-0050" doi="10.1093/bioinformatics/bty560" pmid="30423086" label="50." text="50."}}
] A count table was generated by aligning reads to the human transcriptome (Ensembl version 110) using kallisto[
{{cite key="advs11772-bib-0051" doi="10.1038/nbt.3519" pmid="27043002" label="51." text="51."}}
] and converting transcript counts to gene counts using tximport.[
{{cite key="advs11772-bib-0052" doi="10.12688/f1000research.7563.1" pmid="26925227" label="52." text="52."}}
] To filter out low expressing genes, genes that had counts per million (CPM) more than 0.29 in at least 3 samples were kept. This CPM threshold was used so that genes that were expected to have at least 10 counts were kept, which was a rule‐of‐thumb value. There were 22 518 genes after filtering. Counts were then normalized by weighted trimmed mean of *M*‐values (TMM).[
{{cite key="advs11772-bib-0053" doi="10.1186/gb-2010-11-3-r25" pmid="20196867" label="53." text="53."}}
] If no normalization was needed, all the normalization factors would be 1. Here, the normalization factors were between 0.84 and 1.26. To use linear models in the following analysis, Voom transformation[
{{cite key="advs11772-bib-0054" doi="10.1186/gb-2014-15-2-r29" pmid="24485249" label="54." text="54."}}
] was performed to transform counts into logCPM, where logCPM = log2(106 × count/(library size × normalization factor)). Voom transformation estimated the mean–variance relationship and used it to compute appropriate observation‐level weights so that more read depth gave more weights. To get an overall view of the similarity and/or difference of the samples, PCA was performed.

## Phylostratigraphic Analysis of the DEGs

In order to achieve the phylostratigraphic analysis of the DEGs of the anthrobots in the different conditions, the evolutionary ages of all of the 19 660 protein‐coding human genes were first extracted from Litman et al.[
{{cite key="advs11772-bib-0055" doi="10.1053/j.seminoncol.2018.11.002" pmid="30558821" label="55." text="55."}}
] Litman et al. assigned these ages to 1 of the 19 major phylostrata defined by Domazet‐Loso and Tautz.[
{{cite key="advs11772-bib-0056" doi="10.1186/1741-7007-8-66" pmid="20492640" label="56." text="56."}}
] These phylostrata were the following: all living organisms, (Eubacteria, bacteria, and their descendants), *Eukaryota*, *Opisthokonta*, *Holozoa*, *Metazoa*, *Eumetazoa*, *Bilateria*, *Deuterostomia*, *Chordata*, *Olfactores*, *Craniata*, *Euteleostomi*, *Tetrapoda*, *Amniota*, *Mammalia*, *Eutheria*, *Boreoeutheria*, *Euarchontoglires*, and *Primates*. The first two were selected to assess how much the anthrobots were behaving like unicellular organisms in terms of genetic expression and the number of genes expressed in the different conditions was counted.

## Comparison with Morula Genes

The list of morula genes was extracted from Yan et al.[
{{cite key="advs11772-bib-0057" doi="10.1038/nsmb.2660" pmid="23934149" label="57." text="57."}}
] To do so, the genetic expression of each cell was averaged at the morula stage and only the genes with Reads Per Kilobase per Million mapped reads (RPKM) > 2 were kept. The overlap between the DEGs in the different conditions was computed with this list of morula genes. Then, the overlapped list of genes was enriched using g:Profiler[
{{cite key="advs11772-bib-0058" doi="10.1093/nar/gkad347" pmid="37144459" label="58." text="58."}}
] (see also Supplement S4 in the Supporting Information).

## Imaging for Polarity Reversal Experiment

The imaging for the polarity reversal was done using Anthrobots recently dissolved from their Matrigel suspension in order to capture their inversion from apical‐in to apical‐out. The setup used involved a Bioscience Tools Stage Incubation system consisting of a CO2 Mixer (CO2‐MI), a top and bottom stage incubator (TC‐MWPHB), a temperature controller (TC‐1‐100i), and a humidifier (CO2‐500 mL). This was set up on an EVOS FL Auto microscope (AMAFD1000) used for all the imaging. After the imaging setup, the Anthrobots were removed from their Matrigel suspension following the protocol in the original Anthrobots paper (Motile Living Biobots Self‐Construct from Adult Human Somatic Progenitor Seed Cells). 200 µL of bronchial epithelial differentiation media (BEDM) was added to the inner wells of a 96‐well ultralow attachment round‐bottom plate from Corning (Cat no. 7007). The outer wells were filled with sterile DiH2O, which were found critical to prevent evaporation in the stage incubation setup. Once the plate was filled with media, the bots were moved to individual wells in a 96‐well ultralow attachment round‐bottom plate from Corning (Cat no. 7007). With one bot per well, the plate was placed into the stage incubation setup. The wells were imaged at 10× every hour for 72 h.

## PCA Clustering of Polarity Reversal Time Course

To find if any patterns in the behavior of bots during the polarity reversal stage could be computationally identified, Fiji was used to track the change in position of the bot for each frame using the AnalyzeParticles tool. After getting a coordinate analysis of each of the bots, a few variables were generated from the data. Initially, to determine the trajectory of the bot, the linear distance, speed, heading, and angular speed were estimated at each position to predict the coordinates of the following position. Of these variables, the mean, median, and standard deviation of the angular speed, linear distance, and linear speed were taken over the entire trajectory of the bot to try to ascertain its behavior over its entire trajectory. These 14 variables were part of the variables used to make the PCA. Two metrics were then derived to describe each trajectory: i) a “straightness” index computed as 1 minus the circular variance of the headings during the block (a value of 1 indicated a perfectly straight line) and ii) a “gyration” index computed as 1 minus the circular variance of the angular speed during the block divided by the circular variance of the same angular speeds and their additive inverse, which helped in taking into account the magnitude of the angular speeds themselves (a value of 1 indicated a trajectory following a perfect circle). These 14 variables were then used in a PCA, which had ≈63% variation in the first two components. Hierarchical clustering was then employed with the WardD2 method to derive two clusters.

## DNA Extraction

DNA was extracted from Anthrobots and NHBE cells using a QIAGEN DNeasy Blood and Tissue Kit with its protocol as a reference. All buffers and mixtures were provided by the kit, saved for phosphate‐buffered saline (PBS). For the NHBEs, the only additional step was to trypsinize the cell layer with 0.05% Trypsin for 3–4 min until the cells had been suspended in their media. Once the material (Anthrobots and NHBEs) was in suspension, it was collected into 15 mL conical tubes and centrifuged at 300 *g* for 3 min. The supernatant was then removed, and the material was resuspended in 200 µL of PBS. Then, 20 µL of Proteinase K was added to the material in suspension. Next, 200 µL of AL Buffer was added to the suspension and was mixed by vortexing. Next, 200 µL of 95–100% ethanol was added to the suspension, and the solution was again mixed by vortexing. The mixture was then pipetted into a spin column placed inside a 2 mL collection tube and centrifuged at 6000 *g* for 1 min. Then, after discarding the flow‐through, 500 µL of Buffer AW1 was added, and the column was centrifuged again at 6000 *g* for 1 min. Then, the flow‐through was discarded, and 500 µL of Buffer AW2 was added to the column. The column was then centrifuged for 3 min at 20 000 *g*; this centrifugation was repeated to dry the column. After the dry spin, the column was placed in a fresh 1.7 mL tube, and 200 µL of AE Buffer was added. It was let to sit for 1 min before centrifuging for a final time at 6000 *g* for 1 min. Afterward, the yield of the DNA collected in the 1.7 mL tube was measured using a NanoDrop One from Thermo Fisher and stored at 4 °C until needed for downstream applications.

## DNA Methylation Age Analysis

The DNA methylation array assays were performed using the following individual components. First was bisulfite conversion of extracted DNA using a Zymo EZ DNA methylation kit for downstream processing by either DNA methylation array technology. This was followed by MethylationEPIC BeadChip array kits, which included all the reagents required for DNA amplification, labeling, and array. The third step was to scan completed Beadchip arrays for the final DNA methylation readout. Finally, there was statistical analysis of measures of epigenetic aging for the respective species tested, an analysis of treatment versus control conditions, and an analysis of any available metadata for associations with changes to epigenetic aging. See Supplement S5 in the Supporting Information for additional details.

## Damage Experiment

Anthrobots were grown according to the previously established protocol[
{{cite key="advs11772-bib-0001" doi="10.1016/j.stemcr.2021.04.007" pmid="33979593" label="1." text="1."}}
] and were transferred between days 2 and 11 into BEDM containing wells of a 96‐well ultralow attachment round‐bottom plate from Corning (Cat no 7007). The outer wells were filled with sterile DiH2O, which were found critical to prevent evaporation in the stage incubation setup. Next, bots were damaged with a hypodermic needle and upon withdrawing the needle, they were imaged immediately every 2 s for 10–20 min at 10× magnification using a Zeiss Axio Observer, equipped with an Axiocam 506 mono camera. The following longer term time‐lapses were acquired within a Bioscience Tools Stage Incubation system, consisting of a CO2 Mixer (CO2‐MI), a top and bottom stage incubator (TC‐MWPHB), a temperature controller (TC‐1‐100i), and a humidifier (CO2‐500 mL), using an EVOS FL Auto microscope (AMAFD1000). The wells were imaged at 10× every 30 min for between 48 and 72 h.

## Imaging for Degradation

The Anthrobots were imaged for their degradation in the following manner. First, the Anthrobots were dissolved from their Matrigel suspension according to the previously established protocol,[
{{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}
] then each well of a 96‐well ultralow attachment round‐bottom plate from Corning (Cat no. 7007) was filled with 200 µL of BEDM with Retinoic acid. After adding the media, Anthrobots were added individually to each well, resulting in 1 bot per well. The bots were imaged every 3–4 days at 20× in Brightfield using a Zeiss Axio Observer.Z1, equipped with an Axiocam 506 mono camera until they disintegrated to the point where no spheroid structure was visible. Media changes were performed every 4 days by aspirating 100 µL of media from each well and then adding 100 µL of fresh BEDM with Retinoic acid.

## Statistical Analysis

For all analyses, the Rstudio computational/statistical software was used.

## Statistical Analysis—Quantification of Anthrobot Growth Modalities

To computationally identify any patterns in the assembling of bots, Fiji was used to track the change in the size of the “bot area” for each frame using the AnalyzeParticles tool. After getting a CSV of each of the 28 bots, it was decided that experimental observations had three general categories needed to distinguish between 1) bots that senesced, i.e., died and stopped growing in size, 2) bots that grew completely from one cell to a bot and thus had no merges, and 3) ones that merged multiple cellular entities to form the final bot that grew to the final size. To distinguish these relationships, three variables were generated from the data, namely: i) merge_events: the number of times distinct spheroids merged to distinguish the bots that formed via mechanism (3) from those that formed via mechanisms (1) and (2); ii) fin_area: the final area of the bot at the end of the growing process which helped distinguish bots formed via mechanism (1) from those formed via mechanisms (2) and (3) since senesced bots ought to have significantly smaller area than other categories which grew to completion; iii) sdarea: the standard deviation of consecutive differences in area, i.e., the variation in the rate of change of area over time, which helped separate bots formed via mechanism (1) from those formed via mechanisms (2) and (3) since senesced bots ought to have smaller rate of change after it senesces (close to zero). This redundancy reinforced the results of the fin_area variable. These three variables were then used in a PCA, which had ≈90% variation in the first two components. Hierarchical clustering was then used with the WardD2 method to derive three clusters, which seemed to correlate in identity to the three types of bots to be distinguished.

## Statistical Analysis—Quantitative Identification of Degradation Clusters

In order to computationally identify any patterns in the bot degradation stage, Fiji was used to track the change in position, area, perimeter, and other physical parameters of the bot for each frame using the AnalyzeParticles tool. After getting a coordinate index of 36 bots, a few variables were generated from the data, focused mainly on deriving insights from the area of the main bot, so that change of area could tell about rates of degradation. These included initial area (area of bot in 1st frame), fin area (area of bot in final trackable frame), change in area (fin area − initial area), percent change (change in area/initial area × 100), SD of difference in areas (SD of change in area between successive frames), mean of difference in areas (mean of change in area between successive frames), time to disintegrate (frames till the bot is untrackable), and changerate (the maximum difference in difference of areas, akin to second derivative for area). These eight variables were then used in a PCA which had ≈82% of variation in the first two components. Hierarchical clustering was then used with the WardD2 method.

## Statistical Analysis—Pathway Analysis from RNA‐Seq

To discover the differential genes, limma was used, a R package that powers differential expression analyses.[
{{cite key="advs11772-bib-0059" doi="10.1093/nar/gkv007" pmid="25605792" label="59." text="59."}}
] Linear modeling was performed and *t*‐tests were moderated to detect genes that were differentially expressed between groups. The GO database has hierarchical structures so that the GO terms can be grouped by their main (parent) categories.[
{{cite key="advs11772-bib-0020" doi="10.1093/nar/gkh036" pmid="14681407" label="20." text="20."}}
] Gene Set Enrichment Analysis (GSEA) was performed in the GO database.[
{{cite key="advs11772-bib-0060" doi="10.1073/pnas.0506580102" pmid="16199517" label="60." text="60."}}
] Enriched GO terms were identified at a significance threshold of adjusted *p*‐value < 0.05.[
{{cite key="advs11772-bib-0061" label="61." text="61."}}
] A network of the significant GO terms was constructed and the weights of edges were refined based on the Jaccard similarity.[
{{cite key="advs11772-bib-0062" label="62." text="62."}}
] Pathway communities (i.e., clusters) were then identified by multilevel modularity optimization, i.e., Louvain algorithm.[
{{cite key="advs11772-bib-0063" label="63." text="63."}}
] One GO term that had the smallest *p*‐value in GSEA was selected for each community. GSEA was performed in the Reactome database.[
{{cite key="advs11772-bib-0064" doi="10.1093/nar/gkad1025" pmid="37941124" label="64." text="64."}}
] Enriched pathways were identified at a significance threshold of adjusted *p*‐value < 0.05.[
{{cite key="advs11772-bib-0061" label="61." text="61."}}
] A network of the significant Reactome pathways was constructed and the weights of edges were refined based on the Jaccard similarity.[
{{cite key="advs11772-bib-0062" label="62." text="62."}}
] Pathway communities (i.e., clusters) were then identified by multilevel modularity optimization, i.e., Louvain algorithm.[
{{cite key="advs11772-bib-0063" label="63." text="63."}}
] One Reactome pathway that had the smallest *p*‐value in GSEA was selected for each community. GSEA was performed in the Gene Transcription Regulation Database (GTRD) database.[
{{cite key="advs11772-bib-0065" doi="10.1093/nar/gky1128" pmid="30445619" label="65." text="65."}}
] Enriched transcription factors were identified at a significance threshold of adjusted *p*‐value < 0.05.[
{{cite key="advs11772-bib-0061" label="61." text="61."}}
] A network of the significant transcription factors was constructed and the weights of edges were refined based on the Jaccard similarity.[
{{cite key="advs11772-bib-0062" label="62." text="62."}}
] Transcription factor communities (i.e., clusters) were then identified by multilevel modularity optimization, i.e., Louvain algorithm.[
{{cite key="advs11772-bib-0063" label="63." text="63."}}
] One transcription factor that had the smallest *p*‐value in GSEA was selected for each community.

## Conflict of Interest

This work was supported by Astonishing Labs, which provides a sponsored research agreement to Tufts University and operates in the regenerative medicine space.

## Supporting information

Supporting Information

Supplemental Video 1

## Acknowledgements

The authors thank Bobby Brooke of the Epigenetic Clock Development Foundation for assistance with the methylation clock age characterization and analysis. The authors also thank Axel De Baat, Navneet Jawanda, and Elena Sergeeva for helpful comments on a draft of the paper; and Julia Poirier for assistance with the manuscript. RNA‐seq was performed in the Tufts University Core Facility Genomic Core, which received funding support from the NIH (Grant No. S10 OD 032203) for its Illumina NovaSeq sequencer. The authors gratefully acknowledge support via a sponsored research agreement from Astonishing Labs, and via Grant No. 62212 from the John Templeton Foundation.

Gumuskaya G., Davey N., Srivastava P., Bender A., Pio‐Lopez L., Hazel D., Levin M., The Morphological, Behavioral, and Transcriptomic Life Cycle of Anthrobots. Adv. Sci.
2025, 12, 2409330. 10.1002/advs.202409330

## Contributor Information

Gizem Gumuskaya, Email: gizem.gumuskaya@tufts.edu.

Michael Levin, Email: michael.levin@tufts.edu.

## Data Availability Statement

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## References

a) Ho C., Morsut L., Stem Cell Rep.
2021, 16, 1051;b) Kim Y., Kim I., Shin K., Exp. Mol. Med.
2023, 55, 2127;c) Hartmann J., Mayor R., Semin. Cell Dev. Biol.
2023, 141, 63;d) Ebrahimkhani M. R., Ebisuya M., Curr. Opin. Chem. Biol.
2019, 52, 9;e) Velazquez J. J., Su E., Cahan P., Ebrahimkhani M. R., Trends Biotechnol.
2018, 36, 415;f) Davies J., Development
2017, 144, 1146;g) Davies J. A., Cachat E., Biochem. Soc. Trans.
2016, 44, 696;h) Ebrahimkhani M. R., Levin M., iScience
2021, 24, 102505;i) Sample M., Boulicault M., Allen C., Bashir R., Hyun I., Levis M., Lowenthal C., Mertz D., Montserrat N., Palmer M. J., Saha K., Zartman J., Biofabrication
2019, 11, 043001;j) Kamm R. D., Bashir R., Ann. Biomed. Eng.
2014, 42, 445;k) Doursat R., Sanchez C., Soft Rob.
2014, 1, 110;l) Doursat R., Sayama H., Michel O., Nat. Comput.
2013, 12, 517.2.a) Kumar N., Mangla M., Cancer Chemother. Pharmacol.
2025, 95, 18;b) Simo C., Serra‐Casablancas M., Hortelao A. C., Di Carlo V., Guallar‐Garrido S., Plaza‐Garcia S., Rabanal R. M., Ramos‐Cabrer P., Yague B., Aguado L., Bardia L., Tosi S., Gomez‐Vallejo V., Martin A., Patino T., Julian E., Colombelli J., Llop J., Sanchez S., Nat. Nanotechnol.
2024, 19, 554;c) Bathla S., Hans M. K., Dutta S. K., Bhattacharyya S., Talukdar A., Saifi S., Bioinformation
2024, 20, 898;d) Meisami A. H., Abbasi M., Mosleh‐Shirazi S., Azari A., Amani A. M., Vaez A., Golchin A., Eur. J. Pharmacol.
2022, 926, 175011.3.Gumuskaya G., Srivastava P., Cooper B. G., Lesser H., Semegran B., Garnier S., Levin M., Adv. Sci.
2023, 11, 2303575.4.Wehner M., Truby R. L., Fitzgerald D. J., Mosadegh B., Whitesides G. M., Lewis J. A., Wood R. J., Nature
2016, 536, 451.5.Ze Q., Wu S., Dai J., Leanza S., Ikeda G., Yang P. C., Iaccarino G., Zhao R. R., Nat. Commun.
2022, 13, 3118.6.Dillinger C., Nama N., Ahmed D., Nat. Commun.
2021, 12, 6455.7.Miskin M. Z., Cortese A. J., Dorsey K., Esposito E. P., Reynolds M. F., Liu Q., Cao M., Muller D. A., McEuen P. L., Cohen I., Nature
2020, 584, 557.8.a) Hu W., Lum G. Z., Mastrangeli M., Sitti M., Nature
2018, 554, 81;b) Li A., Li H., Li Z., Zhao Z., Li K., Li M., Song Y., Sci. Adv.
2020, 6, aay5808;c) Soon R. H., Yin Z., Dogan M. A., Dogan N. O., Tiryaki M. E., Karacakol A. C., Aydin A., Esmaeili‐Dokht P., Sitti M., Nat. Commun.
2023, 14, 3320;d) Lu H., Cui H., Lu G., Jiang L., Hensleigh R., Zeng Y., Rayes A., Panduranga M. K., Acharya M., Wang Z., Irimia A., Wu F., Carman G. P., Morales J. M., Putterman S., Martin L. W., Zhou Q., Zheng X. R., Nat. Commun.
2023, 14, 2418;e) Kotikian A., McMahan C., Davidson E. C., Muhammad J. M., Weeks R. D., Daraio C., Lewis J. A., Sci. Rob.
2019, 4, aax7044;f) Yang X., Tan R., Lu H., Fukuda T., Shen Y., Nat. Commun.
2022, 13, 4156.9.a) Menciassi A., Takeuchi S., Kamm R. D., APL Bioeng.
2020, 4, 020401;b) Ricotti L., Trimmer B., Feinberg A. W., Raman R., Parker K. K., Bashir R., Sitti M., Martel S., Dario P., Menciassi A., Sci. Rob.
2017, 2, aaq0495.10.Nawroth J. C., Lee H., Feinberg A. W., Ripplinger C. M., McCain M. L., Grosberg A., Dabiri J. O., Parker K. K., Nat. Biotechnol.
2012, 30, 792.11.Park S.‐J., Gazzola M., Park K. S., Park S., Di Santo V., Blevins E. L., Lind J. U., Campbell P. H., Dauth S., Capulli A. K., Pasqualini F. S., Ahn S., Cho A., Yuan H., Maoz B. M., Vijaykumar R., Choi J.‐W., Deisseroth K., Lauder G. V., Mahadevan L., Parker K. K., Science
2016, 353, 158.12.a) Raman R., Cvetkovic C., Uzel S. G., Platt R. J., Sengupta P., Kamm R. D., Bashir R., Proc. Natl. Acad. Sci. USA
2016, 113, 3497;b) Xi J., Schmidt J. J., Montemagno C. D., Nat. Mater.
2005, 4, 180;c) Feinberg A. W., Feigel A., Shevkoplyas S. S., Sheehy S., Whitesides G. M., Parker K. K., Science
2007, 317, 1366;d) Das S., Hunter E. E., DeLateur N. A., Steager E. B., Weiss R., Kumar V., J. Micro‐Bio Rob.
2019, 15, 79;e) Sakar M. S., Neal D., Boudou T., Borochin M. A., Li Y., Weiss R., Kamm R. D., Chen C. S., Asada H. H., Lab Chip
2012, 12, 4976;f) Williams B. J., Anand S. V., Rajagopalan J., Saif M. T., Nat. Commun.
2014, 5, 3081;g) Aydin O., Zhang X., Nuethong S., Pagan‐Diaz G. J., Bashir R., Gazzola M., Saif M. T. A., Proc. Natl. Acad. Sci. USA
2019, 116, 19841.13.a) Blackiston D., Lederer E., Kriegman S., Garnier S., Bongard J., Levin M., Sci. Rob.
2021, 6, abf1571;b) Kriegman S., Blackiston D., Levin M., Bongard J., Proc. Natl. Acad. Sci. USA
2020, 117, 1853;c) Kriegman S., Blackiston D., Levin M., Bongard J., Proc. Natl. Acad. Sci. USA
2021, 118, 2112672118.14.a) Barkauskas C. E., Chung M.‐I., Fioret B., Gao X., Katsura H., Hogan B. L. M., Development
2017, 144, 986;b) Hild M., Jaffe A. B., Cell Biol.
2016, 37, IE91;c) Hasan S., Sebo P., Osicka R., FEBS J.
2018, 285, 4343;d) Zhou J., Li C., Sachs N., Chiu M. C., Wong B. H., Chu H., Poon V. K., Wang D., Zhao X., Wen L., Song W., Yuan S., Wong K. K., Chan J. F., To K. K., Chen H., Clevers H., Yuen K. Y., Proc. Natl. Acad. Sci. USA
2018, 115, 6822;e) Sachs N., Papaspyropoulos A., Zomer‐van Ommen D. D., Heo I., Böttinger L., Klay D., Weeber F., Huelsz‐Prince G., Iakobachvili N., Amatngalim G. D., Ligt J., Hoeck A., Proost N., Viveen M. C., Lyubimova A., Teeven L., Derakhshan S., Korving J., Begthel H., Dekkers J. F., Kumawat K., Ramos E., Oosterhout M. F., Offerhaus G. J., Wiener D. J., Olimpio E. P., Dijkstra K. K., Smit E. F., Linden M., Jaksani S., et al., EMBO J.
2019, 38, 100300;f) Ramirez‐San Juan G. R., Mathijssen A. J. T. M., He M., Jan L., Marshall W., Prakash M., Nat. Phys.
2020, 16, 958.15.a) Baluška F., Levin M., Front. Psychol.
2016, 7, 902;b) Veraszto C., Ueda N., Bezares‐Calderon L. A., Panzera A., Williams E. A., Shahidi R., Jekely G., Elife
2017, 6, 26000;c) Randel N., Shahidi R., Veraszto C., Bezares‐Calderon L. A., Schmidt S., Jekely G., Elife
2015, 4, 08069;d) Jekely G., Keijzer F., Godfrey‐Smith P., Philos. Trans. R. Soc., B
2015, 370, 1684.16.Boecking C. A., Walentek P., Zlock L. T., Sun D. I., Wolters P. J., Ishikawa H., Jin B.‐J., Haggie P. M., Marshall W. F., Verkman A. S., Finkbeiner W. E., Am. J. Physiol. Lung Cell. Mol. Physiol.
2022, 322, L420.17.Stroulios G., Brown T., Moreni G., Kondro D., Dei A., Eaves A., Louis S., Hou J., Chang W., Pajkrt D., Wolthers K. C., Sridhar A., Simmini S., Sci. Rep.
2022, 12, 7673.18.Wijesekara P., Yadav P., Perkins L. A., Stolz D. B., Franks J. M., Watkins S. C., Jacome E. R., Brody S. L., Horani A., Xu J., Farimani A. B., Ren X., iScience
2022, 25, 104730.19.a) Horvath S., Genome Biol.
2013, 14, R115;b) Horvath S., Oshima J., Martin G. M., Lu A. T., Quach A., Cohen H., Felton S., Matsuyama M., Lowe D., Kabacik S., Wilson J. G., Reiner A. P., Maierhofer A., Flunkert J., Aviv A., Hou L., Baccarelli A. A., Li Y., Stewart J. D., Whitsel E. A., Ferrucci L., Matsuyama S., Raj K., Aging
2018, 10, 1758;c) Horvath S., Lu A. T., Cohen H., Raj K., Aging
2019, 11, 3238.20.Harris M. A., Clark J., Ireland A., Lomax J., Ashburner M., Foulger R., Eilbeck K., Lewis S., Marshall B., Mungall C., Richter J., Rubin G. M., Blake J. A., Bult C., Dolan M., Drabkin H., Eppig J. T., Hill D. P., Ni L., Ringwald M., Balakrishnan R., Cherry J. M., Christie K. R., Costanzo M. C., Dwight S. S., Engel S., Fisk D. G., Hirschman J. E., Hong E. L., Nash R. S., et al., Nucleic Acids Res.
2004, 32, D258.21.Beddington R. S., Robertson E. J., Cell
1999, 96, 195.22.Muhr J., Arbor T. C., K. M.
Ackerman, Embryology, Gastrulation, StatPearls Publishing, FL, USA: 
a) Wan H., Dingle S., Xu Y., Besnard V., Kaestner K. H., Ang S. L., Wert S., Stahlman M. T., Whitsett J. A., J. Biol. Chem.
2005, 280, 13809;b) Mavromatakis Y. E., Lin W., Metzakopian E., Ferri A. L., Yan C. H., Sasaki H., Whisett J., Ang S. L., Mech. Dev.
2011, 128, 90.24.Wilm B., James R. G., Schultheiss T. M., Hogan B. L., Dev. Biol.
2004, 271, 176.25.Yan Y., Wang Q., Front. Cell Dev. Biol.
2021, 9, 799772.26.Evseenko D., Zhu Y., Schenke‐Layland K., Kuo J., Latour B., Ge S., Scholes J., Dravid G., Li X., MacLellan W. R., Crooks G. M., Proc. Natl. Acad. Sci. USA
2010, 107, 13742.27.Andoniadou C. L., Signore M., Sajedi E., Gaston‐Massuet C., Kelberman D., Burns A. J., Itasaki N., Dattani M., Martinez‐Barbera J. P., Development
2007, 134, 1499.28.Pagan‐Westphal S. M., Tabin C. J., Cell
1998, 93, 25.29.a) Domazet‐Loso T., Brajkovic J., Tautz D., Trends Genet.
2007, 23, 533;b) Arendsee Z., Li J., Singh U., Seetharam A., Dorman K., Wurtele E. S., Bioinformatics
2019, 35, 3617.30.Woappi Y., Altomare D., Creek K. E., Pirisi L., Stem Cell Res.
2020, 49, 102048.31.Davidson L. A., Trends Cell Biol.
2012, 22, 82.32.Bely A. E., Nyberg K. G., Trends Ecol. Evol.
2010, 25, 161.33.a) Nuccitelli R., Nuccitelli P., Li C., Narsing S., Pariser D. M., Lui K., Wound Repair Regener.
2011, 19, 645;b) Mi Q., Riviere B., Clermont G., Steed D. L., Vodovotz Y., Wound Repair Regener.
2007, 15, 671;c) Kapetanaki M. G., Mora A. L., Rojas M., J. Pathol.
2013, 229, 310.34.Sun X., Joost S., Kasper M., Cold Spring Harbor Perspect. Biol.
2023, 15, a041232.35.a) Tanaka J., Senpuku H., Ogawa M., Yasuhara R., Ohnuma S., Takamatsu K., Watanabe T., Mabuchi Y., Nakamura S., Ishida S., Sadaoka T., Takaki T., Shirota T., Shimane T., Inoue T., Sakai T., Mori M., Tsuji T., Saito I., Mishima K., Nat. Cell Biol.
2022, 24, 1595;b) Nikolic M. Z., Caritg O., Jeng Q., Johnson J. A., Sun D., Howell K. J., Brady J. L., Laresgoiti U., Allen G., Butler R., Zilbauer M., Giangreco A., Rawlins E. L., Elife
2017, 6, 26575;c) Laresgoiti U., Nikolic M. Z., Rao C., Brady J. L., Richardson R. V., Batchen E. J., Chapman K. E., Rawlins E. L., Development
2016, 143, 3686;d) Yang X., Wu X., Wang Y., Li W., Wu X., Yuan L., Yu T., Li N., Zhang S., Hua J., FASEB J.
2024, 38, 23481.36.a) Pagan‐Diaz G. J., Ramos‐Cruz K. P., Sam R., Kandel M. E., Aydin O., Saif M. T. A., Popescu G., Bashir R., Proc. Natl. Acad. Sci. USA
2019, 116, 25932;b) Kamm R. D., Bashir R., Arora N., Dar R. D., Gillette M. U., Griffith L. G., Kemp M. L., Kinlaw K., Levin M., Martin A. C., McDevitt T. C., Nerem R. M., Powers M. J., Saif T. A., Sharpe J., Takayama S., Takeuchi S., Weiss R., Ye K. M., Yevick H. G., Zaman M. H., APL Bioeng.
2018, 2, 040901.37.a) Nelson B. J., Pané S., Science
2023, 382, 1120;b) Zhang Y., Zhang Y., Han Y., Gong X., Micromachines
2022, 13, 648;35630115c) Soto F., Wang J., Ahmed R., Demirci U., Adv. Sci.
2020, 7, 2002203.38.Abramson C. I., Levin M., Commun. Integr. Biol.
2021, 14, 230.39.a) Moqri M., Herzog C., Poganik J. R., Ying K., Justice J. N., Belsky D. W., Higgins‐Chen A. T., Chen B. H., Cohen A. A., Fuellen G., Hagg S., Marioni R. E., Widschwendter M., Fortney K., Fedichev P. O., Zhavoronkov A., Barzilai N., Lasky‐Su J., Kiel D. P., Kennedy B. K., Cummings S., Slagboom P. E., Verdin E., Maier A. B., Sebastiano V., Snyder M. P., Gladyshev V. N., Horvath S., Ferrucci L., Nat. Med.
2024, 30, 360;b) Lyu Y. X., Fu Q., Wilczok D., Ying K., King A., Antebi A., Vojta A., Stolzing A., Moskalev A., Georgievskaya A., Maier A. B., Olsen A., Groth A., Simon A. K., Brunet A., Jamil A., Kulaga A., Bhatti A., Yaden B., Pedersen B. K., Schumacher B., Djordjevic B., Kennedy B., Chen C., Huang C. Y., Correll C. U., Murphy C. T., Ewald C. Y., Chen D., Valenzano D. R., et al., Aging
2024, 16, 12955;c) Gems D., Virk R. S., de Magalhaes J. P., Ageing Res. Rev.
2024, 101, 102546;d) Rosen R. S., Yarmush M. L., Annu. Rev. Biomed. Eng.
2023, 25, 363;e) Pamplona R., Jove M., Gomez J., Barja G., Exp. Gerontol.
2023, 174, 112137.40.a) Larocca D., Lee J., West M. D., Labat I., Sternberg H., Genes
2021, 12, 611;b) Faria M., Ganz A., Galkin F., Zhavoronkov A., Snyder M., Transl. Psychiatry
2024, 14, 226.41.Bell C. G., Lowe R., Adams P. D., Baccarelli A. A., Beck S., Bell J. T., Christensen B. C., Gladyshev V. N., Heijmans B. T., Horvath S., Ideker T., Issa J. J., Kelsey K. T., Marioni R. E., Reik W., Relton C. L., Schalkwyk L. C., Teschendorff A. E., Wagner W., Zhang K., Rakyan V. K., Genome Biol.
2019, 20, 249.42.a) Ying K., Tyshkovskiy A., Chen Q., Latorre‐Crespo E., Zhang B., Liu H., Matei‐Dediu B., Poganik J. R., Moqri M., Kirschne K., Lasky‐Su J., Gladyshev V. N., bioRxiv
2024, 613599;b) Yang J. H., Hayano M., Griffin P. T., Amorim J. A., Bonkowski M. S., Apostolides J. K., Salfati E. L., Blanchette M., Munding E. M., Bhakta M., Chew Y. C., Guo W., Yang X., Maybury‐Lewis S., Tian X., Ross J. M., Coppotelli G., Meer M. V., Rogers‐Hammond R., Vera D. L., Lu Y. R., Pippin J. W., Creswell M. L., Dou Z., Xu C., Mitchell S. J., Das A., O'Connell B. L., Thakur S., Kane A. E., et al., Cell
2024, 187, 1312;c) Matsuyama M., Soraas A., Yu S., Kim K., Stavrou E. X., Caimi P. F., Wald D., deLima M., Dahl J. A., Horvath S., Matsuyama S., Exp. Biol. Med.
2020, 245, 1543;d) Marioni R. E., Suderman M., Chen B. H., Horvath S., Bandinelli S., Morris T., Beck S., Ferrucci L., Pedersen N. L., Relton C. L., Deary I. J., Hagg S., J. Gerontol. A. Biol. Sci. Med. Sci.
2019, 74, 57;e) Horvath S., Raj K., Nat. Rev. Genet.
2018, 19, 371.43.Kerepesi C., Zhang B., Lee S. G., Trapp A., Gladyshev V. N., Sci. Adv.
2021, 7, abg6082.44.Krasnova O., Kovaleva A., Saveleva A., Kulakova K., Bystrova O., Martynova M., Domnina A., Sopova J., Neganova I., Stem Cell Res. Ther.
2023, 14, 373.45.Xu X., Wang W., Liu Y., Backemo J., Heuchel M., Wang W., Nie Y., Iqbal I., Kratz K., Lendlein A., Ma N., Nat. Mater.
2024, 23, 1748.46.a) Kuchling F., Friston K., Georgiev G., Levin M., Phys. Life Rev.
2020, 33, 88;b) Friston K., Levin M., Sengupta B., Pezzulo G., J. R. Soc. Interface
2015, 12, 20141383.47.a) Bugaj L. J., O'Donoghue G. P., Lim W. A., J. Cell Biol.
2017, 216, 25;b) Toettcher J. E., Weiner O. D., Lim W. A., Cell
2013, 155, 1422;c) Zakirov B., Charalambous G., Thuret R., Aspalter I. M., Van‐Vuuren K., Mead T., Harrington K., Regan E. R., Herbert S. P., Bentley K., Philos. Trans. R. Soc., B
2021, 376, 20190753.48.a) Garreta E., Kamm R. D., Chuva de Sousa Lopes S. M., Lancaster M. A., Weiss R., Trepat X., Hyun I., Montserrat N., Nat. Mater.
2021, 20, 145;b) Hyun I., Scharf‐Deering J. C., Lunshof J. E., Brain Res.
2020, 1732, 146653;c) Haase K., Freedman B. S., Development
2020, 147, dev188573;d) Levin M., Bongard J., Lunshof J. E., Nat. Rev. Mol. Cell Biol.
2020, 21, 655;e) Rijssenbeek J., Synthese
2025, 205, 52.49.a) Baluska F., Reber A. S., 
W. B.
Miller, Jr.
, Biosystems
2022, 218, 104694;b) Longo G., Found. Sci.
2018, 23, 443;c) Moczek A. P., Nature
2011, 473, 34;d) Uller T., Moczek A. P., Watson R. A., Brakefield P. M., Laland K. N., Genetics
2018, 209, 949;e) Kriegman S., Cheney N., Bongard J., Sci. Rep.
2017, 8, 13934;f) Ratcliff W. C., Fankhauser J. D., Rogers D. W., Greig D., Travisano M., Nat. Commun.
2015, 6, 6102.50.Chen S., Zhou Y., Chen Y., Gu J., Bioinformatics
2018, 34, i884.51.Bray N. L., Pimentel H., Melsted P., Pachter L., Nat. Biotechnol.
2016, 34, 525.52.Soneson C., Love M. I., Robinson M. D., F1000Research
2015, 4, 1521.53.Robinson M. D., Oshlack A., Genome Biol.
2010, 11, R25.54.Law C. W., Chen Y., Shi W., Smyth G. K., Genome Biol.
2014, 15, R29.55.Litman T., Stein W. D., Semin. Oncol.
2019, 46, 3.56.Domazet‐Loso T., Tautz D., BMC Biol.
2010, 8, 66.57.Yan L., Yang M., Guo H., Yang L., Wu J., Li R., Liu P., Lian Y., Zheng X., Yan J., Huang J., Li M., Wu X., Wen L., Lao K., Li R., Qiao J., Tang F., Nat. Struct. Mol. Biol.
2013, 20, 1131.58.Kolberg L., Raudvere U., Kuzmin I., Adler P., Vilo J., Peterson H., Nucleic Acids Res.
2023, 51, W207.59.Ritchie M. E., Phipson B., Wu D., Hu Y., Law C. W., Shi W., Smyth G. K., Nucleic Acids Res.
2015, 43, 47.60.Subramanian A., Tamayo P., Mootha V. K., Mukherjee S., Ebert B. L., Gillette M. A., Paulovich A., Pomeroy S. L., Golub T. R., Lander E. S., Mesirov J. P., Proc. Natl. Acad. Sci. USA
2005, 102, 15545.61.Benjamini Y., Hochberg Y., J. R. Stat. Soc.: Ser. B Stat. Methodol.
1995, 57, 289.62.Jaccard P., New Phytol.
1912, 11, 37.63.Blondel V. D., Guillaume J.‐L., Lambiotte R., Lefebvre E., J. Stat. Mech.: Theory Exp.
2008, P10008.64.a) Milacic M., Beavers D., Conley P., Gong C., Gillespie M., Griss J., Haw R., Jassal B., Matthews L., May B., Petryszak R., Ragueneau E., Rothfels K., Sevilla C., Shamovsky V., Stephan R., Tiwari K., Varusai T., Weiser J., Wright A., Wu G., Stein L., Hermjakob H., D'Eustachio P., Nucleic Acids Res.
2024, 52, D672;b) Yu G., He Q. Y., Mol. BioSyst.
2016, 12, 477.65.Yevshin I., Sharipov R., Kolmykov S., Kondrakhin Y., Kolpakov F., Nucleic Acids Res.
2019, 47, D100.

## Associated Data

## Supplementary Materials

Supporting Information

Supplemental Video 1

## Data Availability Statement

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## Bibliography

- {{cite key="advs11772-bib-0001" doi="10.1016/j.stemcr.2021.04.007" pmid="33979593" label="1." text="1."}}  (2021). a) Ho C., Morsut L., Stem Cell Rep.
2021, 16, 1051;
- {{cite key="advs11772-bib-0002" doi="10.1007/s00280-024-04747-4" pmid="39754614" label="2." text="2."}}  (2025). a) Kumar N., Mangla M., Cancer Chemother. Pharmacol.
2025, 95, 18;
- {{cite key="advs11772-bib-0003" doi="10.1002/advs.202303575" pmid="38032125" label="3." text="3."}}  (2023). Gumuskaya G., Srivastava P., Cooper B. G., Lesser H., Semegran B., Garnier S., Levin M., Adv. Sci.
2023, 11, 2303575.
- {{cite key="advs11772-bib-0004" doi="10.1038/nature19100" pmid="27558065" label="4." text="4."}}  (2016). Wehner M., Truby R. L., Fitzgerald D. J., Mosadegh B., Whitesides G. M., Lewis J. A., Wood R. J., Nature
2016, 536, 451.
- {{cite key="advs11772-bib-0005" doi="10.1038/s41467-022-30802-w" pmid="35701405" label="5." text="5."}}  (2022). Ze Q., Wu S., Dai J., Leanza S., Ikeda G., Yang P. C., Iaccarino G., Zhao R. R., Nat. Commun.
2022, 13, 3118.
- {{cite key="advs11772-bib-0006" doi="10.1038/s41467-021-26607-y" pmid="34753910" label="6." text="6."}}  (2021). Dillinger C., Nama N., Ahmed D., Nat. Commun.
2021, 12, 6455.
- {{cite key="advs11772-bib-0007" doi="10.1038/s41586-020-2626-9" pmid="32848225" label="7." text="7."}}  (2020). Miskin M. Z., Cortese A. J., Dorsey K., Esposito E. P., Reynolds M. F., Liu Q., Cao M., Muller D. A., McEuen P. L., Cohen I., Nature
2020, 584, 557.
- {{cite key="advs11772-bib-0008" doi="10.1038/nature25443" pmid="29364873" label="8." text="8."}}  (2018). a) Hu W., Lum G. Z., Mastrangeli M., Sitti M., Nature
2018, 554, 81;
- {{cite key="advs11772-bib-0009" doi="10.1063/5.0014918" pmid="32596624" label="9." text="9."}}  (2020). a) Menciassi A., Takeuchi S., Kamm R. D., APL Bioeng.
2020, 4, 020401;
- {{cite key="advs11772-bib-0010" doi="10.1038/nbt.2269" pmid="22820316" label="10." text="10."}}  (2012). Nawroth J. C., Lee H., Feinberg A. W., Ripplinger C. M., McCain M. L., Grosberg A., Dabiri J. O., Parker K. K., Nat. Biotechnol.
2012, 30, 792.
- {{cite key="advs11772-bib-0011" doi="10.1126/science.aaf4292" pmid="27387948" label="11." text="11."}}  (2016). Park S.‐J., Gazzola M., Park K. S., Park S., Di Santo V., Blevins E. L., Lind J. U., Campbell P. H., Dauth S., Capulli A. K., Pasqualini F. S., Ahn S., Cho A., Yuan H., Maoz B. M., Vijaykumar R., Choi J.‐W., Deisseroth K., Lauder G. V., Mah
- {{cite key="advs11772-bib-0012" doi="10.1073/pnas.1516139113" pmid="26976577" label="12." text="12."}}  (2016). a) Raman R., Cvetkovic C., Uzel S. G., Platt R. J., Sengupta P., Kamm R. D., Bashir R., Proc. Natl. Acad. Sci. USA
2016, 113, 3497;
- {{cite key="advs11772-bib-0013" doi="10.1126/scirobotics.abf1571" pmid="34043553" label="13." text="13."}}  (2021). a) Blackiston D., Lederer E., Kriegman S., Garnier S., Bongard J., Levin M., Sci. Rob.
2021, 6, abf1571;
- {{cite key="advs11772-bib-0014" doi="10.1242/dev.140103" pmid="28292845" label="14." text="14."}}  (2017). a) Barkauskas C. E., Chung M.‐I., Fioret B., Gao X., Katsura H., Hogan B. L. M., Development
2017, 144, 986;
- {{cite key="advs11772-bib-0015" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="15." text="15."}}  (2016). a) Baluška F., Levin M., Front. Psychol.
2016, 7, 902;
- {{cite key="advs11772-bib-0016" doi="10.1152/ajplung.00536.2020" pmid="35080188" label="16." text="16."}}  (2022). Boecking C. A., Walentek P., Zlock L. T., Sun D. I., Wolters P. J., Ishikawa H., Jin B.‐J., Haggie P. M., Marshall W. F., Verkman A. S., Finkbeiner W. E., Am. J. Physiol. Lung Cell. Mol. Physiol.
2022, 322, L420.
- {{cite key="advs11772-bib-0017" doi="10.1038/s41598-022-11700-z" pmid="35538146" label="17." text="17."}}  (2022). Stroulios G., Brown T., Moreni G., Kondro D., Dei A., Eaves A., Louis S., Hou J., Chang W., Pajkrt D., Wolthers K. C., Sridhar A., Simmini S., Sci. Rep.
2022, 12, 7673.
- {{cite key="advs11772-bib-0018" doi="10.1016/j.isci.2022.104730" pmid="35942088" label="18." text="18."}}  (2022). Wijesekara P., Yadav P., Perkins L. A., Stolz D. B., Franks J. M., Watkins S. C., Jacome E. R., Brody S. L., Horani A., Xu J., Farimani A. B., Ren X., iScience
2022, 25, 104730.
- {{cite key="advs11772-bib-0019" doi="10.1186/gb-2013-14-10-r115" pmid="24138928" label="19." text="19."}}  (2013). a) Horvath S., Genome Biol.
2013, 14, R115;
- {{cite key="advs11772-bib-0020" doi="10.1093/nar/gkh036" pmid="14681407" label="20." text="20."}}  (2004). Harris M. A., Clark J., Ireland A., Lomax J., Ashburner M., Foulger R., Eilbeck K., Lewis S., Marshall B., Mungall C., Richter J., Rubin G. M., Blake J. A., Bult C., Dolan M., Drabkin H., Eppig J. T., Hill D. P., Ni L., Ringwald M., Balakri
- {{cite key="advs11772-bib-0021" doi="10.1016/s0092-8674(00)80560-7" pmid="9988215" label="21." text="21."}}  (1999). Beddington R. S., Robertson E. J., Cell
1999, 96, 195.
- {{cite key="advs11772-bib-0022" pmid="32119281" label="22." text="22."}}  (2023). Muhr J., Arbor T. C., K. M.
Ackerman, Embryology, Gastrulation, StatPearls Publishing, FL, USA: 
2023.
- {{cite key="advs11772-bib-0023" doi="10.1074/jbc.M414122200" pmid="15668254" label="23." text="23."}}  (2005). a) Wan H., Dingle S., Xu Y., Besnard V., Kaestner K. H., Ang S. L., Wert S., Stahlman M. T., Whitsett J. A., J. Biol. Chem.
2005, 280, 13809;
- {{cite key="advs11772-bib-0024" doi="10.1016/j.ydbio.2004.03.034" pmid="15196959" label="24." text="24."}}  (2004). Wilm B., James R. G., Schultheiss T. M., Hogan B. L., Dev. Biol.
2004, 271, 176.
- {{cite key="advs11772-bib-0025" doi="10.3389/fcell.2021.799772" pmid="35036406" label="25." text="25."}}  (2021). Yan Y., Wang Q., Front. Cell Dev. Biol.
2021, 9, 799772.
- {{cite key="advs11772-bib-0026" doi="10.1073/pnas.1002077107" pmid="20643952" label="26." text="26."}}  (2010). Evseenko D., Zhu Y., Schenke‐Layland K., Kuo J., Latour B., Ge S., Scholes J., Dravid G., Li X., MacLellan W. R., Crooks G. M., Proc. Natl. Acad. Sci. USA
2010, 107, 13742.
- {{cite key="advs11772-bib-0027" doi="10.1242/dev.02829" pmid="17360769" label="27." text="27."}}  (2007). Andoniadou C. L., Signore M., Sajedi E., Gaston‐Massuet C., Kelberman D., Burns A. J., Itasaki N., Dattani M., Martinez‐Barbera J. P., Development
2007, 134, 1499.
- {{cite key="advs11772-bib-0028" doi="10.1016/s0092-8674(00)81143-5" pmid="9546389" label="28." text="28."}}  (1998). Pagan‐Westphal S. M., Tabin C. J., Cell
1998, 93, 25.
- {{cite key="advs11772-bib-0029" doi="10.1016/j.tig.2007.08.014" pmid="18029048" label="29." text="29."}}  (2007). a) Domazet‐Loso T., Brajkovic J., Tautz D., Trends Genet.
2007, 23, 533;
- {{cite key="advs11772-bib-0030" doi="10.1016/j.scr.2020.102048" pmid="33128954" label="30." text="30."}}  (2020). Woappi Y., Altomare D., Creek K. E., Pirisi L., Stem Cell Res.
2020, 49, 102048.
- {{cite key="advs11772-bib-0031" doi="10.1016/j.tcb.2011.10.005" pmid="22130222" label="31." text="31."}}  (2012). Davidson L. A., Trends Cell Biol.
2012, 22, 82.
- {{cite key="advs11772-bib-0032" doi="10.1016/j.tree.2009.08.005" pmid="19800144" label="32." text="32."}}  (2010). Bely A. E., Nyberg K. G., Trends Ecol. Evol.
2010, 25, 161.
- {{cite key="advs11772-bib-0033" doi="10.1111/j.1524-475X.2011.00723.x" pmid="22092802" label="33." text="33."}}  (2011). a) Nuccitelli R., Nuccitelli P., Li C., Narsing S., Pariser D. M., Lui K., Wound Repair Regener.
2011, 19, 645;
- {{cite key="advs11772-bib-0034" doi="10.1101/cshperspect.a041232" pmid="36376081" label="34." text="34."}}  (2023). Sun X., Joost S., Kasper M., Cold Spring Harbor Perspect. Biol.
2023, 15, a041232.
- {{cite key="advs11772-bib-0035" doi="10.1038/s41556-022-01007-6" pmid="36253535" label="35." text="35."}}  (2022). a) Tanaka J., Senpuku H., Ogawa M., Yasuhara R., Ohnuma S., Takamatsu K., Watanabe T., Mabuchi Y., Nakamura S., Ishida S., Sadaoka T., Takaki T., Shirota T., Shimane T., Inoue T., Sakai T., Mori M., Tsuji T., Saito I., Mishima K., Nat. Cell
- {{cite key="advs11772-bib-0036" doi="10.1073/pnas.1916138116" pmid="31796592" label="36." text="36."}}  (2019). a) Pagan‐Diaz G. J., Ramos‐Cruz K. P., Sam R., Kandel M. E., Aydin O., Saif M. T. A., Popescu G., Bashir R., Proc. Natl. Acad. Sci. USA
2019, 116, 25932;
- {{cite key="advs11772-bib-0037" doi="10.1126/science.adh3073" pmid="38060660" label="37." text="37."}}  (2023). a) Nelson B. J., Pané S., Science
2023, 382, 1120;
- {{cite key="advs11772-bib-0038" doi="10.1080/19420889.2021.2005863" pmid="34925687" label="38." text="38."}}  (2021). Abramson C. I., Levin M., Commun. Integr. Biol.
2021, 14, 230.
- {{cite key="advs11772-bib-0039" doi="10.1038/s41591-023-02784-9" pmid="38355974" label="39." text="39."}}  (2024). a) Moqri M., Herzog C., Poganik J. R., Ying K., Justice J. N., Belsky D. W., Higgins‐Chen A. T., Chen B. H., Cohen A. A., Fuellen G., Hagg S., Marioni R. E., Widschwendter M., Fortney K., Fedichev P. O., Zhavoronkov A., Barzilai N., Lasky‐S
- {{cite key="advs11772-bib-0040" doi="10.3390/genes12050611" pmid="33919082" label="40." text="40."}}  (2021). a) Larocca D., Lee J., West M. D., Labat I., Sternberg H., Genes
2021, 12, 611;
- {{cite key="advs11772-bib-0041" doi="10.1186/s13059-019-1824-y" pmid="31767039" label="41." text="41."}}  (2019). Bell C. G., Lowe R., Adams P. D., Baccarelli A. A., Beck S., Bell J. T., Christensen B. C., Gladyshev V. N., Heijmans B. T., Horvath S., Ideker T., Issa J. J., Kelsey K. T., Marioni R. E., Reik W., Relton C. L., Schalkwyk L. C., Teschendorf
- {{cite key="advs11772-bib-0042" doi="10.1016/j.cell.2024.01.049" pmid="38428398" label="42." text="42."}}  (2024). a) Ying K., Tyshkovskiy A., Chen Q., Latorre‐Crespo E., Zhang B., Liu H., Matei‐Dediu B., Poganik J. R., Moqri M., Kirschne K., Lasky‐Su J., Gladyshev V. N., bioRxiv
2024, 613599;
- {{cite key="advs11772-bib-0043" doi="10.1126/sciadv.abg6082" pmid="34172448" label="43." text="43."}}  (2021). Kerepesi C., Zhang B., Lee S. G., Trapp A., Gladyshev V. N., Sci. Adv.
2021, 7, abg6082.
- {{cite key="advs11772-bib-0044" doi="10.1186/s13287-023-03599-8" pmid="38111010" label="44." text="44."}}  (2023). Krasnova O., Kovaleva A., Saveleva A., Kulakova K., Bystrova O., Martynova M., Domnina A., Sopova J., Neganova I., Stem Cell Res. Ther.
2023, 14, 373.
- {{cite key="advs11772-bib-0045" doi="10.1038/s41563-024-01971-4" pmid="39134648" label="45." text="45."}}  (2024). Xu X., Wang W., Liu Y., Backemo J., Heuchel M., Wang W., Nie Y., Iqbal I., Kratz K., Lendlein A., Ma N., Nat. Mater.
2024, 23, 1748.
- {{cite key="advs11772-bib-0046" doi="10.1016/j.plrev.2019.06.001" pmid="31320316" label="46." text="46."}}  (2020). a) Kuchling F., Friston K., Georgiev G., Levin M., Phys. Life Rev.
2020, 33, 88;
- {{cite key="advs11772-bib-0047" doi="10.1083/jcb.201612094" pmid="28003330" label="47." text="47."}}  (2017). a) Bugaj L. J., O'Donoghue G. P., Lim W. A., J. Cell Biol.
2017, 216, 25;
- {{cite key="advs11772-bib-0048" doi="10.1038/s41563-020-00804-4" pmid="33199860" label="48." text="48."}}  (2021). a) Garreta E., Kamm R. D., Chuva de Sousa Lopes S. M., Lancaster M. A., Weiss R., Trepat X., Hyun I., Montserrat N., Nat. Mater.
2021, 20, 145;
- {{cite key="advs11772-bib-0049" doi="10.1016/j.biosystems.2022.104694" pmid="35595194" label="49." text="49."}}  (2022). a) Baluska F., Reber A. S., 
W. B.
Miller, Jr.
, Biosystems
2022, 218, 104694;
- {{cite key="advs11772-bib-0050" doi="10.1093/bioinformatics/bty560" pmid="30423086" label="50." text="50."}}  (2018). Chen S., Zhou Y., Chen Y., Gu J., Bioinformatics
2018, 34, i884.
- {{cite key="advs11772-bib-0051" doi="10.1038/nbt.3519" pmid="27043002" label="51." text="51."}}  (2016). Bray N. L., Pimentel H., Melsted P., Pachter L., Nat. Biotechnol.
2016, 34, 525.
- {{cite key="advs11772-bib-0052" doi="10.12688/f1000research.7563.1" pmid="26925227" label="52." text="52."}}  (2015). Soneson C., Love M. I., Robinson M. D., F1000Research
2015, 4, 1521.
- {{cite key="advs11772-bib-0053" doi="10.1186/gb-2010-11-3-r25" pmid="20196867" label="53." text="53."}}  (2010). Robinson M. D., Oshlack A., Genome Biol.
2010, 11, R25.
- {{cite key="advs11772-bib-0054" doi="10.1186/gb-2014-15-2-r29" pmid="24485249" label="54." text="54."}}  (2014). Law C. W., Chen Y., Shi W., Smyth G. K., Genome Biol.
2014, 15, R29.
- {{cite key="advs11772-bib-0055" doi="10.1053/j.seminoncol.2018.11.002" pmid="30558821" label="55." text="55."}}  (2019). Litman T., Stein W. D., Semin. Oncol.
2019, 46, 3.
- {{cite key="advs11772-bib-0056" doi="10.1186/1741-7007-8-66" pmid="20492640" label="56." text="56."}}  (2010). Domazet‐Loso T., Tautz D., BMC Biol.
2010, 8, 66.
- {{cite key="advs11772-bib-0057" doi="10.1038/nsmb.2660" pmid="23934149" label="57." text="57."}}  (2013). Yan L., Yang M., Guo H., Yang L., Wu J., Li R., Liu P., Lian Y., Zheng X., Yan J., Huang J., Li M., Wu X., Wen L., Lao K., Li R., Qiao J., Tang F., Nat. Struct. Mol. Biol.
2013, 20, 1131.
- {{cite key="advs11772-bib-0058" doi="10.1093/nar/gkad347" pmid="37144459" label="58." text="58."}}  (2023). Kolberg L., Raudvere U., Kuzmin I., Adler P., Vilo J., Peterson H., Nucleic Acids Res.
2023, 51, W207.
- {{cite key="advs11772-bib-0059" doi="10.1093/nar/gkv007" pmid="25605792" label="59." text="59."}}  (2015). Ritchie M. E., Phipson B., Wu D., Hu Y., Law C. W., Shi W., Smyth G. K., Nucleic Acids Res.
2015, 43, 47.
- {{cite key="advs11772-bib-0060" doi="10.1073/pnas.0506580102" pmid="16199517" label="60." text="60."}}  (2005). Subramanian A., Tamayo P., Mootha V. K., Mukherjee S., Ebert B. L., Gillette M. A., Paulovich A., Pomeroy S. L., Golub T. R., Lander E. S., Mesirov J. P., Proc. Natl. Acad. Sci. USA
2005, 102, 15545.
- {{cite key="advs11772-bib-0061" label="61." text="61."}}  (1995). Benjamini Y., Hochberg Y., J. R. Stat. Soc.: Ser. B Stat. Methodol.
1995, 57, 289.
- {{cite key="advs11772-bib-0062" label="62." text="62."}}  (1912). Jaccard P., New Phytol.
1912, 11, 37.
- {{cite key="advs11772-bib-0063" label="63." text="63."}}  (2008). Blondel V. D., Guillaume J.‐L., Lambiotte R., Lefebvre E., J. Stat. Mech.: Theory Exp.
2008, P10008.
- {{cite key="advs11772-bib-0064" doi="10.1093/nar/gkad1025" pmid="37941124" label="64." text="64."}}  (2024). a) Milacic M., Beavers D., Conley P., Gong C., Gillespie M., Griss J., Haw R., Jassal B., Matthews L., May B., Petryszak R., Ragueneau E., Rothfels K., Sevilla C., Shamovsky V., Stephan R., Tiwari K., Varusai T., Weiser J., Wright A., Wu G.
- {{cite key="advs11772-bib-0065" doi="10.1093/nar/gky1128" pmid="30445619" label="65." text="65."}}  (2019). Yevshin I., Sharipov R., Kolmykov S., Kondrakhin Y., Kolpakov F., Nucleic Acids Res.
2019, 47, D100.
