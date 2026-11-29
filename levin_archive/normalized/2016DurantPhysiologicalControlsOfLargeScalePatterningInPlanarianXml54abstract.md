---
title: "Physiological controls of large‐scale patterning in planarian regeneration: a molecular and computational perspective on growth and form"
year: "2016"
doi: "10.1002/reg2.54/abstract"
source_format: "xml"
source_path: "levin_archive\papers\2016DurantPhysiologicalControlsOfLargeScalePatterningInPlanaria.xml"
quality: "ok"
quality_reasons: ""
---

# Physiological controls of large‐scale patterning in planarian regeneration: a molecular and computational perspective on growth and form

## Abstract

Planaria are complex metazoans that repair damage to their bodies and cease remodeling when a correct anatomy has been achieved. This model system offers a unique opportunity to understand how large‐scale anatomical homeostasis emerges from the activities of individual cells. Much progress has been made on the molecular genetics of stem cell activity in planaria. However, recent data also indicate that the global pattern is regulated by physiological circuits composed of ionic and neurotransmitter signaling. Here, we overview the multi‐scale problem of understanding pattern regulation in planaria, with specific focus on bioelectric signaling via ion channels and gap junctions (electrical synapses), and computational efforts to extract explanatory models from functional and molecular data on regeneration. We present a perspective that interprets results in this fascinating field using concepts from dynamical systems theory and computational neuroscience. Serving as a tractable nexus between genetic, physiological, and computational approaches to pattern regulation, planarian pattern homeostasis harbors many deep insights for regenerative medicine, evolutionary biology, and engineering.

## The problem of form in planaria

## Introducing the flatworm model species

Planaria are free‐living tripoblastic animals whose bodyplan (Martín‐Durán et al. {{cite key="reg254-bib-0155" doi="10.1016/j.ydbio.2010.01.018" pmid="20100474" text="reg254-bib-0155"}}) exhibits three major axes of polarity: dorsal/ventral, anterior/posterior (AP), and medial/lateral (with a cryptic left/right asymmetry) (Nogi et al. {{cite key="reg254-bib-0179" doi="10.1080/1357650054200001440" pmid="16028337" text="reg254-bib-0179"}}). Their complex anatomies include musculature of two distinct types (Kobayashi et al. {{cite key="reg254-bib-0116" text="reg254-bib-0116"}}), digestive system (Newmark & Alvarado {{cite key="reg254-bib-0174" doi="10.1038/nrg759" pmid="11972158" text="reg254-bib-0174"}}), and reproductive system (Hyman {{cite key="reg254-bib-0103" text="reg254-bib-0103"}}) complete with germ cells (Wang et al. {{cite key="reg254-bib-0269" doi="10.1101/gad.1951010" pmid="20844018" text="reg254-bib-0269"}}). Moreover, they have a true centralized brain (Sarnat {{cite key="reg254-bib-0229" doi="10.1017/s031716710003537x" pmid="4084864" text="reg254-bib-0229"}}; Pagán {{cite key="reg254-bib-0191" text="reg254-bib-0191"}}), which produces a continuous brain wave frequency as observed by electroencephalogram (Aoki et al. {{cite key="reg254-bib-0012" doi="10.1016/j.neuroscience.2008.11.011" pmid="19063945" text="reg254-bib-0012"}}), and central nervous system (CNS) (Cebrià {{cite key="reg254-bib-0041" doi="10.1016/j.neures.2008.04.005" pmid="18499291" text="reg254-bib-0041"}}). Planaria exhibit complex behaviors, including decision‐making (Inoue et al. {{cite key="reg254-bib-0106" doi="10.1186/s40851-014-0010-z" pmid="26605052" text="reg254-bib-0106"}}) and lateralization (Corning {{cite key="reg254-bib-0056" doi="10.1080/00223980.1964.9916729" pmid="14163619" text="reg254-bib-0056"}}). They also have robust sensory capabilities and organs (Hyman {{cite key="reg254-bib-0103" text="reg254-bib-0103"}}), mediated by photoreceptors (Carpenter et al. {{cite key="reg254-bib-0040" doi="10.1007/BF00224579" pmid="4836487" text="reg254-bib-0040"}}) and various receptors in their auricles (MacRae {{cite key="reg254-bib-0149" doi="10.1007/BF00337119" pmid="4881294" text="reg254-bib-0149"}}; Asano et al. {{cite key="reg254-bib-0014" doi="10.1242/jeb.201.9.1263" pmid="9547303" text="reg254-bib-0014"}}). Aside from chemical and mechanical cues, they also have the ability to sense electrostatic (Brown {{cite key="reg254-bib-0036" text="reg254-bib-0036"}}), radioactive (Brown & Park {{cite key="reg254-bib-0038" doi="10.1038/202469a0" pmid="14167828" text="reg254-bib-0038"}}), and magnetic aspects (Brown {{cite key="reg254-bib-0036" text="reg254-bib-0036"}}, {{cite key="reg254-bib-0037" doi="10.1038/209533b0" pmid="5919597" text="reg254-bib-0037"}}) of their environment.

The most unique aspect of this model species is that they are true champions of regeneration, able to replace any body part that is amputated (Morgan {{cite key="reg254-bib-0168" text="reg254-bib-0168"}}) while recapitulating proper organ size (Hill & Petersen {{cite key="reg254-bib-0092" doi="10.1242/dev.123612" pmid="26525673" text="reg254-bib-0092"}}). They also continuously remodel their bodies, maintaining proportions suitable to available food supply (Oviedo et al. {{cite key="reg254-bib-0187" doi="10.1002/dvdy.10228" pmid="12557210" text="reg254-bib-0187"}}; González‐Estévez & Saló {{cite key="reg254-bib-0085" doi="10.1007/s10495-009-0445-4" pmid="20069458" text="reg254-bib-0085"}}; Forsthoefel et al. {{cite key="reg254-bib-0073" doi="10.1016/j.ydbio.2011.05.669" pmid="21664348" text="reg254-bib-0073"}}; Beane et al. {{cite key="reg254-bib-0020" doi="10.1242/dev.086900" pmid="23250205" text="reg254-bib-0020"}}), and appear to have solved the problem of aging by continuous regeneration of their soma. While the implications of this for human regenerative medicine and stem cell biology have been expertly discussed (Sanchez Alvarado {{cite key="reg254-bib-0227" doi="10.1016/j.crvi.2007.05.005" pmid="17631444" text="reg254-bib-0227"}}; Moraczewski et al. {{cite key="reg254-bib-0167" doi="10.1387/ijdb.072335jm" pmid="18311712" text="reg254-bib-0167"}}; Rossi et al. {{cite key="reg254-bib-0225" doi="10.1007/s00018-007-7426-y" pmid="18030424" text="reg254-bib-0225"}}; Gentile et al. {{cite key="reg254-bib-0083" doi="10.1242/dmm.006692" pmid="21135057" text="reg254-bib-0083"}}), we focus here on another aspect highlighted by these remarkable creatures: the control of large‐scale shape.

## Big questions of planarian regeneration: beyond cell differentiation

A fuller appreciation of the major gaps in our knowledge can be gained by taking an engineering approach: how would we build a robot that exhibited the observed repair and remodeling properties? It becomes immediately apparent that knowing the genes necessary for regeneration to occur (and their interactions) is not sufficient. A planarian body must recognize damage, and harness individual cells to rebuild exactly what is missing (in the right place, of the appropriate scale, and correctly oriented; Fig. 1A−A″). Most important, although not often discussed in the pursuit of *initiating* therapeutic regeneration, is how cells know when to stop. A crucial part of the planarian regenerative response is that each worm has a specific target morphology that, when achieved, causes rapid proliferation and remodeling to cease. A thought experiment (Fig. 1B−E) reveals the fact that, despite recent molecular insights, none of our models really address how target morphology is specified to make (even incorrect) predictions about situations in which this property is directly challenged. Importantly, these issues have implications well beyond planaria, as understanding the relationship between cellular growth control and large‐scale anatomical metrics is central to mammalian regeneration, cancer, and bioengineering of synthetic constructs (Doursat et al. {{cite key="reg254-bib-0065" text="reg254-bib-0065"}}; Lobo et al. {{cite key="reg254-bib-0148" doi="10.1098/rsif.2013.0918" pmid="24402915" text="reg254-bib-0148"}}).

Thus, we take an information processing perspective to reverse engineering the planarian's robust pattern memory (Lobo et al. {{cite key="reg254-bib-0144" doi="10.1371/journal.pcbi.1002481" pmid="22570595" text="reg254-bib-0144"}}) and abstract from the details of molecular pathways to ask: what control algorithms do individual cells and cell networks use to correctly integrate their activities toward a complex outcome with high reproducibility? What information is stored, processed, and communicated among which regions, to drive correct dynamical patterning and termination of regeneration? What measurements are being made in this system (size, shape, topology) and at what scales to enable precise coordination of three‐dimensional anatomy? What head shape will hybrid bodies make? How many heads will appear on circular fragments (one continuous wound all around the periphery) in worms treated with various reagents? Answers to these questions are not available from existing data, because we still largely lack the conceptual tools to integrate genetic and functional data into multi‐scale models that describe not only pathways but emergent patterning decision‐making. However, a number of recent studies shed light on aspects of this long‐term goal.

Here, we first briefly review what is known about the biochemical cues that regulate patterning. Then, we focus on recent data involving several novel pathways that are beginning to provide experimental access to questions about target morphology and large‐scale pattern control: ion channels, gap junctions (GJs) (electrical synapses), and neurotransmitters (Fig. 2). We discuss the potential implications of the fact that the prodigious information processing required to implement the planarian's feats make use of precisely the same basic molecular components by which brains implement memory, decision‐making, and distributed control of biochemical events to the service of higher‐level goal states. Finally, we discuss the need for generative, algorithmic models of patterning, and highlight recent efforts to harness computer science and artificial intelligence toward helping human scientists extract understanding from the ever‐growing deluge of data.

## Molecular genetic controls of planarian regeneration

The first step in any regenerative process is to detect that damage has occurred―that the current shape is not the correct shape. Within 30 min of cutting, a planarian initiates closure of the wound (Rink {{cite key="reg254-bib-0219" doi="10.1007/s00427-012-0426-4" pmid="23138344" text="reg254-bib-0219"}}) and begins regulation of the gene expression and physiological signaling required for proper patterning of the regenerating worm (Wenemoser et al. {{cite key="reg254-bib-0272" doi="10.1101/gad.187377.112" pmid="22549959" text="reg254-bib-0272"}}). This wound response is potentially triggered by reactive oxygen species which burst within minutes of wounding (Pirotte et al. {{cite key="reg254-bib-0207" doi="10.1155/2015/392476" pmid="26180588" text="reg254-bib-0207"}}), a damage signal conserved across regenerative organisms (Erler & Monaghan {{cite key="reg254-bib-0068" doi="10.1016/j.bbagrm.2014.07.021" pmid="25088176" text="reg254-bib-0068"}}). At 3 h *runt‐1* is expressed in neoblasts allowing for neoblast specification, and between 3 and 12 h genes expressing patterning factors are expressed subepidermally (Wenemoser et al. {{cite key="reg254-bib-0272" doi="10.1101/gad.187377.112" pmid="22549959" text="reg254-bib-0272"}}). This gene expression is coupled with a wound‐specific, apoptotic response that occurs between 1 and 4 h (Pellettieri et al. {{cite key="reg254-bib-0197" doi="10.1016/j.ydbio.2009.09.015" pmid="19766622" text="reg254-bib-0197"}}). Between 6 and 12 h, in the epidermis, extracellular matrix remodeling proteins are expressed, as well as an activator of the Notch signaling pathway (Wenemoser et al. {{cite key="reg254-bib-0272" doi="10.1101/gad.187377.112" pmid="22549959" text="reg254-bib-0272"}}). At this time, *fst* is also expressed, which is required for the initiation of regeneration of lost tissue (Gaviño et al. {{cite key="reg254-bib-0082" doi="10.7554/eLife.00247" pmid="24040508" text="reg254-bib-0082"}}). Alongside the required gene expression, the regenerating planarian also experiences two peaks of mitotic activity, the first being across the entire body in response to injury and the second involving a recruitment of neoblasts to the wound site (Wenemoser & Reddien {{cite key="reg254-bib-0271" doi="10.1016/j.ydbio.2010.06.017" pmid="20599901" text="reg254-bib-0271"}}). Once a blastema is formed, cells begin differentiation. The transition of the neoblasts to enter their differentiating state has been determined to be extracellular‐signal‐related kinase (ERK) dependent (Tasaki et al. {{cite key="reg254-bib-0254" doi="10.1242/dev.060764" pmid="21610023" text="reg254-bib-0254"}}) and their differentiation according to axial polarity is regulated by epidermal growth factor receptor (Fraguas et al. {{cite key="reg254-bib-0074" doi="10.1242/dev.101345" pmid="24700819" text="reg254-bib-0074"}}) and JNK signaling (Almuedo‐Castillo et al. {{cite key="reg254-bib-0011" doi="10.1371/journal.pgen.1004400" pmid="24922054" text="reg254-bib-0011"}}; Tejada‐Romero et al. {{cite key="reg254-bib-0255" doi="10.1242/dev.115139" pmid="26062938" text="reg254-bib-0255"}}).

Subsequent control mechanisms begin determining neoblast fate (Umesono {{cite key="reg254-bib-0264" text="reg254-bib-0264"}}) and the eventual tissue specification of stem cell progeny. After an amputation, neoblasts migrate to the wound site to develop a blastema through proliferation, which is, in part, regulated via PTEN through TOR signaling (Oviedo et al. {{cite key="reg254-bib-0188" doi="10.1242/dmm.000117" pmid="19048075" text="reg254-bib-0188"}}). SMG‐1 acts to keep growth in response to injury in check as mTOR signaling drives the process forward (Gonzalez‐Estevez et al. {{cite key="reg254-bib-0087" doi="10.1371/journal.pgen.1002619" pmid="22479207" text="reg254-bib-0087"}}). Some neoblasts express specific, lineage restricted transcription factors during regeneration and remodeling (Scimone et al. {{cite key="reg254-bib-0234" doi="10.1016/j.stemcr.2014.06.001" pmid="25254346" text="reg254-bib-0234"}}), thus suggesting that neoblasts are specialized to a particular fate before they produce undifferentiated blastema cells with particular identities that they will adopt (Reddien {{cite key="reg254-bib-0212" doi="10.1242/dev.080499" pmid="23404104" text="reg254-bib-0212"}}).

The new cells must then become appropriately arranged to establish correct polarity across all three of the body axes. Most of the work to date involves identifying the gene expression and signaling pathways necessary for this step, especially the Wnt signaling pathway. Knockdown of β‐catenin resulted in double‐headed or radial hypercephalized worms (Iglesias et al. {{cite key="reg254-bib-0104" doi="10.1242/dev.020289" pmid="18287199" text="reg254-bib-0104"}}; Petersen & Reddien {{cite key="reg254-bib-0201" doi="10.1126/science.1149943" pmid="18063755" text="reg254-bib-0201"}}) and upregulation of β‐catenin via APC‐1 and axin knockdown produced two‐tailed worms (Gurley et al. {{cite key="reg254-bib-0089" doi="10.1126/science.1150029" pmid="18063757" text="reg254-bib-0089"}}; Iglesias et al. {{cite key="reg254-bib-0105" doi="10.1016/j.ydbio.2011.07.013" pmid="21806978" text="reg254-bib-0105"}}). The bone morphogenetic protein signaling pathway largely mediates the dorsal/ventral axis as well as the dorsal planarian midline (Reddien et al. {{cite key="reg254-bib-0213" doi="10.1242/dev.007138" pmid="17942485" text="reg254-bib-0213"}}) and, when disrupted, resulted in ectopic ventral sides of the planarian (Molina et al. {{cite key="reg254-bib-0164" doi="10.1016/j.ydbio.2007.08.019" pmid="17905225" text="reg254-bib-0164"}}; Orii & Watanabe {{cite key="reg254-bib-0184" doi="10.1111/j.1440-169X.2007.00931.x" pmid="17501910" text="reg254-bib-0184"}}). When proper axes are established via these signaling pathways, organs and structures need to be properly placed (Roberts‐Galbraith & Newmark {{cite key="reg254-bib-0222" doi="10.1016/j.gde.2015.01.009" pmid="25703843" text="reg254-bib-0222"}}) and then in turn maintained homeostatically (Lin & Pearson {{cite key="reg254-bib-0137" doi="10.1242/dev.101915" pmid="24523458" text="reg254-bib-0137"}}). Polarity determinants and those that pattern organ structures exhibit considerable crossover. For example, *PBX/extradenticle* is required for the proper patterning of several organ structures, but is also involved in the regulation of polarity genes such as *notum* and *wnt1* (Blassberg et al. {{cite key="reg254-bib-0028" doi="10.1242/dev.082982" pmid="23318635" text="reg254-bib-0028"}}).

A planarian constantly scales and remodels to maintain its appropriate morphology. Autophagy allows the animals to adapt to their environment in times of stress, regulated in part by *Gtdap‐1* (González‐Estévez et al. {{cite key="reg254-bib-0086" doi="10.1073/pnas.0703588104" pmid="17686979" text="reg254-bib-0086"}}), whether it is due to injury or starvation. Regeneration after amputation also requires re‐sizing and scaling according to the new size of the planarian fragment. Alongside the initial apoptotic response at the blastema induced by wounding, there is a second apoptotic response that occurs systemically 3 days post‐amputation (Pellettieri et al. {{cite key="reg254-bib-0197" doi="10.1016/j.ydbio.2009.09.015" pmid="19766622" text="reg254-bib-0197"}}). This is thought to allow for the worm to allometrically re‐scale according to its new size after tissue loss and is mediated by JNK activation (Almuedo‐Castillo et al. {{cite key="reg254-bib-0011" doi="10.1371/journal.pgen.1004400" pmid="24922054" text="reg254-bib-0011"}}). Whether it is induced by injury or an environmental factor requiring adaptive change, the ability to remodel existing tissues is crucial for the planarians’ pattern homeostasis.

## Endogenous bioelectric controls of planarian regeneration

It is clear that molecular details of cell signaling and stem cell specification are becoming ever more understood. How can we synthesize these reductive advances at the molecular level into predictive, systems‐level understanding of large‐scale planarian shape? Complexity, robustness, and emergence are some of the most difficult open problems in science today (Kauffman & Clayton {{cite key="reg254-bib-0113" text="reg254-bib-0113"}}, Fernandez et al. {{cite key="reg254-bib-0072" text="reg254-bib-0072"}}; Hoel et al. {{cite key="reg254-bib-0093" doi="10.1073/pnas.1314922110" pmid="24248356" text="reg254-bib-0093"}}). Fortunately, we have a possible roadmap: neuroscience has long faced the issue of functionally linking higher, emergent levels of system control to molecular pathways.

## Hypothesis: taking a cue from brain function

Most of the work in regeneration is focused on biochemical signals, such as secreted molecules and transcriptional networks. However, a number of classical studies in planaria have examined the role of biophysical signals in this process—in particular, those mediated by electrical forces (Hyman {{cite key="reg254-bib-0102" text="reg254-bib-0102"}}; Marsh & Beams {{cite key="reg254-bib-0154" doi="10.1002/jcp.1030390203" pmid="14946235" text="reg254-bib-0154"}}; Bonaventure {{cite key="reg254-bib-0029" pmid="13480046" text="reg254-bib-0029"}}; Lange & Steele {{cite key="reg254-bib-0119" doi="10.1111/j.1432-0436.1978.tb00965.x" pmid="680426" text="reg254-bib-0119"}}). More recent work on the instructive patterning roles of bioelectrical gradients in vertebrate regeneration, development, and cancer (reviewed in Stewart et al. {{cite key="reg254-bib-0247" doi="10.1002/bies.20656" pmid="17935197" text="reg254-bib-0247"}}; Adams {{cite key="reg254-bib-0002" doi="10.1089/ten.tea.2008.0080" pmid="18601591" text="reg254-bib-0002"}}; Adams & Levin {{cite key="reg254-bib-0003" doi="10.1007/s00441-012-1329-4" pmid="22350846" text="reg254-bib-0003"}}; Levin {{cite key="reg254-bib-0130" doi="10.1091/mbc.E13-12-0708" pmid="25425556" text="reg254-bib-0130"}}; Mustard & Levin {{cite key="reg254-bib-0172" text="reg254-bib-0172"}}) has made use of molecular physiology to study the sources, consequences, and transduction mechanisms of endogenous ionic signaling in non‐excitable tissues (Fig. 3). This work is now being extended to planaria (Barghouth et al. {{cite key="reg254-bib-0017" doi="10.1016/j.bbamem.2015.02.024" pmid="25749155" text="reg254-bib-0017"}}). The information processing capabilities of the planarian body exhibit robustness, distributed (long‐range) integration, decision‐making, and cellular activity that drives changes until the correct anatomical end‐state is reached. These properties suggested investigating possible roles of pathways used by the CNS to perform similar functions (e.g., memory and goal‐directed activity) (Pezzulo & Levin {{cite key="reg254-bib-0204" doi="10.1039/c5ib00221d" pmid="26571046" text="reg254-bib-0204"}}). In the brain, adaptive, flexible programs are implemented by electrical circuits consisting of GJs, ion channels, and neurotransmitters.

Interestingly, ion channels and the resulting bioelectrical gradients are evolutionarily far older than brains (Borgens {{cite key="reg254-bib-0031" doi="10.1016/s0074-7696(08)61793-3" pmid="6749746" text="reg254-bib-0031"}}; Levin et al. {{cite key="reg254-bib-0135" doi="10.1159/000091915" pmid="16679764" text="reg254-bib-0135"}}). Cells were using this versatile medium for communication and coupling physiology to cell behavior long before nervous systems evolved to optimize them for fast muscle control during behavior (Keijzer et al. {{cite key="reg254-bib-0115" text="reg254-bib-0115"}}; Gao et al. {{cite key="reg254-bib-0081" doi="10.1126/scisignal.aab0562" pmid="26012633" text="reg254-bib-0081"}}; Prindle et al. {{cite key="reg254-bib-0209" doi="10.1038/nature15709" pmid="26503040" text="reg254-bib-0209"}}). A now classic body of work in this field (Jaffe {{cite key="reg254-bib-0110" doi="10.1098/rstb.1981.0160" pmid="6117911" text="reg254-bib-0110"}}; Nuccitelli et al. {{cite key="reg254-bib-0181" doi="10.1002/bies.950050616" pmid="2436612" text="reg254-bib-0181"}}; Borgens et al. {{cite key="reg254-bib-0032" text="reg254-bib-0032"}}; Pullar {{cite key="reg254-bib-0210" text="reg254-bib-0210"}}) has been augmented by modern molecular approaches in the last two decades showing that trans‐epithelial electric fields (Robinson & Messerli {{cite key="reg254-bib-0223" text="reg254-bib-0223"}}; Yamashita {{cite key="reg254-bib-0280" doi="10.1016/j.bbrc.2012.12.115" pmid="23291175" text="reg254-bib-0280"}}), ion currents (Smith & Trimarchi {{cite key="reg254-bib-0245" doi="10.1152/ajpcell.2001.280.1.C1" pmid="11121371" text="reg254-bib-0245"}}; Reid & Zhao {{cite key="reg254-bib-0214" doi="10.4161/cib.4.5.16182" pmid="22046453" text="reg254-bib-0214"}}), and resting potential gradients (Levin et al. {{cite key="reg254-bib-0134" doi="10.1016/s0092-8674(02)00939-x" pmid="12372302" text="reg254-bib-0134"}}; Adams et al. {{cite key="reg254-bib-0004" doi="10.1242/dev.02341" pmid="16554361" text="reg254-bib-0004"}}, {{cite key="reg254-bib-0008" doi="10.1113/JP271930" pmid="26864374" text="reg254-bib-0008"}}) within many tissue types serve as instructive signals for pattern regulation. Similar bioelectrical regulatory mechanisms have been shown in mammalian systems, both in vivo (Zhao et al. {{cite key="reg254-bib-0286" doi="10.1038/nature04925" pmid="16871217" text="reg254-bib-0286"}}; Lange et al. {{cite key="reg254-bib-0120" doi="10.1089/scd.2010.0484" pmid="21126173" text="reg254-bib-0120"}}; Leppik et al. {{cite key="reg254-bib-0122" doi="10.1038/srep18353" pmid="26678416" text="reg254-bib-0122"}}) and in vitro (Sundelacruz et al. {{cite key="reg254-bib-0250" doi="10.1371/journal.pone.0003737" pmid="19011685" text="reg254-bib-0250"}}, {{cite key="reg254-bib-0252" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="reg254-bib-0252"}}, {{cite key="reg254-bib-0253" doi="10.1016/j.biomaterials.2013.05.040" pmid="23764116" text="reg254-bib-0253"}}), and in a plethora of studies on aquatic vertebrate model species in the contexts of wound healing (Kucerova et al. {{cite key="reg254-bib-0117" doi="10.1002/jcp.22488" pmid="20945376" text="reg254-bib-0117"}}; Sebastian et al. {{cite key="reg254-bib-0235" doi="10.1038/jid.2014.502" pmid="25431847" text="reg254-bib-0235"}}; Zhang & Bei {{cite key="reg254-bib-0283" doi="10.1111/wrr.12347" pmid="26220146" text="reg254-bib-0283"}}), regeneration (Adams et al. {{cite key="reg254-bib-0005" doi="10.1242/dev.02812" pmid="17329365" text="reg254-bib-0005"}}, {{cite key="reg254-bib-0006" doi="10.1242/bio.20133665" pmid="23519324" text="reg254-bib-0006"}}; Monteiro et al. {{cite key="reg254-bib-0166" doi="10.1371/journal.pone.0092594" pmid="24671205" text="reg254-bib-0166"}}), development (Dahal et al. {{cite key="reg254-bib-0059" doi="10.1242/dev.078592" pmid="22949619" text="reg254-bib-0059"}}; Pai et al. {{cite key="reg254-bib-0192" doi="10.1242/dev.073759" pmid="22159581" text="reg254-bib-0192"}}, {{cite key="reg254-bib-0193" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="reg254-bib-0193"}}; Perathoner et al. {{cite key="reg254-bib-0198" doi="10.1371/journal.pgen.1004080" pmid="24453984" text="reg254-bib-0198"}}; Lobikin et al. {{cite key="reg254-bib-0141" doi="10.1387/ijdb.150198ml" pmid="26198143" text="reg254-bib-0141"}}), and cancer (Chernet & Levin, {{cite key="reg254-bib-0049" doi="10.4172/2324-9110.S1-002" pmid="25525610" text="reg254-bib-0049"}}, {{cite key="reg254-bib-0050" doi="10.1242/dmm.010835" pmid="23471912" text="reg254-bib-0050"}}, {{cite key="reg254-bib-0051" doi="10.18632/oncotarget.1935" pmid="24830454" text="reg254-bib-0051"}}; Yang & Brackenbury {{cite key="reg254-bib-0281" doi="10.3389/fphys.2013.00185" pmid="23882223" text="reg254-bib-0281"}}; Djamgoz et al. {{cite key="reg254-bib-0062" doi="10.1098/rstb.2013.0092" pmid="24493741" text="reg254-bib-0062"}}). The intrinsic dynamics of bioelectric signaling (Cervera et al. {{cite key="reg254-bib-0042" doi="10.1021/jp508304h" pmid="25286866" text="reg254-bib-0042"}}, {{cite key="reg254-bib-0043" doi="10.1021/jp512900x" pmid="25622192" text="reg254-bib-0043"}}; Law & Levin {{cite key="reg254-bib-0121" doi="10.1186/s12976-015-0019-9" pmid="26472354" text="reg254-bib-0121"}}), the transduction machinery that allows voltage changes and ion flows to regulate gene expression and chromatin states (Carneiro et al. {{cite key="reg254-bib-0039" doi="10.1186/1471-213X-11-29" pmid="21599922" text="reg254-bib-0039"}}; Tseng & Levin {{cite key="reg254-bib-0259" doi="10.1002/ar.22495" pmid="22933452" text="reg254-bib-0259"}}), and the downstream transcriptional targets of electrically mediated signaling (Pai et al. {{cite key="reg254-bib-0194" doi="10.1002/reg2.48" pmid="27499876" text="reg254-bib-0194"}}) have been extensively reviewed (McCaig et al. {{cite key="reg254-bib-0157" doi="10.1152/physrev.00020.2004" pmid="15987799" text="reg254-bib-0157"}}; Stewart et al. {{cite key="reg254-bib-0247" doi="10.1002/bies.20656" pmid="17935197" text="reg254-bib-0247"}}; Sundelacruz et al. {{cite key="reg254-bib-0251" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="reg254-bib-0251"}}; Funk {{cite key="reg254-bib-0078" text="reg254-bib-0078"}}; Bates {{cite key="reg254-bib-0018" doi="10.1146/annurev-cellbio-100814-125338" pmid="26566112" text="reg254-bib-0018"}}). Interestingly, the transduction of bioelectric states into downstream second messenger and nuclear events often involves neurotransmitters such as serotonin (Fukumoto et al. {{cite key="reg254-bib-0077" doi="10.1016/j.cub.2005.03.044" pmid="15886096" text="reg254-bib-0077"}}; Blackiston et al. {{cite key="reg254-bib-0025" doi="10.1242/dmm.005561" pmid="20959630" text="reg254-bib-0025"}}, {{cite key="reg254-bib-0026" doi="10.1007/s13311-014-0317-7" pmid="25449797" text="reg254-bib-0026"}}; Lobikin et al. {{cite key="reg254-bib-0140" doi="10.1126/scisignal.aac6609" pmid="26443706" text="reg254-bib-0140"}}), but can also occur via clustering of RAS molecules (Zhou et al. {{cite key="reg254-bib-0287" doi="10.1126/science.aaa5619" pmid="26293964" text="reg254-bib-0287"}}) and voltage‐sensitive phosphatases (Murata et al. {{cite key="reg254-bib-0171" doi="10.1038/nature03650" pmid="15902207" text="reg254-bib-0171"}}; Okamura & Dixon {{cite key="reg254-bib-0182" doi="10.1152/physiol.00035.2010" pmid="21357898" text="reg254-bib-0182"}}). This biophysical layer of control not only guides individual cell functions like migration and differentiation, but also allows cellular networks to communicate and process global information for large‐scale patterning (Adams & Levin {{cite key="reg254-bib-0003" doi="10.1007/s00441-012-1329-4" pmid="22350846" text="reg254-bib-0003"}}; Levin {{cite key="reg254-bib-0128" doi="10.1002/wsbm.1236" pmid="23897652" text="reg254-bib-0128"}}, {{cite key="reg254-bib-0129" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="reg254-bib-0129"}}, {{cite key="reg254-bib-0007" doi="10.1387/ijdb.140207ml" pmid="25896279" text="reg254-bib-0007"}}; Mustard & Levin {{cite key="reg254-bib-0172" text="reg254-bib-0172"}}). While endogenous electric fields provide long‐range guidance cues for a variety of galvanotactic cell types (Kucerova et al. {{cite key="reg254-bib-0117" doi="10.1002/jcp.22488" pmid="20945376" text="reg254-bib-0117"}}; Meng et al. {{cite key="reg254-bib-0163" doi="10.1016/j.expneurol.2010.11.002" pmid="21092738" text="reg254-bib-0163"}}; Reid et al. {{cite key="reg254-bib-0215" doi="10.4161/cib.4.4.15545" pmid="21966572" text="reg254-bib-0215"}}; Sun et al. {{cite key="reg254-bib-0249" doi="10.1016/j.cub.2013.02.026" pmid="23541726" text="reg254-bib-0249"}}; Ozkucur et al. {{cite key="reg254-bib-0190" doi="10.1007/s00018-014-1632-1" pmid="24788043" text="reg254-bib-0190"}}), spatiotemporal patterns of resting potential regulate mitosis and differentiation (Cone & Cone {{cite key="reg254-bib-0054" doi="10.1126/science.56781" pmid="56781" text="reg254-bib-0054"}}; Sundelacruz et al. {{cite key="reg254-bib-0250" doi="10.1371/journal.pone.0003737" pmid="19011685" text="reg254-bib-0250"}}).

Together, these diverse modes of ionic signaling enable organ‐level control, setting size of appendages (Perathoner et al. {{cite key="reg254-bib-0198" doi="10.1371/journal.pgen.1004080" pmid="24453984" text="reg254-bib-0198"}}) and programming identity of tissues, such as converting gut tissues into an eye with a bioelectrical perturbation (Pai et al. {{cite key="reg254-bib-0192" doi="10.1242/dev.073759" pmid="22159581" text="reg254-bib-0192"}}). Recently, we hypothesized that these neural‐like mechanisms and strategies are conserved―utilized by the planarian body in making decisions about growth and form (Pezzulo & Levin {{cite key="reg254-bib-0204" doi="10.1039/c5ib00221d" pmid="26571046" text="reg254-bib-0204"}}). This hypothesis makes a number of predictions, which have been tested by recent work that has implicated all of these bioelectric signaling mechanisms in the regulation of global pattern in planaria (Fig. 4).

## Prediction 1: Neurotransmitters regulate form, not only behavior

The first prediction of the brain analogy is the involvement of neurotransmitters in pattern regulation (not only in the control of behavior). Neurotransmitters and their receptors are widely present in flatworms (Ribeiro et al. {{cite key="reg254-bib-0218" doi="10.1017/S0031182005008565" pmid="16569290" text="reg254-bib-0218"}}), and surveys have revealed numerous effects of neurotransmitter modulation on planarian regeneration (Villar & Schaeffer {{cite key="reg254-bib-0268" pmid="7911023" text="reg254-bib-0268"}}). Indeed, recent work has shown that the dynamics of neurotransmitter signaling can alter regenerative morphology. A key study that was originally designed to develop sophisticated anti‐parasitic therapeutics now has implicated neurotransmitters as important factors in the regulation of polarity. Praziquantel, an anti‐parasitic, synthetic compound which increases the permeability of the tegument to Ca2+, induced bipolar phenotypes in planaria (Chan et al. {{cite key="reg254-bib-0046" doi="10.1371/journal.ppat.1003942" pmid="24586156" text="Chan, 2014"}}) and can be rescued with exogenous serotonin (Chan et al. {{cite key="reg254-bib-0047" doi="10.1371/journal.pntd.0004063" pmid="26367744" text="reg254-bib-0047"}}). A broad drug screen designed to identify other potential anti‐parasitic drugs like praziquantel also screened for patterning defects and found cholinergic, dopaminergic, and serotonergic drugs all induced changes in planarian regenerative polarity (Chan et al. {{cite key="reg254-bib-0046" doi="10.1371/journal.ppat.1003942" pmid="24586156" text="Chan, 2014"}}). This included but was not limited to pharmaceuticals that are commonly prescribed to human patients, such as the selective serotonin re‐uptake inhibitor fluoxetine, which induced a headless phenotype, and the antipsychotic dopamine antagonist haloperidol, which induced both double‐headed and headless phenotypes (Fig. 4A).

Serotonin signaling has been implicated in regulating cell activity and pattern in embryonic left−right asymmetry (Fukumoto et al. {{cite key="reg254-bib-0076" doi="10.1159/000088451" pmid="16280633" text="reg254-bib-0076"}}, {{cite key="reg254-bib-0077" doi="10.1016/j.cub.2005.03.044" pmid="15886096" text="reg254-bib-0077"}}), neural growth (Blackiston et al. {{cite key="reg254-bib-0026" doi="10.1007/s13311-014-0317-7" pmid="25449797" text="reg254-bib-0026"}}), and metastasis (Blackiston et al. {{cite key="reg254-bib-0025" doi="10.1242/dmm.005561" pmid="20959630" text="reg254-bib-0025"}}). Interestingly, serotonin has been shown to regulate gap junctional communication (GJC) (Rorig & Sutor {{cite key="reg254-bib-0224" doi="10.1111/j.1460-9568.1996.tb01312.x" pmid="8921259" text="reg254-bib-0224"}}; Orellana et al. {{cite key="reg254-bib-0183" doi="10.1016/j.neuropharm.2013.02.020" pmid="23499663" text="reg254-bib-0183"}}) whilst also being a GJ permeable morphogen (Levin {{cite key="reg254-bib-0123" doi="10.1002/bdrc.20078" pmid="17061264" text="reg254-bib-0123"}}; Gairhe et al. {{cite key="reg254-bib-0080" doi="10.1152/ajplung.00183.2012" pmid="22923644" text="reg254-bib-0080"}}), which suggests the possibility of feedback loops with rich and complex behavior. Thus, the voltage−serotonin control cycle may function beyond the CNS, forming a second messenger pathway for the control of intracellular events by bioelectric signaling. With better techniques to help visualize cellular networks such as photo‐uncaging (Li & Zheng {{cite key="reg254-bib-0136" doi="10.1039/c2pp05342j" pmid="22252510" text="reg254-bib-0136"}}; Rea et al. {{cite key="reg254-bib-0211" doi="10.1016/j.chembiol.2013.11.005" pmid="24333002" text="reg254-bib-0211"}}) and neurotransmitter reporters (Balaconis & Clark {{cite key="reg254-bib-0016" doi="10.1021/ac301137c" pmid="22725692" text="reg254-bib-0016"}}), exciting future discoveries no doubt await the characterization of neurotransmitter activity throughout the planarian regenerative process.

## Prediction 2: Bioelectric circuits determine anterior−posterior polarity and morphallaxis

In the CNS, the function of bioelectric circuits triggers recall of specific compound memories and complex (modular) behaviors (Maisto et al. {{cite key="reg254-bib-0151" doi="10.1098/rsif.2014.1335" pmid="25652466" text="reg254-bib-0151"}}). The brain offers a paradigm of how cellular signaling gives rise to integrated decision‐making and goal‐driven activity at the whole organism level. Thus, a second prediction is that modulation of ion‐channel‐dependent bioelectric states during regeneration should be able to specifically alter coherent (large‐scale) properties, such as anatomical re‐specification and scaling. An emerging theme in developmental bioelectricity studies is that, while cell migration is guided by electric fields (McCaig et al. {{cite key="reg254-bib-0157" doi="10.1152/physrev.00020.2004" pmid="15987799" text="reg254-bib-0157"}}), anatomical specification appears to be determined in part by the spatial distribution of resting potentials of cells, *V*
mem (Levin {{cite key="reg254-bib-0126" doi="10.1002/bies.201100136" pmid="22237730" text="reg254-bib-0126"}}; Levin & Stevenson {{cite key="reg254-bib-0133" doi="10.1146/annurev-bioeng-071811-150114" pmid="22809139" text="reg254-bib-0133"}}), as has been shown for pre‐patterning of the face (Vandenberg et al. {{cite key="reg254-bib-0266" doi="10.1002/dvdy.22685" pmid="21761475" text="reg254-bib-0266"}}) and brain (Pai et al. {{cite key="reg254-bib-0193" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="reg254-bib-0193"}}) and for induction of eyes (Pai et al. {{cite key="reg254-bib-0192" doi="10.1242/dev.073759" pmid="22159581" text="reg254-bib-0192"}}) in vertebrate models. Involvement of bioelectric signaling in regeneration is reviewed by Levin ({{cite key="reg254-bib-0125" doi="10.1016/j.semcdb.2009.04.013" pmid="19406249" text="reg254-bib-0125"}}) and Stewart et al. ({{cite key="reg254-bib-0247" doi="10.1002/bies.20656" pmid="17935197" text="reg254-bib-0247"}}).

## Anterior−posterior polarity

An inverse drug screen implicated the H,K‐ATPase in AP patterning; it was subsequently shown to underlie the planarian endogenous bioelectric gradient (Beane et al. {{cite key="reg254-bib-0019" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" text="reg254-bib-0019"}}). This process appears to be conserved, since the H,K‐ATPase also regulates *V*
mem in mammals for proper functionality of the gut and cochlea (Shibata et al. {{cite key="reg254-bib-0239" doi="10.1152/ajpcell.00266.2006" pmid="16822945" text="reg254-bib-0239"}}; Kaufhold et al. {{cite key="reg254-bib-0114" doi="10.1053/j.gastro.2008.01.033" pmid="18395087" text="reg254-bib-0114"}}), biomineralization of the developing sea urchin skeleton (Schatzberg et al. {{cite key="reg254-bib-0231" doi="10.1016/j.ydbio.2015.08.014" pmid="26282894" text="reg254-bib-0231"}}), and left−right patterning in embryonic frog, sea urchin, and chick (Levin et al. {{cite key="reg254-bib-0134" doi="10.1016/s0092-8674(02)00939-x" pmid="12372302" text="reg254-bib-0134"}}; Duboc et al. {{cite key="reg254-bib-0066" doi="10.1016/j.devcel.2005.05.008" pmid="15992548" text="reg254-bib-0066"}}; Hibino et al. {{cite key="reg254-bib-0091" doi="10.1007/s00427-005-0051-6" pmid="16534626" text="reg254-bib-0091"}}; Aw et al. {{cite key="reg254-bib-0015" doi="10.1016/j.mod.2007.10.011" pmid="18160269" text="reg254-bib-0015"}}; Morokuma et al. {{cite key="reg254-bib-0170" doi="10.1159/000129628" pmid="18453744" text="reg254-bib-0170"}}).

Using the specific inhibitor of H,K‐ATPase, SCH28080 (SCH), a wide‐scale, relatively hyperpolarized bioelectric state across entire regenerating *Dugesia japonica* fragments was induced, eliminating the normal relative depolarization at the anterior blastema. When treated within the first 72 h of regeneration, this abolished formation of anterior structures and expression of anterior genes, and resulted in headless, one‐tailed phenotypes (Fig. 4A) (Beane et al. {{cite key="reg254-bib-0019" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" text="reg254-bib-0019"}}), which are similar but not identical to those produced via perturbation of the Wnt pathway which produced headless, two‐tailed worms (Gurley et al. {{cite key="reg254-bib-0089" doi="10.1126/science.1150029" pmid="18063757" text="reg254-bib-0089"}}; Iglesias et al. {{cite key="reg254-bib-0105" doi="10.1016/j.ydbio.2011.07.013" pmid="21806978" text="reg254-bib-0105"}}). Investigation of epistasis between bioelectric control of patterning and known genetic elements showed that H,K‐ATPase inhibition blocked ectopic heads (Beane et al. {{cite key="reg254-bib-0019" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" text="reg254-bib-0019"}}) normally formed by β‐catenin RNA interference (Gurley et al. {{cite key="reg254-bib-0089" doi="10.1126/science.1150029" pmid="18063757" text="reg254-bib-0089"}}; Petersen & Reddien {{cite key="reg254-bib-0201" doi="10.1126/science.1149943" pmid="18063755" text="reg254-bib-0201"}}). Thus, the details of the interactions between bioelectric gradients and canonical biochemical signaling pathways have begun to emerge. However, considering the bioelectric state as being entirely downstream of Wnt signaling is not the whole story. H,K‐ATPase function is also required to clear Wnt11 expression from anterior regions (Beane et al. {{cite key="reg254-bib-0020" doi="10.1242/dev.086900" pmid="23250205" text="reg254-bib-0020"}}), suggesting a feedback loop between *V*
mem and Wnt signaling. A similar bi‐directional loop has been described between Notch signaling and *V*
mem gradients in vertebrate brain development (Pai et al. {{cite key="reg254-bib-0193" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="reg254-bib-0193"}}). Importantly, the suppression of genetically induced malformations (β‐catenin two heads or Notch‐mutation‐induced brain defects in frog) (Pai et al. {{cite key="reg254-bib-0193" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="reg254-bib-0193"}}) by exposure to drugs already approved for human use is a proof‐of‐principle for the strategic use of ion channel drugs (so‐called electroceuticals) to address mispatterning during birth defects (Masotti et al. {{cite key="reg254-bib-0156" doi="10.1016/j.ajhg.2014.12.011" pmid="25620207" text="reg254-bib-0156"}}; Adams et al. {{cite key="reg254-bib-0008" doi="10.1113/JP271930" pmid="26864374" text="reg254-bib-0008"}}), regenerative repair (Tseng et al. {{cite key="reg254-bib-0261" doi="10.1523/JNEUROSCI.3315-10.2010" pmid="20881138" text="reg254-bib-0261"}}), and cancer (Arcangeli et al. {{cite key="reg254-bib-0013" doi="10.2174/092986709787002835" pmid="19149563" text="reg254-bib-0013"}}; Gupta et al. {{cite key="reg254-bib-0088" doi="10.1016/j.cell.2009.06.034" pmid="19682730" text="reg254-bib-0088"}}; House et al. {{cite key="reg254-bib-0096" doi="10.1158/0008-5472.CAN-10-1169" pmid="20651255" text="reg254-bib-0096"}}; Lobikin et al. {{cite key="reg254-bib-0139" doi="10.1088/1478-3975/9/6/065002" pmid="23196890" text="reg254-bib-0139"}}; Chernet & Levin {{cite key="reg254-bib-0050" doi="10.1242/dmm.010835" pmid="23471912" text="reg254-bib-0050"}}; Villanueva et al. {{cite key="reg254-bib-0267" doi="10.1371/journal.pone.0139284" pmid="26402555" text="reg254-bib-0267"}}).

*V*
mem patterns can be manipulated readily, using many pharmacological reagents under the guidance of the Goldman equation; this is particularly useful in planaria, where drug‐induced ion channel opening is a convenient method for gain‐of‐function perturbation. Ivermectin drives changes in *V*
mem by activating glutamate‐gated chloride (GluCl) channels (Shan et al. {{cite key="reg254-bib-0237" doi="10.1074/jbc.M011264200" pmid="11278873" text="reg254-bib-0237"}}) and can depolarize or hyperpolarize cells based on the concentration of extracellular chloride. Manipulating *V*
mem using ivermectin has been shown to induce regeneration in non‐regenerative (refractory age) tail stumps in *Xenopus* (Tseng & Levin {{cite key="reg254-bib-0259" doi="10.1002/ar.22495" pmid="22933452" text="reg254-bib-0259"}}), and to promote head regeneration in non‐regenerative fragments of *Macrostomum lignano* (Simanov et al. {{cite key="reg254-bib-0241" doi="10.1155/2012/167265" pmid="23024658" text="reg254-bib-0241"}}). In *Dugesia japonica* flatworms, ivermectin exposure created a wide‐scale depolarization across regenerating fragments with two regions of high relative depolarization at both anterior and posterior blastemas. Upon regeneration, posterior blastemas were anteriorized, resulting in mature worms with a double‐headed phenotype (Fig. 4A). Raising external chloride to hyperpolarize the worms blocked ectopic anteriorization, suggesting that *V*
mem changes, rather than some other function of GluCl or an off‐target effect of ivermectin, are the key early step in determining AP polarity in regenerating planaria (Beane et al. {{cite key="reg254-bib-0019" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" text="reg254-bib-0019"}}).

## Head shape and scaling

Advancements in regenerative medicine will require induction of not only correct anatomical identity of new structures, but also their correct size and proportion. Planaria have the striking ability to allometrically scale their organs and tissues in order to maintain their proper proportions after regeneration (Oviedo et al. {{cite key="reg254-bib-0187" doi="10.1002/dvdy.10228" pmid="12557210" text="reg254-bib-0187"}}). Although many aspects of morphallaxis (Morgan {{cite key="reg254-bib-0169" text="reg254-bib-0169"}}) remain mysterious, recent findings in planaria suggest that *V*
mem plays a role in these processes, as it does in size control in vertebrates (Perathoner et al. {{cite key="reg254-bib-0198" doi="10.1371/journal.pgen.1004080" pmid="24453984" text="reg254-bib-0198"}}). Upon *H,K‐ATPase* knockdown, worms lost their relative depolarization at the anterior blastema and became relatively hyperpolarized across the entire fragment, causing the regeneration of small shrunken heads (Fig. 4B) with incomplete neural tissue and reduced expression of anterior genes (Beane et al. {{cite key="reg254-bib-0020" doi="10.1242/dev.086900" pmid="23250205" text="reg254-bib-0020"}}). Correspondingly, expression of posterior genes extended ectopically toward the anterior region of the worm; moreover, the size and location of the pharynx was unable to scale according to the new size of the worm, and any anterior tissues were made using new tissue rather than remodeling the old, suggesting a failure to execute proper morphallaxis. Regeneration in a variety of systems requires some level of remodeling or dedifferentiation to successfully promote the regenerative process (Jopling et al. {{cite key="reg254-bib-0111" doi="10.1038/nrm3043" pmid="21252997" text="reg254-bib-0111"}}). If the process of remodeling old tissue to make way for new tissue can be induced by simple manipulation of ion transporters, regeneration in currently non‐regenerative tissues may be more accessible in the future. What cell‐level behaviors mediate the ability of bioelectric gradients in coordinating cell growth across three dimensions?

Regeneration in many species involves an apoptotic response (Ryoo & Bergmann {{cite key="reg254-bib-0226" doi="10.1101/cshperspect.a008797" pmid="22855725" text="reg254-bib-0226"}}), including in planaria (Hwang et al. {{cite key="reg254-bib-0101" doi="10.1016/j.gene.2004.02.034" pmid="15177676" text="reg254-bib-0101"}}; Almuedo‐Castillo et al. {{cite key="reg254-bib-0011" doi="10.1371/journal.pgen.1004400" pmid="24922054" text="reg254-bib-0011"}}), allowing for proper size and scaling to maintain proportion. Indeed, regeneration requires a correct amount of apoptosis (Tseng et al. {{cite key="reg254-bib-0260" doi="10.1016/j.ydbio.2006.10.048" pmid="17150209" text="reg254-bib-0260"}}; Chera et al. {{cite key="reg254-bib-0048" doi="10.1016/j.devcel.2009.07.014" pmid="19686688" text="reg254-bib-0048"}}). Planarians experience two waves of apoptosis during regeneration, the first being specifically at the wound site 1−4 days post‐amputation (dpa) and the second being at 3 dpa which occurs throughout the animal (Pellettieri et al. {{cite key="reg254-bib-0197" doi="10.1016/j.ydbio.2009.09.015" pmid="19766622" text="reg254-bib-0197"}}). Inhibiting apoptosis in planaria with M50054 (Tsuda et al. {{cite key="reg254-bib-0262" doi="10.1016/s0014-2999(01)01489-3" pmid="11755132" text="reg254-bib-0262"}}) resulted in regenerates with relatively small heads and large pharynxes, a phenotype very similar to that seen with H,K‐ATPase inhibition (Beane et al. {{cite key="reg254-bib-0020" doi="10.1242/dev.086900" pmid="23250205" text="reg254-bib-0020"}}). Consistently, after *Smed‐H,K‐ATPase* RNA interference, the second wave of apoptosis at 3 dpa to drive remodeling essential for proper regeneration was inhibited. This implies that the role of bioelectric signaling in planarian remodeling is specifically involved in the apoptotic response that is necessary for proper size, shape, and proportion of tissues after regeneration.

## Species‐specific head morphology

Alongside organ identity and scaling, correct shape is also crucial for successful regeneration. Since bioelectric distributions guide and pre‐pattern the morphology of complex structures such as the face and brain (Vandenberg et al. {{cite key="reg254-bib-0266" doi="10.1002/dvdy.22685" pmid="21761475" text="reg254-bib-0266"}}; Pai et al. {{cite key="reg254-bib-0192" doi="10.1242/dev.073759" pmid="22159581" text="reg254-bib-0192"}}), it has been shown that direct modulation of voltage states in vivo can alter morphogenesis via the control of numerous downstream patterning genes (Pai & Martyniuk 2015). However, bioelectric circuits operate within cells connected by electrical synapses, also known as GJs (Cooper {{cite key="reg254-bib-0055" doi="10.1016/s0022-5193(84)80200-3" pmid="6151021" text="reg254-bib-0055"}}; Palacios‐Prado & Bukauskas {{cite key="reg254-bib-0196" doi="10.1016/j.bbamem.2011.09.001" pmid="21930112" text="reg254-bib-0196"}}). Recently, we asked two questions: (1) could modification of overall bioelectric network connectivity give rise to coherent patterning changes during regeneration, and (2) is it possible to obtain evolutionarily relevant patterns. The results suggested that shifting among different regions of planarian morphospace (Stone {{cite key="reg254-bib-0248" doi="10.1016/s0025-5564(96)00186-1" pmid="9125858" text="reg254-bib-0248"}}) is possible by physiological perturbation alone (Emmons‐Bell et al. {{cite key="reg254-bib-0067" doi="10.3390/ijms161126065" pmid="26610482" text="reg254-bib-0067"}}).

When GJC was disrupted in *Girardia dorotocephala* (GD), it induced a finer‐grain *V*
mem regionalization among the endogenous bioelectric network and worms regenerated heads with an altered shape morphology that quantitatively resembles that of multiple other flatworm species (Fig. 4C) (Emmons‐Bell et al. {{cite key="reg254-bib-0067" doi="10.3390/ijms161126065" pmid="26610482" text="reg254-bib-0067"}}). This resemblance is more than skin deep: the external shape of the head not only was converted to the shapes of distant planarian relatives, but also was extended to changes to other species‐specific brain morphologies and neoblast distributions. The exact same treatment of a cohort of GD worms produced four types of worm heads in characteristic frequencies (proportional to their evolutionary distance from GD). It is not yet known whether this stochastic property is a consequence of the still relatively crude method of network topology perturbation, or whether it is an intrinsic aspect of the dynamics of this system. The ability to induce a different species’ head shape in a genetically wild‐type worm is fascinating, and suggests that the bioelectric network is a profound regulator of species‐specific morphology. It remains to be seen whether changes in the dynamics of bioelectrical circuits have been widely exploited by evolution to explore variations of anatomical structure.

How to infer the large‐scale outcomes (which kind of head, how many heads, etc.) from cell‐level properties and signals? This question has been addressed for gene regulatory networks (Fig. 5A), using dynamical state spaces built to describe transcriptional circuits that have been used to map complex system behavior (Huang et al. {{cite key="reg254-bib-0099" doi="10.1016/j.semcdb.2009.07.003" pmid="19595782" text="reg254-bib-0099"}}; Huang {{cite key="reg254-bib-0097" doi="10.1016/j.semcancer.2011.05.003" pmid="21640825" text="reg254-bib-0097"}}; Halley et al. {{cite key="reg254-bib-0090" doi="10.1016/j.scr.2011.11.001" pmid="22169460" text="reg254-bib-0090"}}). More directly relevant to physiological networks, similar approaches (Fig. 5B) have been used to understand global behaviors of electrical activity in neural networks during decision‐making (Wong & Wang {{cite key="reg254-bib-0288" doi="10.1523/JNEUROSCI.3733-05.2006" pmid="16436619" text="reg254-bib-0288"}}). Importantly, in planarian regeneration, as in the brain, circuit dynamics are not directly revealed from ion channel expression data but are complex and nonlinear. Such dynamics must be modeled quantitatively to understand their emergent properties (Cervera et al. {{cite key="reg254-bib-0043" doi="10.1021/jp512900x" pmid="25622192" text="reg254-bib-0043"}}; Law & Levin {{cite key="reg254-bib-0121" doi="10.1186/s12976-015-0019-9" pmid="26472354" text="reg254-bib-0121"}}). One possibility is that different anatomical outcomes correspond to specific attractors in the dynamical state space of the bioelectric network formed by the planarian body; in this paradigm, bioelectric perturbations can shift the system from a default (genome‐specified) attractor to another nearby one (Fig. 6). We are currently working to computationally model this process, to quantitatively map stable attractors to underlying physiological details, and thus to gain more control over the resulting shapes.

## Transduction mechanisms: a focus on calcium signaling

How do bioelectrical events become transduced into transcriptional readouts and chromatin modification? In the brain, this job is performed by calcium signaling: calcium channels and a set of calcium‐sensitive receptor pathways convert electrical activity into biochemical and genetic responses. Not surprisingly, voltage‐gated calcium channels (CaV) have been shown to transduce *V*
mem signals into growth cone attraction in *Xenopus* (Nishiyama et al. {{cite key="reg254-bib-0176" doi="10.1038/nn.2130" pmid="18536712" text="reg254-bib-0176"}}), transcriptional patterning in *Xenopus* by instructing the development of the eye (Pai et al. {{cite key="reg254-bib-0192" doi="10.1242/dev.073759" pmid="22159581" text="reg254-bib-0192"}}), and the development and maturation of mammalian neurons (Nakanishi & Okazawa {{cite key="reg254-bib-0173" doi="10.1113/jphysiol.2006.113340" pmid="16793900" text="reg254-bib-0173"}}). In planaria, similar to the phenotype observed by treatment with ivermectin, treatment with praziquantel, a CaV activator, resulted in a double‐headed phenotype upon regeneration (Nogi et al. {{cite key="reg254-bib-0180" doi="10.1371/journal.pntd.0000464" pmid="19554083" text="reg254-bib-0180"}}; Chan et al. {{cite key="reg254-bib-0045" doi="10.1016/j.parint.2012.12.001" pmid="23246536" text="reg254-bib-0045"}}). Analogously, the CaV inhibitor nicardipine induced a headless phenotype. Normally, calcium is upregulated in anterior blastemas; this became disrupted upon hyperpolarization of regenerating fragments with H,K‐ATPase inhibitors. These data suggest that calcium signaling could be involved in translating *V*
mem signals into anterior gene expression in planaria (Beane et al. {{cite key="reg254-bib-0019" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" text="reg254-bib-0019"}}) probably involving Hedgehog signaling for proper cell differentiation (Zhang et al. {{cite key="reg254-bib-0285" doi="10.1523/JNEUROSCI.3029-11.2011" pmid="22049441" text="reg254-bib-0285"}}). Ever‐finer dissection of the mechanistic details of voltage transduction on a single cell level complements efforts to synthesize signaling into large‐scale patterning behavior.

## Prediction 3: Electrical synapses underlie morphological plasticity and pattern memory

The information required to determine anatomical identity is not local: upon bisection, the two pieces' blastemas must make a head or a tail respectively, despite the fact that the wound cells were adjacent neighbors before the cut and thus at the same location in the worm. The same positional information gives rise to two distinct anatomical outcomes, based on the cells’ context (the rest of the fragment). Thus, knowing local (positional) information is not sufficient―a blastema needs cues from the rest of the body (Where am I located? Which way am I facing? What else already exists in the fragment and does not need to be re‐created?). Targeting mechanisms that can underlie such long‐range tissue coordination, our laboratory examined the role of GJs (Levin {{cite key="reg254-bib-0124" doi="10.1016/j.pbiomolbio.2007.03.005" pmid="17481700" text="reg254-bib-0124"}}; Yamashita {{cite key="reg254-bib-0279" doi="10.1111/j.1742-4658.2009.07439.x" pmid="19895580" text="reg254-bib-0279"}}) in planarian regeneration (Nogi & Levin {{cite key="reg254-bib-0178" doi="10.1016/j.ydbio.2005.09.002" pmid="16243308" text="reg254-bib-0178"}}).

GJ proteins are conductive channels within the cell membrane that allow for intercellular communication and signaling via ions and very small molecules (Phelan {{cite key="reg254-bib-0205" doi="10.1016/j.bbamem.2004.10.004" pmid="15921654" text="reg254-bib-0205"}}; Scemes et al. {{cite key="reg254-bib-0230" doi="10.1017/S1740925X08000069" pmid="18634611" text="reg254-bib-0230"}}). Signaling mediated by GJs has been shown to support the proliferative abilities of both embryonic and somatic stem cells (Wong et al. {{cite key="reg254-bib-0278" doi="10.1007/s12015-008-9038-9" pmid="18704771" text="reg254-bib-0278"}}), including planaria (Oviedo & Levin {{cite key="reg254-bib-0186" doi="10.1242/dev.006635" pmid="17670787" text="reg254-bib-0186"}}). GJ genes (innexins and connexins) are widely expressed during development, establishing electrically‐isopotential cell compartments (Lo & Gilula {{cite key="reg254-bib-0138" doi="10.1016/0092-8674(79)90060-6" pmid="498275" text="reg254-bib-0138"}}; Pitts et al. {{cite key="reg254-bib-0208" pmid="3076065" text="reg254-bib-0208"}}). GJs are required for the physiological maintenance of many mammalian tissues (Maeda & Tsukihara {{cite key="reg254-bib-0150" doi="10.1007/s00018-010-0551-z" pmid="20960023" text="reg254-bib-0150"}}), regeneration of retina (Umino & Saito {{cite key="reg254-bib-0265" doi="10.1002/cne.10429" pmid="12442316" text="reg254-bib-0265"}}) and zebrafish fins (Hoptak‐Solga et al. {{cite key="reg254-bib-0095" doi="10.1016/j.ydbio.2008.02.051" pmid="18406403" text="reg254-bib-0095"}}), and patterning of the left−right axis (Levin & Mercola {{cite key="reg254-bib-0131" doi="10.1006/dbio.1998.9024" pmid="9806775" text="reg254-bib-0131"}}, {{cite key="reg254-bib-0132" doi="10.1242/dev.126.21.4703" pmid="10518488" text="reg254-bib-0132"}}; Chuang et al. {{cite key="reg254-bib-0053" doi="10.1016/j.cell.2007.02.052" pmid="17512411" text="reg254-bib-0053"}}).

Invertebrates form functional GJ channels using innexins (Phelan et al. {{cite key="reg254-bib-0206" doi="10.1016/s0168-9525(98)01547-9" pmid="9769729" text="reg254-bib-0206"}}). Innexins are expressed throughout the planarian and are classified into three functional groups as determined by their expression pattern: the first in the gut, the second in the nervous system or blastema, and the third in the parenchyma or protonephridia (Nogi & Levin {{cite key="reg254-bib-0178" doi="10.1016/j.ydbio.2005.09.002" pmid="16243308" text="reg254-bib-0178"}}). When GJC was inhibited pharmacologically (Nogi & Levin {{cite key="reg254-bib-0178" doi="10.1016/j.ydbio.2005.09.002" pmid="16243308" text="reg254-bib-0178"}}) or via RNAi (Oviedo et al. {{cite key="reg254-bib-0189" doi="10.1016/j.ydbio.2009.12.012" pmid="20026026" text="reg254-bib-0189"}}) in *D. japonica*, a re‐specification of AP polarity occurred and viable two‐headed planaria resulted (Fig. 4A). Interesting differences reveal themselves when this outcome is compared to the above‐described alteration of head shape in GD worms.

In GDs, the regeneration of other species’ heads is a two‐phase process: the heads regenerate with new shapes in the normal timeframe (<10 days), but within the next 30 days they remodel back to a GD‐specific shape (Fig. 4C). This is strikingly similar to what happens in salamanders when a tail blastema is grafted to the flank: initially, a tail grows, but some months later it remodels into a limb―a structure more appropriate to its new global position (Farinella‐Ferruzza {{cite key="reg254-bib-0070" pmid="13156363" text="reg254-bib-0070"}}, {{cite key="reg254-bib-0071" text="reg254-bib-0071"}}). This temporary shift into a different stable attractor by GJ (electrical synapse) somatic networks has a clear parallel in neural networks: attractors in state space of neural networks represent individual memories (Fuster {{cite key="reg254-bib-0079" doi="10.1515/znc-1998-7-819" pmid="9755518" text="reg254-bib-0079"}}; Wills et al. {{cite key="reg254-bib-0274" doi="10.1126/science.1108905" pmid="15879220" text="reg254-bib-0274"}}). Depending on the strength of the attractor state, memories can have different degrees of permanence.

The middle third fragments from two‐head animals, derived from GJC inhibition, continue to regenerate as two‐headed in subsequent amputations without any further GJ blockade (Fig. 6B). Likewise, two‐head animals result when just one of the heads is removed in plain water from a two‐head worm. This is permanent, months after the initial GJ blocker exposure (which was shown to leave tissues within 24–48 h) (Oviedo et al. {{cite key="reg254-bib-0189" doi="10.1016/j.ydbio.2009.12.012" pmid="20026026" text="reg254-bib-0189"}}). On the one hand, this is quite reasonable given that GJs are one of the ways plasticity (memory) is implemented in the CNS: GJs serve as versatile transistors, able to “freeze” transient physiological stimuli into stable, permanent changes of network topology (Palacios‐Prado & Bukauskas {{cite key="reg254-bib-0195" doi="10.1073/pnas.0901923106" pmid="19706392" text="reg254-bib-0195"}}; Pereda et al. {{cite key="reg254-bib-0199" doi="10.1016/j.bbamem.2012.05.026" pmid="22659675" text="reg254-bib-0199"}}). On the other hand, it is remarkable that a brief, transient, physiological perturbation can permanently alter a complex metazoan's target morphology (the shape to which an animal regenerates, and the morphology that, once reached, signals an end to massive remodeling).

This two‐head permanence has many potential implications, not the least of which arises from the fact that it is stable across the animal's most common reproductive mode (fission) (unpublished observations). First, it impacts the relationship between genomic sequence and bodyplan structure. This would become sharply apparent if the two‐head worms were allowed to reproduce in the wild (assuming they could compete with wild‐type animals and survive). One can imagine wanting to sequence the genomes of one‐head and two‐head worms, looking for the mutations that drove this speciation event resulting in significant morphological diversity. The key difference here is not provided by the genomic sequence, and reminds us that real‐time physiomic profiling must be added to proteomics and genomics if we are to understand and predict large‐scale shape.

The second important aspect is the relationship to “epigenetics.” Bioelectric properties, and their permanence, are certainly a kind of epigenetics in the original full sense of the concept (Jablonka {{cite key="reg254-bib-0107" doi="10.1038/clpt.2012.158" pmid="23073209" text="reg254-bib-0107"}}). While it is possible that some aspect of chromatin modification (today's main focus of epigenetics) is involved, and indeed has been shown to be involved in neoblast regulation (Hubert et al. {{cite key="reg254-bib-0100" doi="10.4161/epi.23211" pmid="23235145" text="reg254-bib-0100"}}; Robb & Sanchez Alvarado {{cite key="reg254-bib-0221" doi="10.1016/B978-0-12-391498-9.00004-8" pmid="24512706" text="reg254-bib-0221"}}), it must be kept in mind that the “reprogrammed” abnormal head blastema is discarded at each round of cutting (Oviedo et al. {{cite key="reg254-bib-0189" doi="10.1016/j.ydbio.2009.12.012" pmid="20026026" text="reg254-bib-0189"}}). Only trunk fragments are taken, showing the holographic (distributed) nature of this pattern change: headless fragments from two‐head worms have been reprogrammed to work towards a two‐headed outcome upon regeneration (Fig. 4A, 6C). Thus, a truly explanatory model of this phenomenon will need not only to identify molecular targets *required* for two‐head persistence memory, but to explain how the proposed signaling is *sufficient* to specify the right number of heads for each fragment in each case. We are currently analyzing models of realistic bioelectric circuits that exhibit the necessary patterning and memory behavior. While editing of target morphology has been seen before in crabs and deer antlers (reviewed in Lobo et al. {{cite key="reg254-bib-0148" doi="10.1098/rsif.2013.0918" pmid="24402915" text="reg254-bib-0148"}}), it is clear that the planarian model system is by far the most molecularly tractable example and will greatly facilitate the study of pattern memory.

## Putting it all together: computational approaches

Ultimately, the building blocks of regeneration are sure to include biochemical, bioelectrical, and physical forces. Each will require an appropriate paradigm (gene regulatory networks, mechanical models of stresses and tensions, bioelectrical circuit dynamics and neural‐like networks). However, the final product must be not only a list of components required for regeneration to occur, nor even a highly detailed interactome or regulatory diagram. The ultimate end‐game for this field is the development of constructivist, algorithmic models that specify exactly what is going on at each step, and explain why these steps are sufficient to give rise to the correct shape from different starting conditions (the robust shape regulation that is observed in planaria). Such models can then be used to infer external modulations that can alter shape to desired outcomes or induce regenerative repair in biomedical settings. Modeling is also necessary because the stable and stochastic behaviors of chemical and physical pathways are often highly nonlinear and emergent. Here, we discuss recent efforts to glean insight into patterning homeostasis in planaria.

## Human scientists’ work on planarian patterning

In order to understand the mechanisms of planarian regeneration, mathematical and computational models have been proposed that allow us to mechanistically explain and predict the regenerative dynamics of the worm (Fig. 7). The first models proposed to explain planarian regeneration were descriptive. Morgan, inspired by the correlation between the regenerative capacity of flatworms and the AP location level of the amputation (Sivickis {{cite key="reg254-bib-0243" text="reg254-bib-0243"}}; Brøndsted {{cite key="reg254-bib-0035" text="reg254-bib-0035"}}), suggested the existence of a substance concentration gradient signaling the regeneration of a head versus a tail (Adell et al. {{cite key="reg254-bib-0009" doi="10.1101/cshperspect.a000505" pmid="20182600" text="reg254-bib-0009"}}). This idea was further developed in a series of historical models, including Child's gradient model (Child {{cite key="reg254-bib-0052" text="reg254-bib-0052"}}), Spemann's organizer concept (Spemann & Mangold {{cite key="reg254-bib-0246" pmid="11291841" text="reg254-bib-0246"}}), and Wolpert's positional information theory (Wolpert {{cite key="reg254-bib-0275" doi="10.1016/s0022-5193(69)80016-0" pmid="4390734" text="reg254-bib-0275"}}). Similar gradient models have been suggested for explaining planarian regeneration, including morphogen concentration gradients (Adell et al. {{cite key="reg254-bib-0009" doi="10.1101/cshperspect.a000505" pmid="20182600" text="reg254-bib-0009"}}; Schiffmann {{cite key="reg254-bib-0232" doi="10.1016/j.pbiomolbio.2010.12.007" pmid="21187110" text="reg254-bib-0232"}}) and mitotic activity gradients (Oviedo & Levin {{cite key="reg254-bib-0186" doi="10.1242/dev.006635" pmid="17670787" text="reg254-bib-0186"}}). However, these descriptive models based on gradients do not represent a mechanism for which a given tissue can decide to regenerate either a head or a tail: the cells on either side of a transversal cut through the middle of the worm will essentially have the same gradient or positional information, yet one side will regenerate a head while the other will regenerate a tail.

The first mechanistic model proposed for planaria was Slack's serial threshold theory of regeneration (Slack {{cite key="reg254-bib-0244" doi="10.1016/0022-5193(80)90092-2" pmid="7401653" text="reg254-bib-0244"}}). This algorithmic explanation proposed the existence of a discrete set of territories dividing the worm along the AP axis, each of them containing an ordered coded sequence. After an amputation, neoblasts from the remaining territories migrate towards the wound site and then compare their original territory code with the territory code at the wound site. If the wound site has a higher code than the neoblasts, then the blastema adopts the maximum possible code; otherwise it adopts the minimum possible code. Regeneration proceeds by restoring the tissues corresponding to those codes that should be located between the wound and this new code in the blastema. In this way, this model specifies step by step the mechanisms that are sufficient to restore the morphological patterning of the worm. In a similar fashion, the intercalary regeneration model (Agata et al. {{cite key="reg254-bib-0010" doi="10.1002/dvdy.10249" pmid="12557208" text="reg254-bib-0010"}}) hypothesizes that each region of the worm has a positional value, which is then used in an injury site to establish which regions are missing. This model can explain the regeneration of all the intermediate structures between two joined worm pieces, even if one of them is inverted, which produces the duplication of existent structures (Santos {{cite key="reg254-bib-0228" text="reg254-bib-0228"}}; Slack {{cite key="reg254-bib-0244" doi="10.1016/0022-5193(80)90092-2" pmid="7401653" text="reg254-bib-0244"}}). However, certain predictions of these models based on positional information do not agree with specific experiments, such as the classic observation of the regeneration of a new pharynx and other structures from the old tissue, instead of from the blastema (Morgan {{cite key="reg254-bib-0168" text="reg254-bib-0168"}}).

Inspired by Turing's reaction−diffusion mechanisms of biological pattern formation (Turing {{cite key="reg254-bib-0263" doi="10.1098/rstb.2014.0218" pmid="25750229" text="reg254-bib-0263"}}), Meinhardt and Gierer proposed dynamical chemical systems based on properties of local self‐activation and long‐range lateral inhibition that control the generation (and regeneration) of specific patterns from near‐homogeneous states or perturbations (Gierer & Meinhardt {{cite key="reg254-bib-0084" doi="10.1007/BF00289234" pmid="4663624" text="reg254-bib-0084"}}; Meinhardt {{cite key="reg254-bib-0160" text="reg254-bib-0160"}}; Meinhardt & Gierer {{cite key="reg254-bib-0162" doi="10.1002/1521-1878(200008)22:8<753::AID-BIES9>3.0.CO;2-Z" pmid="10918306" text="reg254-bib-0162"}}). These dynamic models based on the self‐ and cross‐regulation of diffusible chemical species can explain the maintenance of polarity, the correct re‐patterning, and the scaling ability of planarian worms after surgical manipulations (Meinhardt {{cite key="reg254-bib-0161" doi="10.1101/cshperspect.a001362" pmid="20066097" text="reg254-bib-0161"}}). Interestingly, a classic local activation and lateral inhibition model extended with an extra third diffusible molecule can account for the scaling of the self‐organized head−tail pattern to precisely match the variable worm length (Werner et al. {{cite key="reg254-bib-0273" doi="10.1103/PhysRevLett.114.138101" pmid="25884138" text="reg254-bib-0273"}}). Specific molecular components have been proposed for these dynamic mechanisms, such as cAMP and ATP, which can diffuse through GJs (Schiffmann {{cite key="reg254-bib-0232" doi="10.1016/j.pbiomolbio.2010.12.007" pmid="21187110" text="reg254-bib-0232"}}). Reaction−diffusion models still lack specific details to account for many knockdown experiments resulting in abnormal morphologies, dorsal−ventral joining experiments, the regeneration of multiple AP axes, or the mechanisms of neoblast migration and differentiation.

In addition to diffusion due to differences in concentration, models based on bioelectricity have been proposed to explain the transmission of long‐range signals during planarian regeneration (Lange & Steele {{cite key="reg254-bib-0119" doi="10.1111/j.1432-0436.1978.tb00965.x" pmid="680426" text="reg254-bib-0119"}}). Inspired by the effect of external electrical fields to reverse the polarity of the worm (Dimmitt & Marsh {{cite key="reg254-bib-0061" doi="10.1002/jcp.1030400103" pmid="12981131" text="reg254-bib-0061"}}; Marsh & Beams {{cite key="reg254-bib-0154" doi="10.1002/jcp.1030390203" pmid="14946235" text="reg254-bib-0154"}}), a negatively charged substance inhibiting the regeneration of brain tissue has been suggested to be produced by the brain itself, which then will electrically diffuse due to the global planarian bioelectrical field: negatively charged in the anterior region and positively charged in the posterior region. In this way, an amputation removing the brain will result in the charged molecule disappearing, which will trigger the formation of new brain tissue specifically at the most anterior side due to its lower concentration caused by the remaining global bioelectric field. This bioelectric model can account for the regeneration of double heads, or complete change of polarity after the application of external electric fields, which at different intensities can cause the charged molecule to stop electro‐diffusing or reverse its direction, respectively (Marsh & Beams {{cite key="reg254-bib-0153" pmid="20342775" text="reg254-bib-0153"}}). A diffusion model has also been proposed for the control of serotonergic signals by bioelectric gradients during left−right patterning (Esser et al. {{cite key="reg254-bib-0069" doi="10.1002/dvdy.20870" pmid="16786594" text="reg254-bib-0069"}}; Levin et al. {{cite key="reg254-bib-0135" doi="10.1159/000091915" pmid="16679764" text="reg254-bib-0135"}}; Zhang & Levin {{cite key="reg254-bib-0284" doi="10.1002/dvdy.22016" pmid="19618466" text="reg254-bib-0284"}}).

## Reverse engineering planarian regeneration: an assist from artificial intelligence

Models based on the theory of dynamical systems and differential equations represent one of the most useful approaches for mechanistically describing biological regulation of shape and form (Jaeger & Sharpe {{cite key="reg254-bib-0108" text="reg254-bib-0108"}}). However, formulating the precise differential equations that can recapitulate the dynamics and behaviors of a given biological phenomenon is a very difficult task (Lobo et al. {{cite key="reg254-bib-0144" doi="10.1371/journal.pcbi.1002481" pmid="22570595" text="reg254-bib-0144"}}), and indeed represents an inverse problem with no analytical solutions (Lobo et al. {{cite key="reg254-bib-0148" doi="10.1098/rsif.2013.0918" pmid="24402915" text="reg254-bib-0148"}}). Instead, heuristic computational methods have been proposed for the automatic construction of dynamic models directly from experimental data (Yeung et al. {{cite key="reg254-bib-0282" doi="10.1073/pnas.092576199" pmid="11983907" text="reg254-bib-0282"}}; Bonneau et al. {{cite key="reg254-bib-0030" doi="10.1186/gb-2006-7-5-r36" pmid="16686963" text="reg254-bib-0030"}}; Schmidt & Lipson {{cite key="reg254-bib-0233" doi="10.1126/science.1165893" pmid="19342586" text="reg254-bib-0233"}}; Sirbu et al. {{cite key="reg254-bib-0242" doi="10.1186/1471-2105-11-59" pmid="20105328" text="reg254-bib-0242"}}). The reverse engineering of the regulatory network controlling the early patterning of the *Drosophila* embryo from one‐dimensional gene expression data represents one of the most successful applications of these heuristic methods (Reinitz et al. {{cite key="reg254-bib-0216" doi="10.1002/jez.1402710106" pmid="7852948" text="reg254-bib-0216"}}, {{cite key="reg254-bib-0217" doi="10.1002/(SICI)1520-6408(1998)23:1<11::AID-DVG2>3.0.CO;2-9" pmid="9706690" text="reg254-bib-0217"}}; Jaeger et al. {{cite key="reg254-bib-0109" doi="10.1038/nature02678" pmid="15254541" text="reg254-bib-0109"}}; Perkins et al. {{cite key="reg254-bib-0200" doi="10.1371/journal.pcbi.0020051" pmid="16710449" text="reg254-bib-0200"}}; Manu et al. {{cite key="reg254-bib-0152" doi="10.1371/journal.pcbi.1000303" pmid="19282965" text="reg254-bib-0152"}}; Crombach et al. {{cite key="reg254-bib-0058" doi="10.1371/journal.pcbi.1002589" pmid="22807664" text="reg254-bib-0058"}}; Becker et al. {{cite key="reg254-bib-0021" doi="10.1371/journal.pcbi.1003281" pmid="24204230" text="reg254-bib-0021"}}).

Recently, a novel heuristic computational method (Fig. 8) has been demonstrated for the reverse engineering of dynamic models of planarian regeneration patterning directly from resultant morphological perturbation experiments (Lobo & Levin {{cite key="reg254-bib-0142" doi="10.1371/journal.pcbi.1004295" pmid="26042810" text="reg254-bib-0142"}}). The method takes as input a dataset of planarian experiments formalized with a specifically designed mathematical ontology (Lobo et al. {{cite key="reg254-bib-0145" doi="10.1093/bioinformatics/btt088" pmid="23426257" text="reg254-bib-0145"}}, {{cite key="reg254-bib-0146" doi="10.1242/bio.20123400" pmid="23429669" text="reg254-bib-0146"}}). Crucially, this formalization permits the unambiguous specification of precise surgical manipulations, genetic and pharmacological treatments and, using a mathematical graph representation (Lobo et al. {{cite key="reg254-bib-0143" text="reg254-bib-0143"}}), the resultant planarian morphologies. The method then uses a whole‐organism simulator for testing the error of a given dynamic model with respect to the set of experiments formalized in the input dataset, scoring the models according to the level of similarity between the in vivo and in silico resultant morphologies. Based on the algorithmic techniques of evolutionary computation (Holland {{cite key="reg254-bib-0094" text="reg254-bib-0094"}}), the method maintains a population of evolving models, iteratively crossing, mutating, and selecting the best ones for the next generation. When a model is found that can perfectly recapitulate all the experiments in the input dataset, the algorithm stops and the found model is returned.

This method was successfully validated by reverse engineering the most comprehensive dynamic model of planarian regeneration found to date (Lobo & Levin {{cite key="reg254-bib-0142" doi="10.1371/journal.pcbi.1004295" pmid="26042810" text="reg254-bib-0142"}}). The input experimental dataset included the formalization of the most important head‐versus‐tail planarian experiments in the literature, including surgical, genetic, and pharmacological perturbations (Gurley et al. {{cite key="reg254-bib-0089" doi="10.1126/science.1150029" pmid="18063757" text="reg254-bib-0089"}}; Iglesias et al. {{cite key="reg254-bib-0104" doi="10.1242/dev.020289" pmid="18287199" text="reg254-bib-0104"}}; Petersen & Reddien {{cite key="reg254-bib-0201" doi="10.1126/science.1149943" pmid="18063755" text="reg254-bib-0201"}}, {{cite key="reg254-bib-0202" doi="10.1073/pnas.0906823106" pmid="19805089" text="reg254-bib-0202"}}, {{cite key="reg254-bib-0203" doi="10.1126/science.1202143" pmid="21566195" text="reg254-bib-0203"}}; Rink et al. {{cite key="reg254-bib-0220" doi="10.1126/science.1178712" pmid="19933103" text="reg254-bib-0220"}}; Oviedo et al. {{cite key="reg254-bib-0189" doi="10.1016/j.ydbio.2009.12.012" pmid="20026026" text="reg254-bib-0189"}}). After 42 h (using 256 cores in a computer cluster), the algorithm found a dynamic model (a set of differential equations) that, when simulated, could recapitulate all the experiments included in the input dataset. Importantly, the model predicted new regulatory interactions (such as the unexpected inhibition of *wnt* by *notum* recently validated in vivo) (Kakugawa et al. {{cite key="reg254-bib-0112" doi="10.1038/nature14259" pmid="25731175" text="reg254-bib-0112"}}), the existence of novel regulatory genes (unknown genes labeled *a* and *b* in the model and characterized as the Frizzled family of receptors [pending validation] and *hnf4* [manuscript in preparation], respectively), and the specific phenotypes produced after novel perturbations (such as the ability of *hnf4* to rescue abnormal phenotypes [manuscript in preparation]). Indeed, this methodology can readily assist in the definition of comprehensive models directly from the ever‐growing experimental datasets obtained at the bench, and hence accelerate our complete understanding of planarian regeneration. While the specific details of the model will continue to be tested and refined in planaria, this general scheme can be applied to many other models in regenerative biology (e.g., limb regeneration [Lobo et al. {{cite key="reg254-bib-0147" doi="10.1093/bioinformatics/btu582" pmid="25170026" text="reg254-bib-0147"}}] and bioelectric induction of metastasis [Lobikin et al. {{cite key="reg254-bib-0140" doi="10.1126/scisignal.aac6609" pmid="26443706" text="reg254-bib-0140"}}]).

## Conclusions

The planarian regeneration field is at an extremely exciting place, poised to contribute to our understanding of physiological networks in pattern formation and evolution, as well as drive regenerative medicine advances. A few specific areas for future focus include (1) the continued development of comprehensive databases of planarian results, encompassing functional and physiological data, going beyond protein/gene datasets toward a bioinformatics of shape, and a standardization that will facilitate new machine learning approaches (Lobo et al. {{cite key="reg254-bib-0145" doi="10.1093/bioinformatics/btt088" pmid="23426257" text="reg254-bib-0145"}}; Brandl et al. {{cite key="reg254-bib-0033" doi="10.1093/nar/gkv1148" pmid="26578570" text="reg254-bib-0033"}}); (2) novel monitoring and functional modification techniques, especially for physiological pathways. The extension of optogenetics, a powerful tool for probing neural and bioelectric controls of regeneration (Bernstein et al. {{cite key="reg254-bib-0022" doi="10.1016/j.conb.2011.10.023" pmid="22119320" text="reg254-bib-0022"}}; Adams et al. {{cite key="reg254-bib-0006" doi="10.1242/bio.20133665" pmid="23519324" text="reg254-bib-0006"}}, {{cite key="reg254-bib-0007" doi="10.1387/ijdb.140207ml" pmid="25896279" text="reg254-bib-0007"}}), may need to wait until misexpression technology becomes available in planaria. However, recent drug‐only approaches to light control of ion channel activity (Chambers et al. {{cite key="reg254-bib-0044" doi="10.1152/jn.00318.2006" pmid="16870840" text="reg254-bib-0044"}}; Tochitsky et al. {{cite key="reg254-bib-0257" doi="10.1016/j.neuron.2014.01.003" pmid="24559673" text="reg254-bib-0257"}}) and immobilization techniques (Dexter et al. {{cite key="reg254-bib-0060" doi="10.1038/srep06388" pmid="25227263" text="reg254-bib-0060"}}) may offer a way around the current impasse. (3) Much more work is needed to unify bioelectric and biochemical signaling. In particular, bi‐directional regulatory loops between specific chemical pathways, chromatin state, and spatial voltage distributions need to be characterized. Physiological networks also need to start being incorporated into the advanced modeling platforms, which heretofore largely focus on gene regulatory networks and biochemical gradients (Lobo & Levin {{cite key="reg254-bib-0142" doi="10.1371/journal.pcbi.1004295" pmid="26042810" text="reg254-bib-0142"}}; Werner et al. {{cite key="reg254-bib-0273" doi="10.1103/PhysRevLett.114.138101" pmid="25884138" text="reg254-bib-0273"}}). (4) The molecular investigation of additional species of planaria (Sheiman et al. {{cite key="reg254-bib-0238" pmid="20429372" text="reg254-bib-0238"}}) will facilitate studies of the evolutionary implications of bioelectric signaling. (5) Work on transplantation (Nodono & Matsumoto {{cite key="reg254-bib-0177" doi="10.1002/mrd.22049" pmid="22565827" text="reg254-bib-0177"}}), currently a technique only mastered in very few laboratories, will be essential to test questions of target morphology (Fig. 1), as well as to understand the relative contributions of neoblasts versus surrounding soma for specification of pattern. (6) A major question concerns the persistence of morphologies (such as two‐head forms). Aberrant forms are rarely re‐cut in studies, and it is unclear currently which of the many phenotypes exhibited in the literature are in fact permanent, or what mechanisms mediate the permanence. (7) The role of the CNS in regeneration is well known (Kumar & Brockes {{cite key="reg254-bib-0118" doi="10.1016/j.tins.2012.08.003" pmid="22989534" text="reg254-bib-0118"}}), although the fact that it can be instructive for shape and not merely permissive (Mondia et al. {{cite key="reg254-bib-0165" doi="10.1371/journal.pone.0024953" pmid="21949803" text="reg254-bib-0165"}}) is less often mentioned. In planaria, ventral nerve cord integrity synergizes with GJC to determine whether a head forms at a wound (Oviedo et al. {{cite key="reg254-bib-0189" doi="10.1016/j.ydbio.2009.12.012" pmid="20026026" text="reg254-bib-0189"}}); this interaction is currently not understood but is probably a gateway to understanding the relationship between neural and non‐neural bioelectric signaling in pattern control. (8) Planaria are an emerging model for cancer (Oviedo & Beane {{cite key="reg254-bib-0185" doi="10.1016/j.semcdb.2009.04.005" pmid="19427247" text="reg254-bib-0185"}}); interestingly, anterior regeneration has the ability to cure posterior tumors (Seilern‐Aspang & Kratochwil {{cite key="reg254-bib-0236" text="reg254-bib-0236"}}), exhibiting another example of long‐range patterning influence. Given the recent advances in bioelectrics as a functional regulator of cancer (Lobikin et al. {{cite key="reg254-bib-0139" doi="10.1088/1478-3975/9/6/065002" pmid="23196890" text="reg254-bib-0139"}}; Chernet & Levin {{cite key="reg254-bib-0049" doi="10.4172/2324-9110.S1-002" pmid="25525610" text="reg254-bib-0049"}}; Yang & Brackenbury {{cite key="reg254-bib-0281" doi="10.3389/fphys.2013.00185" pmid="23882223" text="reg254-bib-0281"}}; Huang & Jan {{cite key="reg254-bib-0098" doi="10.1083/jcb.201404136" pmid="25049269" text="reg254-bib-0098"}}), planaria may well be a very fruitful context in which to understand the physiological inputs into the tension between robust patterning morphostasis and the patterning disorganization of tumorigenesis. (9) Planarian behavioral capabilities extend far past sensory systems and even extend into learning and memory (McConnell {{cite key="reg254-bib-0158" text="reg254-bib-0158"}}; Nicolas et al. {{cite key="reg254-bib-0175" text="reg254-bib-0175"}}). Planaria demonstrate classical conditioning, instrumental learning, and can be preference trained (Thompson & McConnell {{cite key="reg254-bib-0256" doi="10.1037/h0041147" pmid="14354075" text="reg254-bib-0256"}}; Best & Rubenstein {{cite key="reg254-bib-0024" doi="10.1037/h0044394" pmid="13868584" text="reg254-bib-0024"}}; Wells {{cite key="reg254-bib-0270" text="reg254-bib-0270"}}; Abbott & Wong {{cite key="reg254-bib-0001" text="reg254-bib-0001"}}). Indeed, planaria are a unique model species in which memory and brain regeneration can be done in the same animal. This gives unprecedented opportunity to study the dynamics of memories during brain regeneration (McConnell et al. {{cite key="reg254-bib-0159" doi="10.1037/h0048028" pmid="13641455" text="reg254-bib-0159"}}; Shomrat & Levin {{cite key="reg254-bib-0240" doi="10.1242/jeb.087809" pmid="23821717" text="reg254-bib-0240"}}; Blackiston et al. {{cite key="reg254-bib-0027" doi="10.1080/19420889.2015.1073424" pmid="27066165" text="reg254-bib-0027"}}).

One of the major areas for future development, in addition to specific techniques and datasets, is advances in conceptual integration of molecular data and algorithmic understanding of the regenerating body as a computational distributed system (Couzin {{cite key="reg254-bib-0057" doi="10.1038/445715a" pmid="17301775" text="reg254-bib-0057"}}). Having seen the molecular conservation of information processing machinery (ion channels, GJs, and neurotransmitters) between brain function and planarian regeneration, it may be conjectured that some of the algorithms by which cell networks make decisions could also be conserved (Pezzulo & Levin {{cite key="reg254-bib-0204" doi="10.1039/c5ib00221d" pmid="26571046" text="reg254-bib-0204"}}). We are currently testing this hypothesis by attempting to link realistic cell‐level electrophysiological simulation (Law & Levin {{cite key="reg254-bib-0121" doi="10.1186/s12976-015-0019-9" pmid="26472354" text="reg254-bib-0121"}}) to models of emergent patterning (Bessonov et al. {{cite key="reg254-bib-0023" doi="10.1371/journal.pone.0118091" pmid="25695252" text="reg254-bib-0023"}}; Tosenberger et al. {{cite key="reg254-bib-0258" doi="10.1007/s10441-015-9249-9" pmid="25822060" text="reg254-bib-0258"}}) and dynamic systems descriptions of anatomical attractors (Friston et al. {{cite key="reg254-bib-0075" doi="10.1098/rsif.2014.1383" pmid="25788538" text="reg254-bib-0075"}}), attempting a multi‐scale understanding of the planarian's remarkable shape homeostasis.

The planarian system is teaching us crucial lessons about how self‐repairing structures can be implemented via crosstalk between the genome and physical forces. Much of what we have seen in this model is highly conserved to bioelectric controls in vertebrate (Levin {{cite key="reg254-bib-0129" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="reg254-bib-0129"}}, {{cite key="reg254-bib-0130" doi="10.1091/mbc.E13-12-0708" pmid="25425556" text="reg254-bib-0130"}}) and even mammalian (Zhao et al. {{cite key="reg254-bib-0286" doi="10.1038/nature04925" pmid="16871217" text="reg254-bib-0286"}}; Lange et al. {{cite key="reg254-bib-0120" doi="10.1089/scd.2010.0484" pmid="21126173" text="reg254-bib-0120"}}) systems; these advances will suggest transformative roadmaps for biomedicine. Moreover, this invertebrate will teach us not only about this specific example of cell biology but more broadly about how communication among networks of agents implements adaptive pattern control (Levin {{cite key="reg254-bib-0127" doi="10.1016/j.biosystems.2012.04.005" pmid="22542702" text="reg254-bib-0127"}}). The impact of physiological studies in planaria, by revealing new ways to achieve guided self‐assembly of complex self‐repairing shapes, will probably impact artificial life, robotics, unconventional computation platforms, and the design of hybrid artificial agents (Doursat {{cite key="reg254-bib-0063" text="reg254-bib-0063"}}; Doursat et al. {{cite key="reg254-bib-0065" text="reg254-bib-0065"}}; Doursat & Sanchez {{cite key="reg254-bib-0064" text="reg254-bib-0064"}}).

## Acknowledgments

We thank the members of the Levin laboratory and many researchers in the planarian regeneration community for useful discussions. We also gratefully acknowledge support from the Paul G. Allen Family Foundation, National Institutes of Health (1R01HD081326, AR055993), the G. Harold and Leila Y. Mathers Charitable Foundation, the NSF (IGERT DGE‐1144591, CDI EF‐1124651 and EBICS CBET‐0939511), and the Templeton World Charity Foundation (TWCF0089/AB55).

No conflict of interest to declare

## References

Dugesia tigrinaAdams, D.S.
 (2008). A new tool for tissue engineers: ions as regulators of morphogenesis during development and regeneration. Tissue Eng, 14, 1461–1468.Adams, D.S.
 & 
Levin, M.
 (2013). Endogenous voltage gradients as mediators of cell−cell communication: strategies for investigating bioelectrical signals during pattern formation. Cell Tissue Res, 352, 95–122.Adams, D.S.
, 
Robinson, K.R.
, 
Fukumoto, T.
, 
Yuan, S.
, 
Albertson, R.C.
 & 
Yelick, P.
 et al. (2006). Early, H+‐V‐ATPase‐dependent proton flux is necessary for consistent left−right patterning of non‐mammalian vertebrates. Development, 133, 1657–1671.Adams, D.S.
, 
Masi, A.
 & 
Levin, M.
 (2007). H+ pump‐dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration. Development, 134, 1323–1335.Adams, D.S.
, 
Tseng, A.S.
 & 
Levin, M.
 (2013). Light‐activation of the Archaerhodopsin H(+)‐pump reverses age‐dependent loss of vertebrate regeneration: sparking system‐level controls in vivo. Biol Open, 2, 306–313.Adams, D.S.
, 
Lemire, J.M.
, 
Kramer, R.H.
 & 
Levin, M.
 (2014). Optogenetics in Developmental Biology: using light to control ion flux‐dependent signals in Xenopus embryos. Int J Dev Bio, 58, 851–861.Adams, D.S.
, 
Uzel, S.G.
, 
Akagi, J.
, 
Wlodkowic, D.
, 
Andreeva, V.
 & 
Yelick, P.C.
 et al. (2016). Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2‐associated Andersen−Tawil syndrome. J Physiol, doi: 10.1113/JP271930. [Epub ahead of print].Adell, T.
, 
Cebrià, F.
 & 
Saló, E.
 (2010). Gradients in planarian regeneration and homeostasis. Cold Spring Harb Persp Bio, 2, a000505.Agata, K.
, 
Tanaka, T.
, 
Kobayashi, C.
, 
Kato, K.
 & 
Saitoh, Y.
 (2003). Intercalary regeneration in planarians. Dev Dyn, 226, 308–316.Almuedo‐Castillo, M.
, 
Crespo, X.
, 
Seebeck, F.
, 
Bartscherer, K.
, 
Salò, E.
 & 
Adell, T.
 (2014). JNK controls the onset of mitosis in planarian stem cells and triggers apoptotic cell death required for regeneration and remodeling. PLoS Genet, 10, e1004400.Aoki, R.
, 
Wake, H.
, 
Sasaki, H.
 & 
Agata, K.
 (2009). Recording and spectrum analysis of the planarian electroencephalogram. Neuroscience, 159, 908–914.Arcangeli, A.
, 
Crociani, O.
, 
Lastraioli, E.
, 
Masi, A.
, 
Pillozzi, S.
 & 
Becchetti, A.
 (2009). Targeting ion channels in cancer: a novel frontier in antineoplastic therapy. Cur Medicin Chem, 16, 66–93.Asano, Y.
, 
Nakamura, S.
, 
Ishida, S.
, 
Azuma, K.
 & 
Shinozawa, T.
 (1998). Rhodopsin‐like proteins in planarian eye and auricle: detection and functional analysis. J Exp Biol, 201, 1263–1271.Aw, S.
, 
Adams, D.S.
, 
Qiu, D.
 & 
Levin, M.
 (2008). H,K‐ATPase protein localization and Kir4.1 function reveal concordance of three axes during early determination of left−right asymmetry. Mech Dev, 125, 353–372.Balaconis, M.K.
 & 
Clark, H.A.
 (2012). Biodegradable optode‐based nanosensors for in vivo monitoring. Anal Chem, 84, 5787–5793.Barghouth, P.G.
, 
Thiruvalluvan, M.
 & 
Oviedo, N.J.
 (2015). Bioelectrical regulation of cell cycle and the planarian model system. Biochim Biophys Acta, 10, 2629–2637.Bates, E.
 (2015). Ion channels in development and cancer. Annu Rev Cell Dev Biol, 31, 231–247.Beane, W.S.
, 
Morokuma, J.
, 
Adams, D.S.
 & 
Levin, M.
 (2011). A chemical genetics approach reveals H,K‐ATPase‐mediated membrane voltage is required for planarian head regeneration. Chem Biol, 18, 77–89.Beane, W.S.
, 
Morokuma, J.
, 
Lemire, J.M.
 & 
Levin, M.
 (2013). Bioelectric signaling regulates head and organ size during planarian regeneration. Development, 140, 313–322.Drosophila melanogasterBernstein, J.G.
, 
Garrity, P.A.
 & 
Boyden, E.S.
 (2012). Optogenetics and thermogenetics: technologies for controlling the activity of targeted cells within intact neural circuits. Curr Opin Neurobiol, 22, 61–71.Bessonov, N.
, 
Levin, M.
, 
Morozova, N.
, 
Reinberg, N.
, 
Tosenberger, A.
 & 
Volpert, V.
 (2015). On a model of pattern regeneration based on cell memory. PloS One, 10, e0118091.Best, J.
 & 
Rubenstein, I.
 (1962). Maze leaning and associated behavior in Planaria. J Comp Phy Psy, 55, 560–566.Blackiston, D.
, 
Adams, D.S.
, 
Lemire, J.M.
, 
Lobikin, M.
 & 
Levin, M.
 (2011). Transmembrane potential of GlyCl‐expressing instructor cells induces a neoplastic‐like conversion of melanocytes via a serotonergic pathway. Dis Model Mech, 4, 67.Blackiston, D.
, 
Anderson, G.
, 
Rahman, N.
, 
Bieck, C.
 & 
Levin, M.
 (2015a). A novel method for inducing nerve growth via modulation of host resting potential: gap junction‐mediated and serotonergic signaling mechanisms. Neurotherapeutics, 12, 170–184.Blackiston, D.
, 
Shomrat, T.
 & 
Levin, M.
 (2015b). The stability of memories during brain remodeling: a perspective. Commun Int Biol, 8, e1073424.PBX/extradenticleBonaventure, N.
 (1957). Galvanotropisme De Regenerats Monstrueux De Planaires―Monstres Bifides Et Heteromorphoses. Comptes Rendus Des Seances De La Societe De Biologie Et De Ses Filiales, 151, 598–602.Bonneau, R.
, 
Reiss, D.J.
, 
Shannon, P.
, 
Facciotti, M.
, 
Hood, L.
, 
Baliga, N.S.
 & 
Thorsson, V.
 (2006). The Inferelator: an algorithm for learning parsimonious regulatory networks from systems‐biology data sets de novo. Genome Biol, 7, R36.Borgens, R.B.
 (1982). What is the role of naturally produced electric current in vertebrate regeneration and healing. Int Rev Cytol, 76, 245–298.Borgens, R.
, 
Robinson, K.
, 
Vanable, J.
 & 
McGinnis, M.
 (1989). Electric fields in vertebrate repair. Alan R. Liss, New York, USA.Brandl, H.
, 
Moon, H.
, 
Vila‐Farre, M.
, 
Liu, S.Y.
, 
Henry, I.
 & 
Rink, J.C.
 (2015). PlanMine―a mineable resource of planarian biology and biodiversity. Nucleic Acids Res, 44, 764–773.Brock, A.
, 
Chang, H.
 & 
Huang, S.
 (2009). Non‐genetic heterogeneity—a mutation‐independent driving force for the somatic evolution of tumours. Nat Rev Gen, 10, 336–342.Brøndsted, H.V.
 (1955). Planarian regeneration. Biol Rev, 30, 65–126.Brown, F.A.
 (1962). Response of the planarian, Dugesia, to very weak horizontal electrostatic fields. Biol Bullet, 123, 282–294.Brown, F.A.
 (1966). Effects and after‐effects on planarians of reversals of the horizontal magnetic vector. Nature, 209, 533–535.Brown, F.A.
 & 
Park, Y.H.
 (1964). Seasonal variations in sign and strength of gamma‐taxis in planarians. Nature, 202, 469–471.Carneiro, K.
, 
Donnet, C.
, 
Rejtar, T.
, 
Karger, B.L.
, 
Barisone, G.A.
, 
Diaz, E.
, 
Kortagere, S.
, 
Lemire, J.M.
 & 
Levin, M.
 (2011). Histone deacetylase activity is necessary for left−right patterning during vertebrate development. BMC Dev Biol, 11, 29.Dugesia dorotocephalaSchmidtea mediterraneaCervera, J.
, 
Alcaraz, A.
 & 
Mafe, S.
 (2014). Membrane potential bistability in nonexcitable cells as described by inward and outward voltage‐gated ion channels. J Phys Chem B, 118, 12444–12450.Cervera, J.
, 
Manzanares, J.A.
 & 
Mafe, S.
 (2015). Electrical coupling in ensembles of nonexcitable cells: modeling the spatial map of single cell potentials. J Phys Chem B, 119, 2968–2978.Chambers, J.J.
, 
Banghart, M.R.
, 
Trauner, D.
 & 
Kramer, R.H.
 (2006). Light‐induced depolarization of neurons using a modified Shaker K(+) channel and a molecular photoswitch. J Neurophysiol, 96, 2792–2796.2+Chan, J.D.
, 
Agbedanu, P.N.
, 
Zamanian, M.
, 
Gruba, S.M.
, 
Haynes, C.L.
 & 
Day, T.A.
 et al. (2014). “Death and axes”: unexpected Ca(2+) entry phenologs predict new anti‐schistosomal agents. PLoS Pathog, 10, e1003942.Chan, J.D.
, 
Agbedanu, P.N.
, 
Grab, T.
, 
Zamanian, M.
, 
Dosa, P.I.
 & 
Day, T.A.
 et al. (2015). Ergot alkaloids (Re) generate new leads as antiparasitics. PLoS Negl Trop Dis, 9, e0004063.Chera, S.
, 
Ghila, L.
, 
Dobretz, K.
, 
Wenger, Y.
, 
Bauer, C.
& 
Buzgariu, W.
 et al. (2009). Apoptotic cells provide an unexpected source of Wnt3 signaling to drive hydra head regeneration. Dev Cell, 17, 279–289.Chernet, B.
 & 
Levin, M.
 (2013a). Endogenous voltage potentials and the microenvironment: bioelectric signals that reveal, induce and normalize cancer. J Clin Exp Oncol, Suppl 1, S1–002.Chernet, B.T.
 & 
Levin, M.
 (2013b). Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model. Dis Model Mech, 6, 595–607.Chernet, B.T.
 & 
Levin, M.
 (2014). Transmembrane voltage potential of somatic cells controls oncogene‐mediated tumorigenesis at long‐range. Oncotarget, 5, 3287–3306.Child, C.M.
 (1941). Patterns and Problems of Development. The University of Chicago Press, Oxford, England.CCone, C.D.
 & 
Cone, C.M.
 (1976). Induction of mitosis in mature neurons in central nervous system by sustained depolarization. Science, 192, 155–158.Cooper, M.S.
 (1984). Gap junctions increase the sensitivity of tissue cells to exogenous electric fields. J Theor Biol, 111, 123.Corning, W.C.
 (1964). Evidence of right−left discrimination in planarians. J Psychol, 58, 131–139.Couzin, I.
 (2007). Collective minds. Nature, 445, 715.Crombach, A.
, 
Wotton, K.R.
, 
Cicin‐Sain, D.
, 
Ashyraliyev, M.
 & 
Jaeger, J.
 (2012). Efficient reverse‐engineering of a developmental gene regulatory network. PLoS Comput Biol, 8, e1002589.Dahal, G.R.
, 
Rawson, J.
, 
Gassaway, B.
, 
Kwok, B.
, 
Tong, Y.
 & 
Ptacek, L.J.
 et al. (2012). An inwardly rectifying K+ channel is required for patterning. Development, 139, 3653–3664.Dexter, J.P.
, 
Tamme, M.B.
, 
Lind, C.H.
 & 
Collins, E.‐M.S.
 (2014). On‐chip immobilization of planarians for in vivo imaging. Sci Rep, 4, 6388.Dugesia tigrinaDjamgoz, M.B.
, 
Coombes, R.C.
 & 
Schwab, A.
 (2014). Ion transport and cancer: from initiation to metastasis. philosophical transactions of the royal society of london. Series B, Biological Sci, 369, 20130092.Doursat, R.
 (2006). The growing canvas of biological development: multiscale pattern generation on an expanding lattice of gene regulatory networks. InterJournal: Complex Systems, 1809.Doursat, R.
 & 
Sanchez, C.
 (2014). Growing fine‐grained multicellular robots. Soft Robotics, 1, 110–121.Doursat, R.
, 
Sayama, H.
 & 
Michel, O.
 (2013). A review of morphogenetic engineering. Nat Comput, 12, 517–535.Duboc, V.
, 
Rottinger, E.
, 
Lapraz, F.
, 
Besnardeau, L.
& 
Lepage, T.
 (2005). Left−right asymmetry in the sea urchin embryo is regulated by nodal signaling on the right side. Dev Cell, 9, 147–158.Girardia dorotocephalaErler, P.
 & 
Monaghan, J.R.
 (2015). The link between injury‐induced stress and regenerative phenomena: a cellular and genetic synopsis. Biochimica et Biophysica Acta (BBA) ‐ Gene Regulatory Mech, 1849, 454–461.Esser, A.T.
, 
Smith, K.C.
, 
Weaver, J.C.
 & 
Levin, M.
 (2006). Mathematical model of morphogen electrophoresis through gap junctions. Dev Dyn, 235, 2144–2159.Farinella‐Ferruzza, N.
 (1953). Risultati di trapianti di bottone codale di urodeli su anuri e vice versa. Riv Biol, 45, 523–527.Farinella‐Ferruzza, N.
 (1956). The transformation of a tail into a limb after xenoplastic transformation. Experientia, 15, 304–305.Fernandez, N.
, 
Maldonado, C.
 & 
Gershenson, C.
 (2013). Information measures of complexity, emergence, self‐organization, homeostasis, and autopoiesis. arXiv:1304.1842v3.Forsthoefel, D.J.
, 
Park, A.E.
 & 
Newmark, P.A.
 (2011). Stem cell‐based growth, regeneration, and remodeling of the planarian intestine. Dev Biol, 356, 445–459.Fraguas, S.
, 
Barberán, S.
, 
Iglesias, M.
, 
Rodríguez‐Esteban, G.
 & 
Cebrià, F.
 (2014). egr‐4, a target of EGFR signaling, is required for the formation of the brain primordia and head regeneration in planarians. Development, 141, 1835–1847.Friston, K.
, 
Levin, M.
, 
Sengupta, B.
 & 
Pezzulo, G.
 (2015). Knowing one's place: a free‐energy approach to pattern regulation. J R Soc Interface, 12, 20141383.Fukumoto, T.
, 
Blakely, R.
 & 
Levin, M.
 (2005a). Serotonin transporter function is an early step in left−right patterning in chick and frog embryos. Dev Neurosc, 27, 349–363.Fukumoto, T.
, 
Kema, I.P.
 & 
Levin, M.
 (2005b). Serotonin signaling is a very early step in patterning of the left−right axis in chick and frog embryos. Curr Biol, 15, 794–803.Funk, R.
 (2013). Ion gradients in tissue and organ biology. Biological Syst, 2, 2.Fuster, J.M.
 (1998). Cellular dynamics of network memory. Z Naturforsch [C], 53, 670–676.Gairhe, S.
, 
Bauer, N.N.
, 
Gebb, S.A.
 & 
McMurtry, I.F.
 (2012). Serotonin passes through myoendothelial gap junctions to promote pulmonary arterial smooth muscle cell differentiation. American journal of physiology. Lung cellular and molecular physiology, 303, L767‐777.Dictyostelium discoideumGaviño, M.A.
, 
Wenemoser, D.
, 
Wang, I.E.
 & 
Reddien, P.W.
 (2013). Tissue absence initiates regeneration through Follistatin‐mediated inhibition of Activin signaling. Elife, 2, e00247.Gentile, L.
, 
Cebria, F.
 & 
Bartscherer, K.
 (2011). The planarian flatworm: an in vivo model for stem cell biology and nervous system regeneration. Dis Model Mech, 4, 12–19.Gierer, A.
& 
Meinhardt, H.
 (1972). A theory of biological pattern formation. Kybernetik, 12, 30–39.González‐Estévez, C.
 & 
Saló, E.
 (2010). Autophagy and apoptosis in planarians. Apoptosis, 15, 279–292.González‐Estévez, C.
, 
Felix, D.A.
, 
Aboobaker, A.A.
 & 
Saló, E.
 (2007). Gtdap‐1 promotes autophagy and is required for planarian remodeling during regeneration and starvation. Proc Nat Acad Sci, 104, 13373–13378.González‐Estévez, C.
, 
Felix, D.A.
, 
Smith, M.D.
, 
Paps, J.
, 
Morley, S.J.
 & 
James, V.
 et al. (2012). SMG‐1 and mTORC1 act antagonistically to regulate response to injury and growth in planarians. PLoS Genet, 8, e1002619.Gupta, P.B.
, 
Onder, T.T.
, 
Jiang, G.
, 
Tao, K.
, 
Kuperwasser, C.
 & 
Weinberg, R.A.
 et al. (2009). Identification of selective inhibitors of cancer stem cells by high‐throughput screening. Cell, 138, 645–659.Gurley, K.A.
, 
Rink, J.C.
 & 
Alvarado, A.S.
 (2008). β‐Catenin defines head versus tail identity during planarian regeneration and homeostasis. Science, 319, 323–327.Halley, J.D.
, 
Smith‐Miles, K.
, 
Winkler, D.A.
, 
Kalkan, T.
, 
Huang, S.
 & 
Smith, A.
 (2012). Self‐organizing circuitry and emergent computation in mouse embryonic stem cells. Stem Cell Res, 8, 324–333.Hibino, T.
, 
Ishii, Y.
, 
Levin, M.
 & 
Nishino, A.
 (2006). Ion flow regulates left−right asymmetry in sea urchin development. Dev Genes Evol, 216, 265–276.Hill, E.M.
 & 
Petersen, C.P.
 (2015). Wnt/Notum spatial feedback inhibition controls neoblast differentiation to regulate reversible growth of the planarian brain. Development, 142, 4217–4229.Hoel, E.P.
, 
Albantakis, L.
 & 
Tononi, G.
 (2013). Quantifying causal emergence shows that macro can beat micro. Proc Natl Acad Sci UA, 110, 19790–19795.Holland, J.H.
 (1975). Adaptation in natural and artificial systems: an introductory analysis with applications to biology, control, and artificial intelligence. Michigan University Press, Ann Arbor, MI, USA.Hoptak‐Solga, A.D.
, 
Nielsen, S.
, 
Jain, I.
, 
Thummel, R.
, 
Hyde, D.R.
 & 
Iovine, M.K.
 (2008). Connexin43 (GJA1) is required in the population of dividing cells during fin regeneration. Dev Biol, 317, 541.House, C.D.
, 
Vaske, C.J.
, 
Schwartz, A.M.
, 
Obias, V.
, 
Frank, B.
 & 
Luu, T.
 et al. (2010). Voltage‐gated Na+ channel SCN5A is a key regulator of a gene transcriptional network that controls colon cancer invasion. Cancer Res, 70, 6957–6967.Huang, S.
 (2011). On the intrinsic inevitability of cancer: from foetal to fatal attraction. Semin Cancer Biol, 21, 183–199.Huang, X.
 & 
Jan, L.Y.
 (2014). Targeting potassium channels in cancer. Cell Biol, 206, 151–162.Huang, S.
, 
Ernberg, I.
 & 
Kauffman, S.
, (2009). Cancer attractors: a systems view of tumors from a gene network dynamics and developmental perspective. Semin Cell Dev Biol, 20, 869–876.Hubert, A.
, 
Henderson, J.M.
, 
Ross, K.G.
, 
Cowles, M.W.
, 
Torres, J.
 & 
Zayas, R.M.
 (2013). Epigenetic regulation of planarian stem cells by the SET1/MLL family of histone methyltransferases. Epigenetics, 8, 79–91.Hwang, J.S.
, 
Kobayashi, C.
, 
Agata, K.
, 
Ikeo, K.
 & 
Gojobori, T.
 (2004). Detection of apoptosis during planarian regeneration by the expression of apoptosis‐related genes and TUNEL assay. Gene, 333, 15–25.Hyman, L.
 (1932). Studies on the correlation between metabolic gradients, electrical gradients, and galvanotaxis II: galvanotaxis of the brown hydra and some non‐fissioning planarians. Physiol Zool, 5, 185–190.The Invertebrates: Platyhelminthes and Rhynchocoela: The Acoelomate BilateriaIglesias, M.
, 
Gomez‐Skarmeta, J.L.
, 
Saló, E.
 & 
Adell, T.
 (2008). Silencing of Smed‐βcatenin1 generates radial‐like hypercephalized planarians. Development, 135, 1215–1221.Iglesias, M.
, 
Almuedo‐Castillo, M.
, 
Aboobaker, A.A.
 & 
Saló, E.
 (2011). Early planarian brain regeneration is independent of blastema polarity mediated by the Wnt/β‐catenin pathway. Dev Biol, 358, 68–78.Inoue, T.
, 
Hoshino, H.
, 
Yamashita, T.
, 
Shimoyama, S.
 & 
Agata, K.
 (2015). Planarian shows decision‐making behavior in response to multiple stimuli by integrative brain function. Zoological Lett, 1, 1–15.Jablonka, E.
 (2012). Epigenetic variations in heredity and evolution. Clin Pharmacol Ther, 92, 683–688.Jaeger, J.
 & 
Sharpe, J.
 (2014). On the concept of mechanism in development In: Towards a Theory of Development (eds Minelli A. & Pradeu T.). Oxford University Press, Oxford, UK.Jaeger, J.
, 
Surkova, S.
, 
Blagov, M.
, 
Janssens, H.
, 
Kosman, D.
 & 
Kozlov, K.N.
 et al. (2004). Dynamic control of positional information in the early Drosophila embryo. Nature, 430, 368–371.Jaffe, L.F.
 (1981). The role of ionic currents in establishing developmental pattern. Philosophical transactions of the Royal Society of London. Series B, Biological sciences, 295, 553–566.Jopling, C.
, 
Boue, S.
 & 
Belmonte, J.C.I.
 (2011). Dedifferentiation, transdifferentiation and reprogramming: three routes to regeneration. Nat Rev Mol Cell Biol, 12, 79–89.Kakugawa, S.
, 
Langton, P.F.
, 
Zebisch, M.
, 
Howell, S.A.
, 
Chang, T.‐H.
 & 
Liu, Y.
 et al. (2015). Notum deacylates Wnt proteins to suppress signalling activity. Nature, 519, 187–192.Kauffman, S.
 & 
Clayton, P.
 (2006). On emergence, agency, and organization. Biol Philos, 21, 501–521.Kaufhold, M.A.
, 
Krabbenhöft, A.
, 
Song, P.
, 
Engelhardt, R.
, 
Riederer, B.
 & 
Fährmann, M.
 et al. (2008). Localization, Trafficking, and Significance for Acid Secretion of Parietal Cell Kir4.1 and KCNQ1 K+ Channels. Gastroenterology, 134, 1058–1069.Keijzer, F.
, 
van Duijn, M.
 & 
Lyon, P.
 (2013). What nervous systems do: early evolution, input−output, and the skin brain thesis. Adapt Behav, 21, 67–85.Dugesia japonicaKucerova, R.
, 
Walczysko, P.
, 
Reid, B.
, 
Ou, J.
, 
Leiper, L.J.
 & 
Rajnicek, A.M.
 et al. (2011). The role of electrical signals in murine corneal wound re‐epithelialization. J Cell Physiol, 226, 1544–1553.Kumar, A.
 & 
Brockes, J.P.
 (2012). Nerve dependence in tissue, organ, and appendage regeneration. Trends Neurosci, 35, 691–699.Lange, C.
 & 
Steele, V.
 (1978). The mechanism of anterior−posterior polarity control in planarians. Differentiation, 11, 1–12.Lange, C.
, 
Prenninger, S.
, 
Knuckles, P.
, 
Taylor, V.
, 
Levin, M.
 & 
Calegari, F.
 (2011). The H(+) vacuolar ATPase maintains neural stem Cells Dev mouse cortex. Stem Cells Dev, 20, 843–850.Law, R.
 & 
Levin, M.
 (2015). Bioelectric memory: modeling resting potential bistability in amphibian embryos and mammalian cells. Theor Biol Med Model, 12, 22.Leppik, L.P.
, 
Froemel, D.
, 
Slavici, A.
, 
Ovadia, Z.N.
, 
Hudak, L.
 & 
Henrich, D.
 et al. (2015). Effects of electrical stimulation on rat limb regeneration, a new look at an old model. Sci Rep, 5, 18353.Levin, M.
 (2006). Is the early left−right axis like a plant, a kidney, or a neuron? The integration of physiological signals in embryonic asymmetry. Birth Defects Research Part C: Embryo Today: Reviews, 78, 191–223.Levin, M.
 (2007). Gap junctional communication in morphogenesis. Progress Biophys Mol Biol, 94, 186–206.Levin, M.
 (2009). Bioelectric mechanisms in regeneration: unique aspects and future perspectives. Semin Cell Dev Biol, 20, 543–556.Levin, M.
 (2012a). Molecular bioelectricity in developmental biology: new tools and recent discoveries: control of cell behavior and pattern formation by transmembrane potential gradients. BioEssays, 34, 205–217.Levin, M.
 (2012b). Morphogenetic fields in embryogenesis, regeneration, and cancer: non‐local control of complex patterning. Bio Syst, 109, 243–261.Levin, M.
 (2013). Reprogramming cells and tissue patterning via bioelectrical pathways: molecular mechanisms and biomedical opportunities. Wiley Interdisciplinary Reviews: Systems Biology and Medicine, 5, 657–676.Levin, M.
 (2014a). Endogenous bioelectrical networks store non‐genetic patterning information during development and regeneration. Phys, 592, 2295–2305.Levin, M.
 (2014b). Molecular bioelectricity: how endogenous voltage potentials control cell behavior and instruct pattern regulation in vivo. Mol Biol Cell, 25, 3835–3850.Levin, M.
 & 
Mercola, M.
 (1998). Gap junctions are involved in the early generation of left−right asymmetry. Dev Biol, 203, 90–105.Levin, M.
 & 
Mercola, M.
 (1999). Gap junction‐mediated transfer of left−right patterning signals in the early chick blastoderm is upstream of Shh asymmetry in the node. Development, 126, 4703–4714.Levin, M.
 & 
Stevenson, C.G.
 (2012). Regulation of cell behavior and tissue patterning by bioelectrical signals: challenges and opportunities for biomedical engineering. Annu Rev Biomed Eng, 14, 295–323.Levin, M.
, 
Thorlin, T.
, 
Robinson, K.R.
, 
Nogi, T.
 & 
Mercola, M.
 (2002). Asymmetries in H+/K+‐ATPase and cell membrane potentials comprise a very early step in left−right patterning. Cell, 111, 77–89.Levin, M.
, 
Buznikov, G.A.
 & 
Lauder, J.M.
 (2006). Of minds and embryos: left−right asymmetry and the serotonergic controls of pre‐neural morphogenesis. Dev Neurosci, 28, 171–185.Li, W.‐h.
 & 
Zheng, G.
 (2012). Photoactivatable fluorophores and techniques for biological imaging applications. Photochem Photobiological Sci, 11, 460–471.Lin, A.Y.T.
 & 
Pearson, B.J.
 (2014). Planarian yorkie/YAP functions to integrate adult stem cell proliferation, organ homeostasis and maintenance of axial patterning. Development, 141, 1197–1208.Lo, C.W.
 & 
Gilula, N.B.
 (1979). Gap junctional communication in the post‐implantation mouse embryo. Cell, 18, 411–422.Lobikin, M.
, 
Chernet, B.
, 
Lobo, D.
 & 
Levin, M.
 (2012). Resting potential, oncogene‐induced tumorigenesis, and metastasis: the bioelectric basis of cancer in vivo. Phys Biol, 9, 065002.Lobikin, M.
, 
Lobo, D.
, 
Blackiston, D.J.
, 
Martyniuk, C.J.
, 
Tkachenko, E.
 & 
Levin, M.
 (2015a). Serotonergic regulation of melanocyte conversion: a bioelectrically regulated network for stochastic all‐or‐none hyperpigmentation. Sci Signal, 8, p. ra99.Xenopus laevisLobo, D.
 & 
Levin, M.
 (2015). Inferring regulatory networks from experimental morphological phenotypes: a computational method reverse‐engineers planarian regeneration. PLoS Computational Biol, 11, e1004295.Lobo, D.
, 
Vico, F.J.
 & 
Dassow, J.
 (2011). Graph grammars with string‐regulated rewriting. Theoretical Computer Sci, 412, 6101–6111.Lobo, D.
, 
Beane, W.S.
, 
Levin, M.
 (2012). Modeling planarian regeneration: a primer for reverse‐engineering the worm. PLoS Computational Biol, 8:e1002481.Lobo, D.
, 
Malone, T.J.
 & 
Levin, M.
 (2013a). Planform: an application and database of graph‐encoded planarian regenerative experiments. Bioinformatics, 29, 1098–1100.Lobo, D.
, 
Malone, T.J.
 & 
Levin, M.
 (2013b). Towards a bioinformatics of patterning: a computational approach to understanding regulative morphogenesis. Biol Open, 2, 156–169.Lobo, D.
, 
Feldman, E.B.
, 
Shah, M.
, 
Malone, T.J.
 & 
Levin, M.
 (2014a). Limbform: a functional ontology‐based database of limb regeneration experiments. Bioinformatics, 30, 3598–3600.Lobo, D.
, 
Solano, M.
, 
Bubenik, G.A.
 & 
Levin, M.
 (2014b). A linear‐encoding model explains the variability of the target morphology in regeneration. J Soc Interface, 11, 20130918.Dugesia tigrinaMaeda, S.
 & 
Tsukihara, T.
 (2011). Structure of the gap junction channel and its implications for its biological functions. Cell Mol Life Sci, 68, 1115–1129.Maisto, D.
, 
Donnarumma, F.
 & 
Pezzulo, G.
 (2015). Divide et impera: subgoaling reduces the complexity of probabilistic inference and problem solving. Journal of the royal society, interface / the royal society, 12:20141335.Manu, 
Surkova, S.
, 
Spirov, A.V.
, 
Gursky, V.V.
, 
Janssens, H.
 & 
Kim, A.R.
 et al. (2009). Canalization of gene expression and domain shifts in the Drosophila blastoderm by dynamical attractors. PLoS Computational Biol, 5, e1000303.Dugesia tigrinaDugesia tigrinaSchmidtea polychroaMasotti, A.
, 
Uva, P.
, 
Davis‐Keppen, L.
, 
Basel‐Vanagaite, L.
, 
Cohen, L.
 & 
Pisaneschi, E.
 et al. (2015). Keppen−lubinsky syndrome is caused by mutations in the inwardly rectifying K(+) channel encoded by KCNJ6. Am J Hum Genet, 96, 295–300.McCaig, C.D.
, 
Rajnicek, A.M.
, 
Song, B.
 & 
Zhao, M.
 (2005). Controlling cell behavior electrically: current views and future potential. Physiol Rev, 85, 943–978.McConnell, J.V.
 (1965). A Manual of Psychological Experimentation on Planarians. The Worm Runner's Digest, Ann Arbor, MI, USA, p. 111.McConnell, J.V.
, 
Jacobson, A.L.
 & 
Kimble, D.P.
 (1959). The effects of regeneration upon retention of a conditioned response in the planarian. J Comp Physiol Psychol, 52, 1–5.Meinhardt, H.
 (1982). Models of Biological Pattern Formation. Academic Press, Cambridge, MA, USA.Meinhardt, H.
 (2009). Models for the generation and interpretation of gradients. Cold Spring Harbor Perspectives in Biology, 1 (4), a001362.Meinhardt, H.
 & 
Gierer, A.
 (2000). Pattern formation by local self‐activation and lateral inhibition. BioEssays, 22, 753–760.Meng, X.
, 
Arocena, M.
, 
Penninger, J.
, 
Gage, F.H.
, 
Zhao, M.
 & 
Song, B.
 (2011). PI3K mediated electrotaxis of embryonic and adult neural progenitor cells in the presence of growth factors. Exp Neurol, 227, 210–217.Molina, M.D.
, 
Saló, E.
 & 
Cebrià, F.
 (2007). The BMP pathway is essential for re‐specification and maintenance of the dorsoventral axis in regenerating and intact planarians. Dev Biol, 311, 79–94.Mondia, J.P.
, 
Levin, M.
, 
Omenetto, F.G.
, 
Orendorff, R.D.
, 
Branch, M.R.
 & 
Adams, D.S.
 (2011). Long‐distance signals are required for morphogenesis of the regenerating Xenopus tadpole tail, as shown by femtosecond‐laser ablation. PLoS One, 6, e24953.Monteiro, J.
, 
Aires, R.
, 
Becker, J.D.
, 
Jacinto, A.
, 
Certal, A.C.
 & 
Rodriguez‐Leon, J.
 (2014). V‐ATPase proton pumping activity is required for adult zebrafish appendage regeneration. PloS One, 9, e92594.Moraczewski, J.
, 
Archacka, K.
, 
Brzoska, E.
, 
Ciemerych, M.A.
, 
Grabowska, I.
 & 
Janczyk‐Ilach, K.
 et al. (2008). From planarians to mammals―the many faces of regeneration. Int J Dev Biol, 52, 219–227.Planaria maculataMorgan, T.H.
 (1901). Regeneration in the egg, embryo, and adult. Am Naturalist, 35, 949–973.Xenopus laevisMurata, Y.
, 
Iwasaki, H.
, 
Sasaki, M.
, 
Inaba, K.
 & 
Okamura, Y.
 (2005). Phosphoinositide phosphatase activity coupled to an intrinsic voltage sensor. Nature, 435, 1239–1243.Mustard, J.
 & 
Levin, M.
 (2014). Bioelectrical mechanisms for programming growth and form: taming physiological networks for soft body robotics. Soft Robotics, 1, 169–191.2+Newmark, P.A.
 & 
Alvarado, A.S.
 (2002). Not your father's planarian: a classic model enters the era of functional genomics. Nat Rev Genet, 3, 210–219.Nicolas, C.
, 
Abramson, C.
 & 
Levin, M.
 (2008). Analysis of behavior in the planarian model In: Planaria: A Model for Drug Action and Abuse (eds
Raffa R. & Rawls S.). RG Landes Co, Austin, TX, USA, pp. 83–94.Nishiyama, M.
, 
von Schimmelmann, M.J.
, 
Togashi, K.
, 
Findley, W.M.
 & 
Hong, K.
 (2008). Membrane potential shifts caused by diffusible guidance signals direct growth‐cone turning. Nat Neurosci, 11, 762–771.Nodono, H.
 & 
Matsumoto, M.
 (2012). Reproductive mode and ovarian morphology regulation in chimeric planarians composed of asexual and sexual neoblasts. Mol Reprod Dev, 79, 451–460.Nogi, T.
 & 
Levin, M.
 (2005). Characterization of innexin gene expression and functional roles of gap‐junctional communication in planarian regeneration. Dev Biol, 287, 314–335.Dugesia japonica2+Nuccitelli, R.
, 
Robinson, K.
 & 
Jaffe, L.
 (1986). On electrical currents in development. Bioessays, 5, 292–294.Okamura, Y.
 & 
Dixon, J.E.
 (2011). Voltage‐sensing phosphatase: its molecular relationship with PTEN. Physiology (Bethesda), 26, 6–13.Orellana, J.A.
, 
Martinez, A.D.
 & 
Retamal, M.A.
 (2013). Gap junction channels and hemichannels in the CNS: regulation by signaling molecules. Neuropharmacology, 75, 567–582.Dugesia japonicaOviedo, N.J.
 & 
Beane, W.S.
 (2009). Regeneration: the origin of cancer or a possible cure?
Semin Cell Dev Biol, 20, 557–564.Oviedo, N.
 & 
Levin, M.
 (2007). smedinx‐11 is a planarian stem cell gap junction gene required for regeneration and homeostasis. Development, 134, 3121–3131.Schmidtea mediterraneaOviedo, N.J.
, 
Pearson, B.J.
, 
Levin, M.
 & 
Alvarado, A.S.
 (2008). Planarian PTEN homologs regulate stem cells and regeneration through TOR signaling. Disease models & mechanisms, 1, 131–143.Oviedo, N.J.
, 
Morokuma, J.
, 
Walentek, P.
, 
Kema, I.P.
, 
Gu, M.B.
 & 
Ahn, J.M.
 et al. (2010). Long‐range neural and gap junction protein‐mediated cues control polarity during planarian regeneration. Dev Biol, 339, 188–199.Ozkucur, N.
, 
Song, B.
, 
Bola, S.
, 
Zhang, L.
, 
Reid, B.
 & 
Fu, G.
 et al. (2014). NHE3 phosphorylation via PKCeta marks the polarity and orientation of directionally migrating cells. Cellular and molecular life sciences : CMLS, 71, 4653–4663.Pagán, O.R.
 (2014). The First Brain: The Neuroscience of Planarians, Oxford University Press, New York, USA.Xenopus laevisPai, V.P.
, 
Lemire, J.M.
, 
Pare, J.F.
, 
Lin, G.
, 
Chen, Y.
 & 
Levin, M.
 (2015a). Endogenous gradients of resting potential instructively pattern embryonic neural tissue via notch signaling and regulation of proliferation. J Neurosci, 35, 4366–4385.XenopusPalacios‐Prado, N.
 & 
Bukauskas, F.F.
 (2009). Heterotypic gap junction channels as voltage‐sensitive valves for intercellular signaling. Proc Natl Acad Sci USA, 106, 14855–14860.Palacios‐Prado, N.
 & 
Bukauskas, F.F.
 (2012). Modulation of metabolic communication through gap junction channels by transjunctional voltage; synergistic and antagonistic effects of gating and ionophoresis. Biochimica et Biophysica Acta (BBA) ‐ Biomembranes, 1818, 1884–1894.Pellettieri, J.
, 
Fitzgerald, P.
, 
Watanabe, S.
, 
Mancuso, J.
, 
Green, D.R.
 & 
Sánchez Alvarado, A.
 (2010). Cell death and tissue remodeling in planarian regeneration. Dev Biol, 338, 76–85.Perathoner, S.
, 
Daane, J.M.
, 
Henrion, U.
, 
Seebohm, G.
, 
Higdon, C.W.
 & 
Johnson, S.L.
 et al. (2014). Bioelectric signaling regulates size in zebrafish fins. PLoS Genet, 10, e1004080.Pereda, A.E.
, 
Curti, S.
, 
Hoge, G.
, 
Cachope, R.
, 
Flores, C.E.
 & 
Rash, J.E.
 (2013). Gap junction‐mediated electrical transmission: regulatory mechanisms and plasticity. Biochim Biophys Acta, 1828, 134–146.Drosophila melanogasterPetersen, C.P.
 & 
Reddien, P.W.
 (2008). Smed‐βcatenin‐1 is required for anteroposterior blastema polarity in planarian regeneration. Science, 319, 327–330.Petersen, C.P.
 & 
Reddien, P.W.
 (2009). A wound‐induced Wnt expression program controls planarian regeneration polarity. Proc Natl Acad Sci USA, 106, 17061–17066.Petersen, C.P.
 & 
Reddien, P.W.
 (2011). Polarized notum activation at wounds inhibits Wnt function to promote planarian head regeneration. Science, 332, 852–855.Pezzulo, G.
 & 
Levin, M.
 (2015). Re‐membering the body: applications of computational neuroscience to the top‐down control of regeneration of limbs and other complex organs. Integr Biol, (Camb).Phelan, P.
 (2005). Innexins: members of an evolutionarily conserved family of gap‐junction proteins. Biochimica et Biophysica Acta (BBA) ‐ Biomembranes, 1711, 225–245.Phelan, P.
, 
Bacon, J.P.
, 
Davies, J.A.
, 
Stebbings, L.A.
, 
Todman, M.G.
 & 
Avery, L.
 et al. (1998). Innexins: a family of invertebrate gap‐junction proteins. Trends in genetics: TIG, 14, 348–349.Pirotte, N.
, 
Stevens, A.‐S.
, 
Fraguas, S.
, 
Plusquin, M.
, 
Van Roten, A.
 & 
Van Belleghem, F.
 et al. (2015). Reactive oxygen species in planarian regeneration: an upstream necessity for correct patterning and brain formation. Oxidative medicine and cellular longevity, 2015, doi: 10.1155/2015/392476.Pitts, J.D.
, 
Finbow, M.E.
 & 
Kam, E.
 (1988). Junctional communication and cellular differentiation. Br J Cancer Suppl, 9, 52–57.Prindle, A.
, 
Liu, J.
, 
Asally, M.
, 
Ly, S.
, 
Garcia‐Ojalvo, J.
 & 
Suel, G.M.
 (2015). Ion channels enable electrical communication in bacterial communities. Nature, 527, 59–63.Pullar, C.E.
 (2011). The Physiology of Bioelectricity in Development, Tissue Regeneration, and Cancer. CRC Press, Boca Raton, FL, USA.Rea, A.C.
, 
Vandenberg, L.N.
, 
Ball, R.E.
, 
Snouffer, A.A.
, 
Hudson, A.G.
 & 
Zhu, Y.
 et al. (2013). Light‐activated serotonin for exploring its action in biological systems. Chem Biol, 20, 1536–1546.Reddien, P.W.
 (2013). Specialized progenitors and regeneration. Development, 140, 951–957.Reddien, P.W.
, 
Bermange, A.L.
, 
Kicza, A.M.
 & 
Alvarado, A.S.
 (2007). BMP signaling regulates the dorsal planarian midline and is needed for asymmetric regeneration. Development, 134, 4043–4051.Reid, B.
 & 
Zhao, M.
 (2011). Ion‐selective self‐referencing probes for measuring specific ion flux. Communicative Integrative Biol, 4, 524–527.Reid, B.
, 
Vieira, A.C.
, 
Cao, L.
, 
Mannis, M.J.
, 
Schwab, I.R.
 & 
Zhao, M.
 (2011). Specific ion fluxes generate cornea wound electric currents. Communicative Integrative Biol, 4, 462–465.Reinitz, J.
, 
Mjolsness, E.
 & 
Sharp, D.H.
 (1995). Model for cooperative control of positional information in drosophila by bicoid and maternal hunchback. J Exp Zoo, 271, 47–56.Reinitz, J.
, 
Kosman, D.
, 
Vanario‐Alonso, C.E.
 & 
Sharp, D.H.
 (1998). Stripe forming architecture of the gap gene system. Dev Genet, 23, 11–27.Ribeiro, P.
, 
El‐Shehabi, F.
 & 
Patocka, N.
 (2005). Classical transmitters and their receptors in flatworms. Parasitology, 131, S19‐S40.Rink, J.
 (2013). Stem cell systems and regeneration in planaria. Dev Genes Evol, 223, 67–84.Rink, J.C.
, 
Gurley, K.A.
, 
Elliott, S.A.
 & 
Sánchez Alvarado, A.
 (2009). Planarian Hh signaling regulates regeneration polarity and links Hh pathway evolution to cilia. Science, 326, 1406–1410.Schmidtea mediterraneaRoberts‐Galbraith, R.H.
 & 
Newmark, P.A.
 (2015). On the organ trail: insights into organ regeneration in the planarian. Current Opinion in Genetics & Development, 32, 37–46.Robinson, K.R.
 & 
Messerli, M.A.
 (1996). Electric embryos: the embryonic epithelium as a generator of developmental information In: Nerve Growth and Guidance (ed. McCaig C.D.). Portland Press, London, UK, pp. 131–150.Rorig, B.
 & 
Sutor, B.
 (1996). Serotonin regulates gap junction coupling in the developing rat somatosensory cortex. Eur J Neurosci, 8, 1685–1695.Rossi, L.
, 
Salvetti, A.
, 
Batistoni, R.
, 
Deri, P.
 & 
Gremigni, V.
 (2008). Planarians, a tale of stem cells. Cell Mol Life Sci, 65, 16–23.Ryoo, H.D.
 & 
Bergmann, A.
 (2012). The role of apoptosis‐induced proliferation for regeneration and cancer. Cold Spring Harbor perspectives in biology, 4, a008797‐a008797.Schmidtea mediterraneaSantos, F.V.
 (1929). Studies on transplantation in Planaria. Biol Bull, 57, 188–197.Sarnat, H.B.
 & 
Netsky, M.G.
 (1985). The brain of the planarian as the ancestor of the human brain. Can J Neurol Sci, 12, 296–302.Scemes, E.
, 
Suadicani, S.O.
, 
Dahl, G.
 & 
Spray, D.C.
 (2007). Connexin and pannexin mediated cell−cell communication. Neuron Glia Biol, 3, 199–208.Schatzberg, D.
, 
Lawton, M.
, 
Hadyniak, S.E.
, 
Ross, E.J.
, 
Carney, T.
 & 
Beane, W.S.
 et al. (2015). H+/K+ ATPase activity is required for biomineralization in sea urchin embryos. Dev Biol, 406, 259–270.Schiffmann, Y.
 (2011). Turing−Child field underlies spatial periodicity in Drosophila and planarians. Progress in biophysics and molecular biology, 105, 258–269.Schmidt, M.
 & 
Lipson, H.
 (2009). Distilling free‐form natural laws from experimental data. Science, 324, 81–85.Schmidtea mediterraneaSebastian, A.
, 
Iqbal, S.A.
, 
Colthurst, J.
, 
Volk, S.W.
 & 
Bayat, A.
 (2015). Electrical stimulation enhances epidermal proliferation in human cutaneous wounds by modulating p53‐SIVA1 interaction. The Journal of investigative dermatology, 135, 1166–1174.Seilern‐Aspang, F.
 & 
Kratochwil, K.
 (1965). Relation between regeneration and tumor growth. In Proceedings of the Regeneration in Animals and Related Problems. (eds Kiortsis, V. & Trampusch, H.A.L.)
North‐Holland, Amsterdam, Holland, p. 452.Shan, Q.
, 
Haddrill, J.L.
 & 
Lynch, J.W.
 (2001). Ivermectin, an unconventional agonist of the glycine receptor chloride channel. J Biol Chemi, 276, 12556–12564.Sheiman, I.M.
, 
Kreshchenko, N.D.
 & 
Netreba, M.V.
 (2010). Regeneration processes in various species of planarians. Russ J Dev Biol, 41, 88–93.Shibata, T.
, 
Hibino, H.
, 
Doi, K.
, 
Suzuki, T.
, 
Hisa, Y.
 & 
Kurachi, Y.
 (2006). Gastric type H+,K+‐ATPase in the cochlear lateral wall is critically involved in formation of the endocochlear potential. American Journal of Physiology ‐ Cell Physiology, 291, C1038‐C1048.Shomrat, T.
 & 
Levin, M.
 (2013). An automated training paradigm reveals long‐term memory in planarians and its persistence through head regeneration. J Exp Biol, 216, 3799–3810.Macrostomum lignanoSirbu, A.
, 
Ruskin, H.
 & 
Crane, M.
 (2010). Comparison of evolutionary algorithms in gene regulatory network model inference. Bmc Bioinformatics, 11, 59.Sivickis, P.B.
 (1931). A quantitative study of regeneration along the main axis of the triclad body. Arch Zool Ital, 16, 430–449.Slack, J.M.W.
 (1980). A serial threshold theory of regeneration. J Theoretical Biol, 82, 105–140.Smith, P.J.
 & 
Trimarchi, J.
 (2001). Noninvasive measurement of hydrogen and potassium ion flux from single cells and epithelial structures. Am J Physiol Cell Physiol, 280, C1‐11.Archiv Mikroskopische Anatomie EntwicklungsmechanikStewart, S.
, 
Rojas‐Munoz, A.
 & 
Izpisua Belmonte, J.C.
 (2007). Bioelectricity and epimorphic regeneration. BioEssays, 29, 1133–1137.Stone, J.R.
 (1997). The spirit of D'Arcy Thompson dwells in empirical morphospace. Math Biosci, 142, 13–30.Sun, Y.
, 
Do, H.
, 
Gao, J.
, 
Zhao, R.
, 
Zhao, M.
 & 
Mogilner, A.
 (2013). Keratocyte fragments and cells utilize competing pathways to move in opposite directions in an electric field. Current biology : CB, 23, 569–574.Sundelacruz, S.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2008). Membrane potential controls adipogenic and osteogenic differentiation of mesenchymal stem cells. PLoS One, 3, e3737.Sundelacruz, S.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2009). Role of membrane potential in the regulation of cell proliferation and differentiation. Stem Cell Rev Rep, 5, 231–246.Sundelacruz, S.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2013a). Depolarization alters phenotype, maintains plasticity of predifferentiated mesenchymal stem cells. Tissue engineering. Part A, 19, 1889–1908.Sundelacruz, S.
, 
Li, C.
, 
Choi, Y.J.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2013b). Bioelectric modulation of wound healing in a 3D in vitro model of tissue‐engineered bone. Biomaterials, 34, 6695–6705.Tasaki, J.
, 
Shibata, N.
, 
Nishimura, O.
, 
Itomi, K.
, 
Tabata, Y.
 & 
Son, F.
 et al. (2011). ERK signaling controls blastema cell differentiation during planarian regeneration. Development, 138, 2417–2427.Tejada‐Romero, B.
, 
Carter, J.‐M.
, 
Mihaylova, Y.
, 
Neumann, B.
 & 
Aboobaker, A.A.
 (2015). JNK signalling is necessary for a Wnt‐ and stem cell‐dependent regeneration programme. Development, 142, 2413–2424.Dugesia dorotocephalaTochitsky, I.
, 
Polosukhina, A.
, 
Degtyar, V.E.
, 
Gallerani, N.
, 
Smith, C.M.
 & 
Friedman, A.
 et al. (2014). Restoring visual function to blind mice with a photoswitch that exploits electrophysiological remodeling of retinal ganglion cells. Neuron, 81, 800–813.Tosenberger, A.
, 
Bessonov, N.
, 
Levin, M.
, 
Reinberg, N.
, 
Volpert, V.
 & 
Morozova, N.
 (2015). A Conceptual Model of Morphogenesis and Regeneration. Acta Biotheoretica, 63, 283–294.Tseng, A.S.
 & 
Levin, M.
 (2012a). Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration. Anatomical Record, 295, 1541–1551.Xenopus laevisTseng, A.S.
, 
Beane, W.S.
, 
Lemire, J.M.
, 
Masi, A.
 & 
Levin, M.
 (2010). Induction of vertebrate regeneration by a transient sodium current. J Neurosci, 30, 13192–13200.Tsuda, T.
, 
Ohmori, Y.
, 
Muramatsu, H.
, 
Hosaka, Y.
, 
Takiguchi, K.
 & 
Saitoh, F.
 et al. (2001). Inhibitory effect of M50054, a novel inhibitor of apoptosis, on anti‐Fas‐antibody‐induced hepatitis and chemotherapy‐induced alopecia. Eur J Pharmacology, 433, 37–45.Turing, A.M.
 (1952). The chemical basis of morphogenesis. Philosophical Transactions of the Royal Society of London. Series B, Biological Sciences, 237, 37–72.Umesono, Y.
 (2014). Determination of stem cell fate in planarian regeneration. In New Principles in Developmental Processes (eds. Kondoh, H. & Kuroiwa, A.). Springer, Tokyo, Japan, pp. 71–83.Umino, Y.
 & 
Saito, T.
 (2002). Spatial and temporal patterns of distribution of the gap junctional protein connexin43 during retinal regeneration of adult newt. Journal of Comparative Neurology, 454, 255–262.Vandenberg, L.N.
, 
Morrie, R.D.
 & 
Adams, D.S.
 (2011). V‐ATPase‐dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis. Dev Dyn, 240, 1889–1904.Villanueva, S.
, 
Burgos, J.
, 
Lopez‐Cayuqueo, K.I.
, 
Lai, K.M.
, 
Valenzuela, D.M.
 & 
Cid, L.P.
 et al. (2015). Cleft Palate, Moderate Lung Developmental Retardation and Early Postnatal Lethality in Mice Deficient in the Kir7.1 Inwardly Rectifying K+ Channel. PloS One, 10, e0139284.Villar, D.
 & 
Schaeffer, D.J.
 (1993). Morphogenetic action of neurotransmitters on regenerating planarians―a review. Biomed Environ Sci, 6, 327–347.Wang, Y.
, 
Stary, J.M.
, 
Wilhelm, J.E.
 & 
Newmark, P.A.
 (2010). A functional genomic screen in planarians identifies novel regulators of germ cell development. Genes Dev, 24, 2081–2092.Wells, P.H.
 (1967). Training flatworms in a Van Oye maze In: Chemistry of Learning (eds Corning W.C. & Ratner S.C.). Plenum, New York, USA, pp. 251–254.Wenemoser, D.
 & 
Reddien, P.W.
 (2010). Planarian regeneration involves distinct stem cell responses to wounds and tissue absence. Dev Biol, 344, 979–991.Wenemoser, D.
, 
Lapan, S.W.
, 
Wilkinson, A.W.
, 
Bell, G.W.
 & 
Reddien, P.W.
 (2012). A molecular wound response program associated with regeneration initiation in planarians. Genes Dev, 26, 988–1002.Werner, S.
, 
Stückemann, T.
, 
Beirán Amigo, M.
, 
Rink, J.C.
, 
Jülicher, F.
 & 
Friedrich, B.M.
 (2015). Scaling and Regeneration of Self‐Organized Patterns. Phys Rev Lett, 114, 138101.Wills, T.J.
, 
Lever, C.
, 
Cacucci, F.
, 
Burgess, N.
 & 
O'Keefe, J.
 (2005). Attractor dynamics in the hippocampal representation of the local environment. Science, 308, 873–876.Wolpert, L.
 (1969). Positional information and the spatial pattern of cellular differentiation. Journal of Theoretical Biology, 25, 1–47.Wong, K.‐F.
 & 
Wang, X.‐J.
(2006). A Recurrent Network Mechanism of Time Integration in Perceptual Decisions. J Neurosci, 26, 1314–1328.https://web.math.princeton.edu/∼kfwong/researchWong, K.‐F.
 & 
Huk, A.C.
 (2008). Temporal dynamics underlying perceptual decision making: insights from the interplay between an attractor model and parietal neurophysiology. Frontiers Neurosci, 2, 245.Wong, R.C.B.
, 
Pera, M.F.
 & 
Pébay, A.
 (2008). Role of gap junctions in embryonic and somatic stem cells. Stem Cell Rev, 4, 283–292.2+Yamashita, M.
 (2013). Electric axon guidance in embryonic retina: galvanotropism revisited. Biochem. Biophys Res Commun, 431, 280–283.Yang, M.
 & 
Brackenbury, W.J.
 (2013). Membrane potential and cancer progression. Front Physiol, 4:185.Yeung, M.K.S.
, 
Tegnér, J.
 & 
Collins, J.J.
 (2002). Reverse engineering gene networks using singular value decomposition and robust regression. Proc Nat Acad Sci, 99, 6163–6168.Zhang, W.
 & 
Bei, M.
 (2015). Kcnh2 and Kcnj8 Interactively Regulate Skin Wound Healing and Regeneration. Wound repair and regeneration, 23, 797–806.Zhang, Y.
 & 
Levin, M.
 (2009). Particle tracking model of electrophoretic morphogen movement reveals stochastic dynamics of embryonic gradient. Dev Dyn, 238, 1923–1935.2+Zhao, M.
, 
Song, B.
, 
Pu, J.
, 
Wada, T.
, 
Reid, B.
 & 
Tai, G.
 et al. (2006). Electrical signals control wound healing through phosphatidylinositol‐3‐OH kinase‐gamma and PTEN. Nature, 442, 457–460.Zhou, Y.
, 
Wong, C.O.
, 
Cho, K.J.
, 
van der Hoeven, D.
, 
Liang, H.
 & 
Thakur, D.P.
 et al. (2015). Signal Transduction. Membrane potential modulates plasma membrane phospholipid dynamics and K‐Ras signaling. Science, 349, 873–876.

## Bibliography

- {{cite key="reg254-bib-0001" text="reg254-bib-0001"}}  (2008). Abbott, S.M. &

Wong, G.K.
 (2008). The conditioning and memory retention of planaria (Dugesia tigrina) for directional preferences. Bios, 79, 160–170.
- {{cite key="reg254-bib-0002" doi="10.1089/ten.tea.2008.0080" pmid="18601591" text="reg254-bib-0002"}}  (2008). Adams, D.S.
 (2008). A new tool for tissue engineers: ions as regulators of morphogenesis during development and regeneration. Tissue Eng, 14, 1461–1468.
- {{cite key="reg254-bib-0003" doi="10.1007/s00441-012-1329-4" pmid="22350846" text="reg254-bib-0003"}}  (2013). Adams, D.S.
 & 
Levin, M.
 (2013). Endogenous voltage gradients as mediators of cell−cell communication: strategies for investigating bioelectrical signals during pattern formation. Cell Tissue Res, 352, 95–122.
- {{cite key="reg254-bib-0004" doi="10.1242/dev.02341" pmid="16554361" text="reg254-bib-0004"}}  (2006). Adams, D.S.
, 
Robinson, K.R.
, 
Fukumoto, T.
, 
Yuan, S.
, 
Albertson, R.C.
 & 
Yelick, P.
 et al. (2006). Early, H+‐V‐ATPase‐dependent proton flux is necessary for consistent left−right patterning of non‐mammalian vertebrates. Development
- {{cite key="reg254-bib-0005" doi="10.1242/dev.02812" pmid="17329365" text="reg254-bib-0005"}}  (2007). Adams, D.S.
, 
Masi, A.
 & 
Levin, M.
 (2007). H+ pump‐dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration. Development, 134, 1323–1335.
- {{cite key="reg254-bib-0006" doi="10.1242/bio.20133665" pmid="23519324" text="reg254-bib-0006"}}  (2013). Adams, D.S.
, 
Tseng, A.S.
 & 
Levin, M.
 (2013). Light‐activation of the Archaerhodopsin H(+)‐pump reverses age‐dependent loss of vertebrate regeneration: sparking system‐level controls in vivo. Biol Open, 2, 306–313.
- {{cite key="reg254-bib-0007" doi="10.1387/ijdb.140207ml" pmid="25896279" text="reg254-bib-0007"}}  (2014). Adams, D.S.
, 
Lemire, J.M.
, 
Kramer, R.H.
 & 
Levin, M.
 (2014). Optogenetics in Developmental Biology: using light to control ion flux‐dependent signals in Xenopus embryos. Int J Dev Bio, 58, 851–861.
- {{cite key="reg254-bib-0008" doi="10.1113/JP271930" pmid="26864374" text="reg254-bib-0008"}}  (2016). Adams, D.S.
, 
Uzel, S.G.
, 
Akagi, J.
, 
Wlodkowic, D.
, 
Andreeva, V.
 & 
Yelick, P.C.
 et al. (2016). Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2‐associated Andersen−Tawil syndrom
- {{cite key="reg254-bib-0009" doi="10.1101/cshperspect.a000505" pmid="20182600" text="reg254-bib-0009"}}  (2010). Adell, T.
, 
Cebrià, F.
 & 
Saló, E.
 (2010). Gradients in planarian regeneration and homeostasis. Cold Spring Harb Persp Bio, 2, a000505.
- {{cite key="reg254-bib-0010" doi="10.1002/dvdy.10249" pmid="12557208" text="reg254-bib-0010"}}  (2003). Agata, K.
, 
Tanaka, T.
, 
Kobayashi, C.
, 
Kato, K.
 & 
Saitoh, Y.
 (2003). Intercalary regeneration in planarians. Dev Dyn, 226, 308–316.
- {{cite key="reg254-bib-0011" doi="10.1371/journal.pgen.1004400" pmid="24922054" text="reg254-bib-0011"}}  (2014). Almuedo‐Castillo, M.
, 
Crespo, X.
, 
Seebeck, F.
, 
Bartscherer, K.
, 
Salò, E.
 & 
Adell, T.
 (2014). JNK controls the onset of mitosis in planarian stem cells and triggers apoptotic cell death required for regeneration and remodeling. PL
- {{cite key="reg254-bib-0012" doi="10.1016/j.neuroscience.2008.11.011" pmid="19063945" text="reg254-bib-0012"}}  (2009). Aoki, R.
, 
Wake, H.
, 
Sasaki, H.
 & 
Agata, K.
 (2009). Recording and spectrum analysis of the planarian electroencephalogram. Neuroscience, 159, 908–914.
- {{cite key="reg254-bib-0013" doi="10.2174/092986709787002835" pmid="19149563" text="reg254-bib-0013"}}  (2009). Arcangeli, A.
, 
Crociani, O.
, 
Lastraioli, E.
, 
Masi, A.
, 
Pillozzi, S.
 & 
Becchetti, A.
 (2009). Targeting ion channels in cancer: a novel frontier in antineoplastic therapy. Cur Medicin Chem, 16, 66–93.
- {{cite key="reg254-bib-0014" doi="10.1242/jeb.201.9.1263" pmid="9547303" text="reg254-bib-0014"}}  (1998). Asano, Y.
, 
Nakamura, S.
, 
Ishida, S.
, 
Azuma, K.
 & 
Shinozawa, T.
 (1998). Rhodopsin‐like proteins in planarian eye and auricle: detection and functional analysis. J Exp Biol, 201, 1263–1271.
- {{cite key="reg254-bib-0015" doi="10.1016/j.mod.2007.10.011" pmid="18160269" text="reg254-bib-0015"}}  (2008). Aw, S.
, 
Adams, D.S.
, 
Qiu, D.
 & 
Levin, M.
 (2008). H,K‐ATPase protein localization and Kir4.1 function reveal concordance of three axes during early determination of left−right asymmetry. Mech Dev, 125, 353–372.
- {{cite key="reg254-bib-0016" doi="10.1021/ac301137c" pmid="22725692" text="reg254-bib-0016"}}  (2012). Balaconis, M.K.
 & 
Clark, H.A.
 (2012). Biodegradable optode‐based nanosensors for in vivo monitoring. Anal Chem, 84, 5787–5793.
- {{cite key="reg254-bib-0017" doi="10.1016/j.bbamem.2015.02.024" pmid="25749155" text="reg254-bib-0017"}}  (2015). Barghouth, P.G.
, 
Thiruvalluvan, M.
 & 
Oviedo, N.J.
 (2015). Bioelectrical regulation of cell cycle and the planarian model system. Biochim Biophys Acta, 10, 2629–2637.
- {{cite key="reg254-bib-0018" doi="10.1146/annurev-cellbio-100814-125338" pmid="26566112" text="reg254-bib-0018"}}  (2015). Bates, E.
 (2015). Ion channels in development and cancer. Annu Rev Cell Dev Biol, 31, 231–247.
- {{cite key="reg254-bib-0019" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" text="reg254-bib-0019"}}  (2011). Beane, W.S.
, 
Morokuma, J.
, 
Adams, D.S.
 & 
Levin, M.
 (2011). A chemical genetics approach reveals H,K‐ATPase‐mediated membrane voltage is required for planarian head regeneration. Chem Biol, 18, 77–89.
- {{cite key="reg254-bib-0020" doi="10.1242/dev.086900" pmid="23250205" text="reg254-bib-0020"}}  (2013). Beane, W.S.
, 
Morokuma, J.
, 
Lemire, J.M.
 & 
Levin, M.
 (2013). Bioelectric signaling regulates head and organ size during planarian regeneration. Development, 140, 313–322.
- {{cite key="reg254-bib-0021" doi="10.1371/journal.pcbi.1003281" pmid="24204230" text="reg254-bib-0021"}}  (2013). Becker, K.
, 
Balsa‐Canto, E.
, 
Cicin‐Sain, D.
, 
Hoermann, A.
, 
Janssens, H.
 & 
Banga, J.R.
 et al. (2013). Reverse‐Engineering Post‐Transcriptional Regulation of Gap Genes in Drosophila melanogaster
. PLoS Comput Biol, 9, e1003281.
- {{cite key="reg254-bib-0022" doi="10.1016/j.conb.2011.10.023" pmid="22119320" text="reg254-bib-0022"}}  (2012). Bernstein, J.G.
, 
Garrity, P.A.
 & 
Boyden, E.S.
 (2012). Optogenetics and thermogenetics: technologies for controlling the activity of targeted cells within intact neural circuits. Curr Opin Neurobiol, 22, 61–71.
- {{cite key="reg254-bib-0023" doi="10.1371/journal.pone.0118091" pmid="25695252" text="reg254-bib-0023"}}  (2015). Bessonov, N.
, 
Levin, M.
, 
Morozova, N.
, 
Reinberg, N.
, 
Tosenberger, A.
 & 
Volpert, V.
 (2015). On a model of pattern regeneration based on cell memory. PloS One, 10, e0118091.
- {{cite key="reg254-bib-0024" doi="10.1037/h0044394" pmid="13868584" text="reg254-bib-0024"}}  (1962). Best, J.
 & 
Rubenstein, I.
 (1962). Maze leaning and associated behavior in Planaria. J Comp Phy Psy, 55, 560–566.
- {{cite key="reg254-bib-0025" doi="10.1242/dmm.005561" pmid="20959630" text="reg254-bib-0025"}}  (2011). Blackiston, D.
, 
Adams, D.S.
, 
Lemire, J.M.
, 
Lobikin, M.
 & 
Levin, M.
 (2011). Transmembrane potential of GlyCl‐expressing instructor cells induces a neoplastic‐like conversion of melanocytes via a serotonergic pathway. Dis Model Mech,
- {{cite key="reg254-bib-0026" doi="10.1007/s13311-014-0317-7" pmid="25449797" text="reg254-bib-0026"}}  (). Blackiston, D.
, 
Anderson, G.
, 
Rahman, N.
, 
Bieck, C.
 & 
Levin, M.
 (2015a). A novel method for inducing nerve growth via modulation of host resting potential: gap junction‐mediated and serotonergic signaling mechanisms. Neurotherapeut
- {{cite key="reg254-bib-0027" doi="10.1080/19420889.2015.1073424" pmid="27066165" text="reg254-bib-0027"}}  (). Blackiston, D.
, 
Shomrat, T.
 & 
Levin, M.
 (2015b). The stability of memories during brain remodeling: a perspective. Commun Int Biol, 8, e1073424.
- {{cite key="reg254-bib-0028" doi="10.1242/dev.082982" pmid="23318635" text="reg254-bib-0028"}}  (2013). Blassberg, R.A.
, 
Felix, D.A.
, 
Tejada‐Romero, B.
 & 
Aboobaker, A.A.
 (2013). 
PBX/extradenticle is required to re‐establish axial structures and polarity during planarian regeneration. Development, 140, 730–739.
- {{cite key="reg254-bib-0029" pmid="13480046" text="reg254-bib-0029"}}  (1957). Bonaventure, N.
 (1957). Galvanotropisme De Regenerats Monstrueux De Planaires―Monstres Bifides Et Heteromorphoses. Comptes Rendus Des Seances De La Societe De Biologie Et De Ses Filiales, 151, 598–602.
- {{cite key="reg254-bib-0030" doi="10.1186/gb-2006-7-5-r36" pmid="16686963" text="reg254-bib-0030"}}  (2006). Bonneau, R.
, 
Reiss, D.J.
, 
Shannon, P.
, 
Facciotti, M.
, 
Hood, L.
, 
Baliga, N.S.
 & 
Thorsson, V.
 (2006). The Inferelator: an algorithm for learning parsimonious regulatory networks from systems‐biology data sets de novo. Genome Biol
- {{cite key="reg254-bib-0031" doi="10.1016/s0074-7696(08)61793-3" pmid="6749746" text="reg254-bib-0031"}}  (1982). Borgens, R.B.
 (1982). What is the role of naturally produced electric current in vertebrate regeneration and healing. Int Rev Cytol, 76, 245–298.
- {{cite key="reg254-bib-0032" text="reg254-bib-0032"}}  (1989). Borgens, R.
, 
Robinson, K.
, 
Vanable, J.
 & 
McGinnis, M.
 (1989). Electric fields in vertebrate repair. Alan R. Liss, New York, USA.
- {{cite key="reg254-bib-0033" doi="10.1093/nar/gkv1148" pmid="26578570" text="reg254-bib-0033"}}  (2015). Brandl, H.
, 
Moon, H.
, 
Vila‐Farre, M.
, 
Liu, S.Y.
, 
Henry, I.
 & 
Rink, J.C.
 (2015). PlanMine―a mineable resource of planarian biology and biodiversity. Nucleic Acids Res, 44, 764–773.
- {{cite key="reg254-bib-0034" doi="10.1038/nrg2556" pmid="19337290" text="reg254-bib-0034"}}  (2009). Brock, A.
, 
Chang, H.
 & 
Huang, S.
 (2009). Non‐genetic heterogeneity—a mutation‐independent driving force for the somatic evolution of tumours. Nat Rev Gen, 10, 336–342.
- {{cite key="reg254-bib-0035" text="reg254-bib-0035"}}  (1955). Brøndsted, H.V.
 (1955). Planarian regeneration. Biol Rev, 30, 65–126.
- {{cite key="reg254-bib-0036" text="reg254-bib-0036"}}  (1962). Brown, F.A.
 (1962). Response of the planarian, Dugesia, to very weak horizontal electrostatic fields. Biol Bullet, 123, 282–294.
- {{cite key="reg254-bib-0037" doi="10.1038/209533b0" pmid="5919597" text="reg254-bib-0037"}}  (1966). Brown, F.A.
 (1966). Effects and after‐effects on planarians of reversals of the horizontal magnetic vector. Nature, 209, 533–535.
- {{cite key="reg254-bib-0038" doi="10.1038/202469a0" pmid="14167828" text="reg254-bib-0038"}}  (1964). Brown, F.A.
 & 
Park, Y.H.
 (1964). Seasonal variations in sign and strength of gamma‐taxis in planarians. Nature, 202, 469–471.
- {{cite key="reg254-bib-0039" doi="10.1186/1471-213X-11-29" pmid="21599922" text="reg254-bib-0039"}}  (2011). Carneiro, K.
, 
Donnet, C.
, 
Rejtar, T.
, 
Karger, B.L.
, 
Barisone, G.A.
, 
Diaz, E.
, 
Kortagere, S.
, 
Lemire, J.M.
 & 
Levin, M.
 (2011). Histone deacetylase activity is necessary for left−right patterning during vertebrate development
- {{cite key="reg254-bib-0040" doi="10.1007/BF00224579" pmid="4836487" text="reg254-bib-0040"}}  (1974). Carpenter, K.S.
, 
Morita, M.
 & 
Best, J.B.
 (1974). Ultrastructure of the photoreceptor of the planarian Dugesia dorotocephala
. Cell and tissue research, 148, 143–158.
- {{cite key="reg254-bib-0041" doi="10.1016/j.neures.2008.04.005" pmid="18499291" text="reg254-bib-0041"}}  (2008). Cebrià, F.
 (2008). Organization of the nervous system in the model planarian Schmidtea mediterranea: an immunocytochemical study. Neurosci Res, 61, 375–384.
- {{cite key="reg254-bib-0042" doi="10.1021/jp508304h" pmid="25286866" text="reg254-bib-0042"}}  (2014). Cervera, J.
, 
Alcaraz, A.
 & 
Mafe, S.
 (2014). Membrane potential bistability in nonexcitable cells as described by inward and outward voltage‐gated ion channels. J Phys Chem B, 118, 12444–12450.
- {{cite key="reg254-bib-0043" doi="10.1021/jp512900x" pmid="25622192" text="reg254-bib-0043"}}  (2015). Cervera, J.
, 
Manzanares, J.A.
 & 
Mafe, S.
 (2015). Electrical coupling in ensembles of nonexcitable cells: modeling the spatial map of single cell potentials. J Phys Chem B, 119, 2968–2978.
- {{cite key="reg254-bib-0044" doi="10.1152/jn.00318.2006" pmid="16870840" text="reg254-bib-0044"}}  (2006). Chambers, J.J.
, 
Banghart, M.R.
, 
Trauner, D.
 & 
Kramer, R.H.
 (2006). Light‐induced depolarization of neurons using a modified Shaker K(+) channel and a molecular photoswitch. J Neurophysiol, 96, 2792–2796.
- {{cite key="reg254-bib-0045" doi="10.1016/j.parint.2012.12.001" pmid="23246536" text="reg254-bib-0045"}}  (2013). Chan, J.D.
, 
Zarowiecki, M.
 & 
Marchant, J.S.
 (2013). Ca2+ channels and praziquantel: a view from the free world. Parasitology Int, 62, 619–628.
- {{cite key="reg254-bib-0046" doi="10.1371/journal.ppat.1003942" pmid="24586156" text="Chan et al., 2014"}} Chan (2014). Chan, J.D.
, 
Agbedanu, P.N.
, 
Zamanian, M.
, 
Gruba, S.M.
, 
Haynes, C.L.
 & 
Day, T.A.
 et al. (2014). “Death and axes”: unexpected Ca(2+) entry phenologs predict new anti‐schistosomal agents. PLoS Pathog, 10, e1003942.
- {{cite key="reg254-bib-0047" doi="10.1371/journal.pntd.0004063" pmid="26367744" text="reg254-bib-0047"}}  (2015). Chan, J.D.
, 
Agbedanu, P.N.
, 
Grab, T.
, 
Zamanian, M.
, 
Dosa, P.I.
 & 
Day, T.A.
 et al. (2015). Ergot alkaloids (Re) generate new leads as antiparasitics. PLoS Negl Trop Dis, 9, e0004063.
- {{cite key="reg254-bib-0048" doi="10.1016/j.devcel.2009.07.014" pmid="19686688" text="reg254-bib-0048"}}  (2009). Chera, S.
, 
Ghila, L.
, 
Dobretz, K.
, 
Wenger, Y.
, 
Bauer, C.
& 
Buzgariu, W.
 et al. (2009). Apoptotic cells provide an unexpected source of Wnt3 signaling to drive hydra head regeneration. Dev Cell, 17, 279–289.
- {{cite key="reg254-bib-0049" doi="10.4172/2324-9110.S1-002" pmid="25525610" text="reg254-bib-0049"}}  (). Chernet, B.
 & 
Levin, M.
 (2013a). Endogenous voltage potentials and the microenvironment: bioelectric signals that reveal, induce and normalize cancer. J Clin Exp Oncol, Suppl 1, S1–002.
- {{cite key="reg254-bib-0050" doi="10.1242/dmm.010835" pmid="23471912" text="reg254-bib-0050"}}  (). Chernet, B.T.
 & 
Levin, M.
 (2013b). Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model. Dis Model Mech, 6, 595–607.
- {{cite key="reg254-bib-0051" doi="10.18632/oncotarget.1935" pmid="24830454" text="reg254-bib-0051"}}  (2014). Chernet, B.T.
 & 
Levin, M.
 (2014). Transmembrane voltage potential of somatic cells controls oncogene‐mediated tumorigenesis at long‐range. Oncotarget, 5, 3287–3306.
- {{cite key="reg254-bib-0052" text="reg254-bib-0052"}}  (1941). Child, C.M.
 (1941). Patterns and Problems of Development. The University of Chicago Press, Oxford, England.
- {{cite key="reg254-bib-0053" doi="10.1016/j.cell.2007.02.052" pmid="17512411" text="reg254-bib-0053"}}  (2007). Chuang, C.‐F.
, 
VanHoven, M.K.
, 
Fetter, R.D.
, 
Verselis, V.K.
 & 
Bargmann, C.I.
 (2007). An innexin‐dependent cell network establishes left−right neuronal asymmetry in C
. elegans. Cell, 129, 787–799.
- {{cite key="reg254-bib-0054" doi="10.1126/science.56781" pmid="56781" text="reg254-bib-0054"}}  (1976). Cone, C.D.
 & 
Cone, C.M.
 (1976). Induction of mitosis in mature neurons in central nervous system by sustained depolarization. Science, 192, 155–158.
- {{cite key="reg254-bib-0055" doi="10.1016/s0022-5193(84)80200-3" pmid="6151021" text="reg254-bib-0055"}}  (1984). Cooper, M.S.
 (1984). Gap junctions increase the sensitivity of tissue cells to exogenous electric fields. J Theor Biol, 111, 123.
- {{cite key="reg254-bib-0056" doi="10.1080/00223980.1964.9916729" pmid="14163619" text="reg254-bib-0056"}}  (1964). Corning, W.C.
 (1964). Evidence of right−left discrimination in planarians. J Psychol, 58, 131–139.
- {{cite key="reg254-bib-0057" doi="10.1038/445715a" pmid="17301775" text="reg254-bib-0057"}}  (2007). Couzin, I.
 (2007). Collective minds. Nature, 445, 715.
- {{cite key="reg254-bib-0058" doi="10.1371/journal.pcbi.1002589" pmid="22807664" text="reg254-bib-0058"}}  (2012). Crombach, A.
, 
Wotton, K.R.
, 
Cicin‐Sain, D.
, 
Ashyraliyev, M.
 & 
Jaeger, J.
 (2012). Efficient reverse‐engineering of a developmental gene regulatory network. PLoS Comput Biol, 8, e1002589.
- {{cite key="reg254-bib-0059" doi="10.1242/dev.078592" pmid="22949619" text="reg254-bib-0059"}}  (2012). Dahal, G.R.
, 
Rawson, J.
, 
Gassaway, B.
, 
Kwok, B.
, 
Tong, Y.
 & 
Ptacek, L.J.
 et al. (2012). An inwardly rectifying K+ channel is required for patterning. Development, 139, 3653–3664.
- {{cite key="reg254-bib-0060" doi="10.1038/srep06388" pmid="25227263" text="reg254-bib-0060"}}  (2014). Dexter, J.P.
, 
Tamme, M.B.
, 
Lind, C.H.
 & 
Collins, E.‐M.S.
 (2014). On‐chip immobilization of planarians for in vivo imaging. Sci Rep, 4, 6388.
- {{cite key="reg254-bib-0061" doi="10.1002/jcp.1030400103" pmid="12981131" text="reg254-bib-0061"}}  (1952). Dimmitt, J.
 & 
Marsh, G.
 (1952). Electrical control of morphogenesis in regenerating Dugesia tigrina. II. Potential gradient vs. current density as control factors. J Cell Comp Physiol, 40, 11–23.
- {{cite key="reg254-bib-0062" doi="10.1098/rstb.2013.0092" pmid="24493741" text="reg254-bib-0062"}}  (2014). Djamgoz, M.B.
, 
Coombes, R.C.
 & 
Schwab, A.
 (2014). Ion transport and cancer: from initiation to metastasis. philosophical transactions of the royal society of london. Series B, Biological Sci, 369, 20130092.
- {{cite key="reg254-bib-0063" text="reg254-bib-0063"}}  (2006). Doursat, R.
 (2006). The growing canvas of biological development: multiscale pattern generation on an expanding lattice of gene regulatory networks. InterJournal: Complex Systems, 1809.
- {{cite key="reg254-bib-0064" text="reg254-bib-0064"}}  (2014). Doursat, R.
 & 
Sanchez, C.
 (2014). Growing fine‐grained multicellular robots. Soft Robotics, 1, 110–121.
- {{cite key="reg254-bib-0065" text="reg254-bib-0065"}}  (2013). Doursat, R.
, 
Sayama, H.
 & 
Michel, O.
 (2013). A review of morphogenetic engineering. Nat Comput, 12, 517–535.
- {{cite key="reg254-bib-0066" doi="10.1016/j.devcel.2005.05.008" pmid="15992548" text="reg254-bib-0066"}}  (2005). Duboc, V.
, 
Rottinger, E.
, 
Lapraz, F.
, 
Besnardeau, L.
& 
Lepage, T.
 (2005). Left−right asymmetry in the sea urchin embryo is regulated by nodal signaling on the right side. Dev Cell, 9, 147–158.
- {{cite key="reg254-bib-0067" doi="10.3390/ijms161126065" pmid="26610482" text="reg254-bib-0067"}}  (2015). Emmons‐Bell, M.
, 
Durant, F.
, 
Hammelman, J.
, 
Bessonov, N.
, 
Volpert, V.
 & 
Morokuma, J.
 et al. (2015). Gap junctional blockade stochastically induces different species‐specific head anatomies in genetically wild‐type Girardia doroto
- {{cite key="reg254-bib-0068" doi="10.1016/j.bbagrm.2014.07.021" pmid="25088176" text="reg254-bib-0068"}}  (2015). Erler, P.
 & 
Monaghan, J.R.
 (2015). The link between injury‐induced stress and regenerative phenomena: a cellular and genetic synopsis. Biochimica et Biophysica Acta (BBA) ‐ Gene Regulatory Mech, 1849, 454–461.
- {{cite key="reg254-bib-0069" doi="10.1002/dvdy.20870" pmid="16786594" text="reg254-bib-0069"}}  (2006). Esser, A.T.
, 
Smith, K.C.
, 
Weaver, J.C.
 & 
Levin, M.
 (2006). Mathematical model of morphogen electrophoresis through gap junctions. Dev Dyn, 235, 2144–2159.
- {{cite key="reg254-bib-0070" pmid="13156363" text="reg254-bib-0070"}}  (1953). Farinella‐Ferruzza, N.
 (1953). Risultati di trapianti di bottone codale di urodeli su anuri e vice versa. Riv Biol, 45, 523–527.
- {{cite key="reg254-bib-0071" text="reg254-bib-0071"}}  (1956). Farinella‐Ferruzza, N.
 (1956). The transformation of a tail into a limb after xenoplastic transformation. Experientia, 15, 304–305.
- {{cite key="reg254-bib-0072" text="reg254-bib-0072"}}  (2013). Fernandez, N.
, 
Maldonado, C.
 & 
Gershenson, C.
 (2013). Information measures of complexity, emergence, self‐organization, homeostasis, and autopoiesis. arXiv:1304.1842v3.
- {{cite key="reg254-bib-0073" doi="10.1016/j.ydbio.2011.05.669" pmid="21664348" text="reg254-bib-0073"}}  (2011). Forsthoefel, D.J.
, 
Park, A.E.
 & 
Newmark, P.A.
 (2011). Stem cell‐based growth, regeneration, and remodeling of the planarian intestine. Dev Biol, 356, 445–459.
- {{cite key="reg254-bib-0074" doi="10.1242/dev.101345" pmid="24700819" text="reg254-bib-0074"}}  (2014). Fraguas, S.
, 
Barberán, S.
, 
Iglesias, M.
, 
Rodríguez‐Esteban, G.
 & 
Cebrià, F.
 (2014). egr‐4, a target of EGFR signaling, is required for the formation of the brain primordia and head regeneration in planarians. Development, 141, 1835
- {{cite key="reg254-bib-0075" doi="10.1098/rsif.2014.1383" pmid="25788538" text="reg254-bib-0075"}}  (2015). Friston, K.
, 
Levin, M.
, 
Sengupta, B.
 & 
Pezzulo, G.
 (2015). Knowing one's place: a free‐energy approach to pattern regulation. J R Soc Interface, 12, 20141383.
- {{cite key="reg254-bib-0076" doi="10.1159/000088451" pmid="16280633" text="reg254-bib-0076"}}  (). Fukumoto, T.
, 
Blakely, R.
 & 
Levin, M.
 (2005a). Serotonin transporter function is an early step in left−right patterning in chick and frog embryos. Dev Neurosc, 27, 349–363.
- {{cite key="reg254-bib-0077" doi="10.1016/j.cub.2005.03.044" pmid="15886096" text="reg254-bib-0077"}}  (). Fukumoto, T.
, 
Kema, I.P.
 & 
Levin, M.
 (2005b). Serotonin signaling is a very early step in patterning of the left−right axis in chick and frog embryos. Curr Biol, 15, 794–803.
- {{cite key="reg254-bib-0078" text="reg254-bib-0078"}}  (2013). Funk, R.
 (2013). Ion gradients in tissue and organ biology. Biological Syst, 2, 2.
- {{cite key="reg254-bib-0079" doi="10.1515/znc-1998-7-819" pmid="9755518" text="reg254-bib-0079"}}  (1998). Fuster, J.M.
 (1998). Cellular dynamics of network memory. Z Naturforsch [C], 53, 670–676.
- {{cite key="reg254-bib-0080" doi="10.1152/ajplung.00183.2012" pmid="22923644" text="reg254-bib-0080"}}  (2012). Gairhe, S.
, 
Bauer, N.N.
, 
Gebb, S.A.
 & 
McMurtry, I.F.
 (2012). Serotonin passes through myoendothelial gap junctions to promote pulmonary arterial smooth muscle cell differentiation. American journal of physiology. Lung cellular and mo
- {{cite key="reg254-bib-0081" doi="10.1126/scisignal.aab0562" pmid="26012633" text="reg254-bib-0081"}}  (2015). Gao, R.
, 
Zhao, S.
, 
Jiang, X.
, 
Sun, Y.
, 
Gao, J.
 & 
Borleis, J.
 et al. (2015). A large‐scale screen reveals genes that mediate electrotaxis in Dictyostelium discoideum
. Sci Signaling, 8, ra50.
- {{cite key="reg254-bib-0082" doi="10.7554/eLife.00247" pmid="24040508" text="reg254-bib-0082"}}  (2013). Gaviño, M.A.
, 
Wenemoser, D.
, 
Wang, I.E.
 & 
Reddien, P.W.
 (2013). Tissue absence initiates regeneration through Follistatin‐mediated inhibition of Activin signaling. Elife, 2, e00247.
- {{cite key="reg254-bib-0083" doi="10.1242/dmm.006692" pmid="21135057" text="reg254-bib-0083"}}  (2011). Gentile, L.
, 
Cebria, F.
 & 
Bartscherer, K.
 (2011). The planarian flatworm: an in vivo model for stem cell biology and nervous system regeneration. Dis Model Mech, 4, 12–19.
- {{cite key="reg254-bib-0084" doi="10.1007/BF00289234" pmid="4663624" text="reg254-bib-0084"}}  (1972). Gierer, A.
& 
Meinhardt, H.
 (1972). A theory of biological pattern formation. Kybernetik, 12, 30–39.
- {{cite key="reg254-bib-0085" doi="10.1007/s10495-009-0445-4" pmid="20069458" text="reg254-bib-0085"}}  (2010). González‐Estévez, C.
 & 
Saló, E.
 (2010). Autophagy and apoptosis in planarians. Apoptosis, 15, 279–292.
- {{cite key="reg254-bib-0086" doi="10.1073/pnas.0703588104" pmid="17686979" text="reg254-bib-0086"}}  (2007). González‐Estévez, C.
, 
Felix, D.A.
, 
Aboobaker, A.A.
 & 
Saló, E.
 (2007). Gtdap‐1 promotes autophagy and is required for planarian remodeling during regeneration and starvation. Proc Nat Acad Sci, 104, 13373–13378.
- {{cite key="reg254-bib-0087" doi="10.1371/journal.pgen.1002619" pmid="22479207" text="reg254-bib-0087"}}  (2012). González‐Estévez, C.
, 
Felix, D.A.
, 
Smith, M.D.
, 
Paps, J.
, 
Morley, S.J.
 & 
James, V.
 et al. (2012). SMG‐1 and mTORC1 act antagonistically to regulate response to injury and growth in planarians. PLoS Genet, 8, e1002619.
- {{cite key="reg254-bib-0088" doi="10.1016/j.cell.2009.06.034" pmid="19682730" text="reg254-bib-0088"}}  (2009). Gupta, P.B.
, 
Onder, T.T.
, 
Jiang, G.
, 
Tao, K.
, 
Kuperwasser, C.
 & 
Weinberg, R.A.
 et al. (2009). Identification of selective inhibitors of cancer stem cells by high‐throughput screening. Cell, 138, 645–659.
- {{cite key="reg254-bib-0089" doi="10.1126/science.1150029" pmid="18063757" text="reg254-bib-0089"}}  (2008). Gurley, K.A.
, 
Rink, J.C.
 & 
Alvarado, A.S.
 (2008). β‐Catenin defines head versus tail identity during planarian regeneration and homeostasis. Science, 319, 323–327.
- {{cite key="reg254-bib-0090" doi="10.1016/j.scr.2011.11.001" pmid="22169460" text="reg254-bib-0090"}}  (2012). Halley, J.D.
, 
Smith‐Miles, K.
, 
Winkler, D.A.
, 
Kalkan, T.
, 
Huang, S.
 & 
Smith, A.
 (2012). Self‐organizing circuitry and emergent computation in mouse embryonic stem cells. Stem Cell Res, 8, 324–333.
- {{cite key="reg254-bib-0091" doi="10.1007/s00427-005-0051-6" pmid="16534626" text="reg254-bib-0091"}}  (2006). Hibino, T.
, 
Ishii, Y.
, 
Levin, M.
 & 
Nishino, A.
 (2006). Ion flow regulates left−right asymmetry in sea urchin development. Dev Genes Evol, 216, 265–276.
- {{cite key="reg254-bib-0092" doi="10.1242/dev.123612" pmid="26525673" text="reg254-bib-0092"}}  (2015). Hill, E.M.
 & 
Petersen, C.P.
 (2015). Wnt/Notum spatial feedback inhibition controls neoblast differentiation to regulate reversible growth of the planarian brain. Development, 142, 4217–4229.
- {{cite key="reg254-bib-0093" doi="10.1073/pnas.1314922110" pmid="24248356" text="reg254-bib-0093"}}  (2013). Hoel, E.P.
, 
Albantakis, L.
 & 
Tononi, G.
 (2013). Quantifying causal emergence shows that macro can beat micro. Proc Natl Acad Sci UA, 110, 19790–19795.
- {{cite key="reg254-bib-0094" text="reg254-bib-0094"}}  (1975). Holland, J.H.
 (1975). Adaptation in natural and artificial systems: an introductory analysis with applications to biology, control, and artificial intelligence. Michigan University Press, Ann Arbor, MI, USA.
- {{cite key="reg254-bib-0095" doi="10.1016/j.ydbio.2008.02.051" pmid="18406403" text="reg254-bib-0095"}}  (2008). Hoptak‐Solga, A.D.
, 
Nielsen, S.
, 
Jain, I.
, 
Thummel, R.
, 
Hyde, D.R.
 & 
Iovine, M.K.
 (2008). Connexin43 (GJA1) is required in the population of dividing cells during fin regeneration. Dev Biol, 317, 541.
- {{cite key="reg254-bib-0096" doi="10.1158/0008-5472.CAN-10-1169" pmid="20651255" text="reg254-bib-0096"}}  (2010). House, C.D.
, 
Vaske, C.J.
, 
Schwartz, A.M.
, 
Obias, V.
, 
Frank, B.
 & 
Luu, T.
 et al. (2010). Voltage‐gated Na+ channel SCN5A is a key regulator of a gene transcriptional network that controls colon cancer invasion. Cancer Res, 70, 695
- {{cite key="reg254-bib-0097" doi="10.1016/j.semcancer.2011.05.003" pmid="21640825" text="reg254-bib-0097"}}  (2011). Huang, S.
 (2011). On the intrinsic inevitability of cancer: from foetal to fatal attraction. Semin Cancer Biol, 21, 183–199.
- {{cite key="reg254-bib-0098" doi="10.1083/jcb.201404136" pmid="25049269" text="reg254-bib-0098"}}  (2014). Huang, X.
 & 
Jan, L.Y.
 (2014). Targeting potassium channels in cancer. Cell Biol, 206, 151–162.
- {{cite key="reg254-bib-0099" doi="10.1016/j.semcdb.2009.07.003" pmid="19595782" text="reg254-bib-0099"}}  (2009). Huang, S.
, 
Ernberg, I.
 & 
Kauffman, S.
, (2009). Cancer attractors: a systems view of tumors from a gene network dynamics and developmental perspective. Semin Cell Dev Biol, 20, 869–876.
- {{cite key="reg254-bib-0100" doi="10.4161/epi.23211" pmid="23235145" text="reg254-bib-0100"}}  (2013). Hubert, A.
, 
Henderson, J.M.
, 
Ross, K.G.
, 
Cowles, M.W.
, 
Torres, J.
 & 
Zayas, R.M.
 (2013). Epigenetic regulation of planarian stem cells by the SET1/MLL family of histone methyltransferases. Epigenetics, 8, 79–91.
- {{cite key="reg254-bib-0101" doi="10.1016/j.gene.2004.02.034" pmid="15177676" text="reg254-bib-0101"}}  (2004). Hwang, J.S.
, 
Kobayashi, C.
, 
Agata, K.
, 
Ikeo, K.
 & 
Gojobori, T.
 (2004). Detection of apoptosis during planarian regeneration by the expression of apoptosis‐related genes and TUNEL assay. Gene, 333, 15–25.
- {{cite key="reg254-bib-0102" text="reg254-bib-0102"}}  (1932). Hyman, L.
 (1932). Studies on the correlation between metabolic gradients, electrical gradients, and galvanotaxis II: galvanotaxis of the brown hydra and some non‐fissioning planarians. Physiol Zool, 5, 185–190.
- {{cite key="reg254-bib-0103" text="reg254-bib-0103"}}  (1951). Hyman, L.H.
 (1951). The Invertebrates: Platyhelminthes and Rhynchocoela: The Acoelomate Bilateria, Vol. 2, McGraw‐Hill, New York, USA.
- {{cite key="reg254-bib-0104" doi="10.1242/dev.020289" pmid="18287199" text="reg254-bib-0104"}}  (2008). Iglesias, M.
, 
Gomez‐Skarmeta, J.L.
, 
Saló, E.
 & 
Adell, T.
 (2008). Silencing of Smed‐βcatenin1 generates radial‐like hypercephalized planarians. Development, 135, 1215–1221.
- {{cite key="reg254-bib-0105" doi="10.1016/j.ydbio.2011.07.013" pmid="21806978" text="reg254-bib-0105"}}  (2011). Iglesias, M.
, 
Almuedo‐Castillo, M.
, 
Aboobaker, A.A.
 & 
Saló, E.
 (2011). Early planarian brain regeneration is independent of blastema polarity mediated by the Wnt/β‐catenin pathway. Dev Biol, 358, 68–78.
- {{cite key="reg254-bib-0106" doi="10.1186/s40851-014-0010-z" pmid="26605052" text="reg254-bib-0106"}}  (2015). Inoue, T.
, 
Hoshino, H.
, 
Yamashita, T.
, 
Shimoyama, S.
 & 
Agata, K.
 (2015). Planarian shows decision‐making behavior in response to multiple stimuli by integrative brain function. Zoological Lett, 1, 1–15.
- {{cite key="reg254-bib-0107" doi="10.1038/clpt.2012.158" pmid="23073209" text="reg254-bib-0107"}}  (2012). Jablonka, E.
 (2012). Epigenetic variations in heredity and evolution. Clin Pharmacol Ther, 92, 683–688.
- {{cite key="reg254-bib-0108" text="reg254-bib-0108"}}  (2014). Jaeger, J.
 & 
Sharpe, J.
 (2014). On the concept of mechanism in development In: Towards a Theory of Development (eds Minelli A. & Pradeu T.). Oxford University Press, Oxford, UK.
- {{cite key="reg254-bib-0109" doi="10.1038/nature02678" pmid="15254541" text="reg254-bib-0109"}}  (2004). Jaeger, J.
, 
Surkova, S.
, 
Blagov, M.
, 
Janssens, H.
, 
Kosman, D.
 & 
Kozlov, K.N.
 et al. (2004). Dynamic control of positional information in the early Drosophila embryo. Nature, 430, 368–371.
- {{cite key="reg254-bib-0110" doi="10.1098/rstb.1981.0160" pmid="6117911" text="reg254-bib-0110"}}  (1981). Jaffe, L.F.
 (1981). The role of ionic currents in establishing developmental pattern. Philosophical transactions of the Royal Society of London. Series B, Biological sciences, 295, 553–566.
- {{cite key="reg254-bib-0111" doi="10.1038/nrm3043" pmid="21252997" text="reg254-bib-0111"}}  (2011). Jopling, C.
, 
Boue, S.
 & 
Belmonte, J.C.I.
 (2011). Dedifferentiation, transdifferentiation and reprogramming: three routes to regeneration. Nat Rev Mol Cell Biol, 12, 79–89.
- {{cite key="reg254-bib-0112" doi="10.1038/nature14259" pmid="25731175" text="reg254-bib-0112"}}  (2015). Kakugawa, S.
, 
Langton, P.F.
, 
Zebisch, M.
, 
Howell, S.A.
, 
Chang, T.‐H.
 & 
Liu, Y.
 et al. (2015). Notum deacylates Wnt proteins to suppress signalling activity. Nature, 519, 187–192.
- {{cite key="reg254-bib-0113" text="reg254-bib-0113"}}  (2006). Kauffman, S.
 & 
Clayton, P.
 (2006). On emergence, agency, and organization. Biol Philos, 21, 501–521.
- {{cite key="reg254-bib-0114" doi="10.1053/j.gastro.2008.01.033" pmid="18395087" text="reg254-bib-0114"}}  (2008). Kaufhold, M.A.
, 
Krabbenhöft, A.
, 
Song, P.
, 
Engelhardt, R.
, 
Riederer, B.
 & 
Fährmann, M.
 et al. (2008). Localization, Trafficking, and Significance for Acid Secretion of Parietal Cell Kir4.1 and KCNQ1 K+ Channels. Gastroenterology,
- {{cite key="reg254-bib-0115" text="reg254-bib-0115"}}  (2013). Keijzer, F.
, 
van Duijn, M.
 & 
Lyon, P.
 (2013). What nervous systems do: early evolution, input−output, and the skin brain thesis. Adapt Behav, 21, 67–85.
- {{cite key="reg254-bib-0116" text="reg254-bib-0116"}}  (1998). Kobayashi, C.
, 
Kobayashi, S.
, 
Orii, H.
, 
Watanabe, K.
 & 
Agata, K.
 (1998). Identification of two distinct muscles in the planarian Dugesia japonica by their expression of myosin heavy chain genes. Zoo Sci, 15, 861–869.
- {{cite key="reg254-bib-0117" doi="10.1002/jcp.22488" pmid="20945376" text="reg254-bib-0117"}}  (2011). Kucerova, R.
, 
Walczysko, P.
, 
Reid, B.
, 
Ou, J.
, 
Leiper, L.J.
 & 
Rajnicek, A.M.
 et al. (2011). The role of electrical signals in murine corneal wound re‐epithelialization. J Cell Physiol, 226, 1544–1553.
- {{cite key="reg254-bib-0118" doi="10.1016/j.tins.2012.08.003" pmid="22989534" text="reg254-bib-0118"}}  (2012). Kumar, A.
 & 
Brockes, J.P.
 (2012). Nerve dependence in tissue, organ, and appendage regeneration. Trends Neurosci, 35, 691–699.
- {{cite key="reg254-bib-0119" doi="10.1111/j.1432-0436.1978.tb00965.x" pmid="680426" text="reg254-bib-0119"}}  (1978). Lange, C.
 & 
Steele, V.
 (1978). The mechanism of anterior−posterior polarity control in planarians. Differentiation, 11, 1–12.
- {{cite key="reg254-bib-0120" doi="10.1089/scd.2010.0484" pmid="21126173" text="reg254-bib-0120"}}  (2011). Lange, C.
, 
Prenninger, S.
, 
Knuckles, P.
, 
Taylor, V.
, 
Levin, M.
 & 
Calegari, F.
 (2011). The H(+) vacuolar ATPase maintains neural stem Cells Dev mouse cortex. Stem Cells Dev, 20, 843–850.
- {{cite key="reg254-bib-0121" doi="10.1186/s12976-015-0019-9" pmid="26472354" text="reg254-bib-0121"}}  (2015). Law, R.
 & 
Levin, M.
 (2015). Bioelectric memory: modeling resting potential bistability in amphibian embryos and mammalian cells. Theor Biol Med Model, 12, 22.
- {{cite key="reg254-bib-0122" doi="10.1038/srep18353" pmid="26678416" text="reg254-bib-0122"}}  (2015). Leppik, L.P.
, 
Froemel, D.
, 
Slavici, A.
, 
Ovadia, Z.N.
, 
Hudak, L.
 & 
Henrich, D.
 et al. (2015). Effects of electrical stimulation on rat limb regeneration, a new look at an old model. Sci Rep, 5, 18353.
- {{cite key="reg254-bib-0123" doi="10.1002/bdrc.20078" pmid="17061264" text="reg254-bib-0123"}}  (2006). Levin, M.
 (2006). Is the early left−right axis like a plant, a kidney, or a neuron? The integration of physiological signals in embryonic asymmetry. Birth Defects Research Part C: Embryo Today: Reviews, 78, 191–223.
- {{cite key="reg254-bib-0124" doi="10.1016/j.pbiomolbio.2007.03.005" pmid="17481700" text="reg254-bib-0124"}}  (2007). Levin, M.
 (2007). Gap junctional communication in morphogenesis. Progress Biophys Mol Biol, 94, 186–206.
- {{cite key="reg254-bib-0125" doi="10.1016/j.semcdb.2009.04.013" pmid="19406249" text="reg254-bib-0125"}}  (2009). Levin, M.
 (2009). Bioelectric mechanisms in regeneration: unique aspects and future perspectives. Semin Cell Dev Biol, 20, 543–556.
- {{cite key="reg254-bib-0126" doi="10.1002/bies.201100136" pmid="22237730" text="reg254-bib-0126"}}  (). Levin, M.
 (2012a). Molecular bioelectricity in developmental biology: new tools and recent discoveries: control of cell behavior and pattern formation by transmembrane potential gradients. BioEssays, 34, 205–217.
- {{cite key="reg254-bib-0127" doi="10.1016/j.biosystems.2012.04.005" pmid="22542702" text="reg254-bib-0127"}}  (). Levin, M.
 (2012b). Morphogenetic fields in embryogenesis, regeneration, and cancer: non‐local control of complex patterning. Bio Syst, 109, 243–261.
- {{cite key="reg254-bib-0128" doi="10.1002/wsbm.1236" pmid="23897652" text="reg254-bib-0128"}}  (2013). Levin, M.
 (2013). Reprogramming cells and tissue patterning via bioelectrical pathways: molecular mechanisms and biomedical opportunities. Wiley Interdisciplinary Reviews: Systems Biology and Medicine, 5, 657–676.
- {{cite key="reg254-bib-0129" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="reg254-bib-0129"}}  (). Levin, M.
 (2014a). Endogenous bioelectrical networks store non‐genetic patterning information during development and regeneration. Phys, 592, 2295–2305.
- {{cite key="reg254-bib-0130" doi="10.1091/mbc.E13-12-0708" pmid="25425556" text="reg254-bib-0130"}}  (). Levin, M.
 (2014b). Molecular bioelectricity: how endogenous voltage potentials control cell behavior and instruct pattern regulation in vivo. Mol Biol Cell, 25, 3835–3850.
- {{cite key="reg254-bib-0131" doi="10.1006/dbio.1998.9024" pmid="9806775" text="reg254-bib-0131"}}  (1998). Levin, M.
 & 
Mercola, M.
 (1998). Gap junctions are involved in the early generation of left−right asymmetry. Dev Biol, 203, 90–105.
- {{cite key="reg254-bib-0132" doi="10.1242/dev.126.21.4703" pmid="10518488" text="reg254-bib-0132"}}  (1999). Levin, M.
 & 
Mercola, M.
 (1999). Gap junction‐mediated transfer of left−right patterning signals in the early chick blastoderm is upstream of Shh asymmetry in the node. Development, 126, 4703–4714.
- {{cite key="reg254-bib-0133" doi="10.1146/annurev-bioeng-071811-150114" pmid="22809139" text="reg254-bib-0133"}}  (2012). Levin, M.
 & 
Stevenson, C.G.
 (2012). Regulation of cell behavior and tissue patterning by bioelectrical signals: challenges and opportunities for biomedical engineering. Annu Rev Biomed Eng, 14, 295–323.
- {{cite key="reg254-bib-0134" doi="10.1016/s0092-8674(02)00939-x" pmid="12372302" text="reg254-bib-0134"}}  (2002). Levin, M.
, 
Thorlin, T.
, 
Robinson, K.R.
, 
Nogi, T.
 & 
Mercola, M.
 (2002). Asymmetries in H+/K+‐ATPase and cell membrane potentials comprise a very early step in left−right patterning. Cell, 111, 77–89.
- {{cite key="reg254-bib-0135" doi="10.1159/000091915" pmid="16679764" text="reg254-bib-0135"}}  (2006). Levin, M.
, 
Buznikov, G.A.
 & 
Lauder, J.M.
 (2006). Of minds and embryos: left−right asymmetry and the serotonergic controls of pre‐neural morphogenesis. Dev Neurosci, 28, 171–185.
- {{cite key="reg254-bib-0136" doi="10.1039/c2pp05342j" pmid="22252510" text="reg254-bib-0136"}}  (2012). Li, W.‐h.
 & 
Zheng, G.
 (2012). Photoactivatable fluorophores and techniques for biological imaging applications. Photochem Photobiological Sci, 11, 460–471.
- {{cite key="reg254-bib-0137" doi="10.1242/dev.101915" pmid="24523458" text="reg254-bib-0137"}}  (2014). Lin, A.Y.T.
 & 
Pearson, B.J.
 (2014). Planarian yorkie/YAP functions to integrate adult stem cell proliferation, organ homeostasis and maintenance of axial patterning. Development, 141, 1197–1208.
- {{cite key="reg254-bib-0138" doi="10.1016/0092-8674(79)90060-6" pmid="498275" text="reg254-bib-0138"}}  (1979). Lo, C.W.
 & 
Gilula, N.B.
 (1979). Gap junctional communication in the post‐implantation mouse embryo. Cell, 18, 411–422.
- {{cite key="reg254-bib-0139" doi="10.1088/1478-3975/9/6/065002" pmid="23196890" text="reg254-bib-0139"}}  (2012). Lobikin, M.
, 
Chernet, B.
, 
Lobo, D.
 & 
Levin, M.
 (2012). Resting potential, oncogene‐induced tumorigenesis, and metastasis: the bioelectric basis of cancer in vivo. Phys Biol, 9, 065002.
- {{cite key="reg254-bib-0140" doi="10.1126/scisignal.aac6609" pmid="26443706" text="reg254-bib-0140"}}  (). Lobikin, M.
, 
Lobo, D.
, 
Blackiston, D.J.
, 
Martyniuk, C.J.
, 
Tkachenko, E.
 & 
Levin, M.
 (2015a). Serotonergic regulation of melanocyte conversion: a bioelectrically regulated network for stochastic all‐or‐none hyperpigmentation. Sci
- {{cite key="reg254-bib-0141" doi="10.1387/ijdb.150198ml" pmid="26198143" text="reg254-bib-0141"}}  (). Lobikin, M.
, 
Pare, J.F.
, 
Kaplan, D.L.
 & 
Levin, M.
 (2015b). Selective depolarization of transmembrane potential alters muscle patterning and muscle cell localization in Xenopus laevis embryos. Int J Dev Biol, 59, 303–311.
- {{cite key="reg254-bib-0142" doi="10.1371/journal.pcbi.1004295" pmid="26042810" text="reg254-bib-0142"}}  (2015). Lobo, D.
 & 
Levin, M.
 (2015). Inferring regulatory networks from experimental morphological phenotypes: a computational method reverse‐engineers planarian regeneration. PLoS Computational Biol, 11, e1004295.
- {{cite key="reg254-bib-0143" text="reg254-bib-0143"}}  (2011). Lobo, D.
, 
Vico, F.J.
 & 
Dassow, J.
 (2011). Graph grammars with string‐regulated rewriting. Theoretical Computer Sci, 412, 6101–6111.
- {{cite key="reg254-bib-0144" doi="10.1371/journal.pcbi.1002481" pmid="22570595" text="reg254-bib-0144"}}  (2012). Lobo, D.
, 
Beane, W.S.
, 
Levin, M.
 (2012). Modeling planarian regeneration: a primer for reverse‐engineering the worm. PLoS Computational Biol, 8:e1002481.
- {{cite key="reg254-bib-0145" doi="10.1093/bioinformatics/btt088" pmid="23426257" text="reg254-bib-0145"}}  (). Lobo, D.
, 
Malone, T.J.
 & 
Levin, M.
 (2013a). Planform: an application and database of graph‐encoded planarian regenerative experiments. Bioinformatics, 29, 1098–1100.
- {{cite key="reg254-bib-0146" doi="10.1242/bio.20123400" pmid="23429669" text="reg254-bib-0146"}}  (). Lobo, D.
, 
Malone, T.J.
 & 
Levin, M.
 (2013b). Towards a bioinformatics of patterning: a computational approach to understanding regulative morphogenesis. Biol Open, 2, 156–169.
- {{cite key="reg254-bib-0147" doi="10.1093/bioinformatics/btu582" pmid="25170026" text="reg254-bib-0147"}}  (). Lobo, D.
, 
Feldman, E.B.
, 
Shah, M.
, 
Malone, T.J.
 & 
Levin, M.
 (2014a). Limbform: a functional ontology‐based database of limb regeneration experiments. Bioinformatics, 30, 3598–3600.
- {{cite key="reg254-bib-0148" doi="10.1098/rsif.2013.0918" pmid="24402915" text="reg254-bib-0148"}}  (). Lobo, D.
, 
Solano, M.
, 
Bubenik, G.A.
 & 
Levin, M.
 (2014b). A linear‐encoding model explains the variability of the target morphology in regeneration. J Soc Interface, 11, 20130918.
- {{cite key="reg254-bib-0149" doi="10.1007/BF00337119" pmid="4881294" text="reg254-bib-0149"}}  (1967). MacRae, E.K.
 (1967). The fine structure of sensory receptor processes in the auricular epithelium of the planarian, Dugesia tigrina
. Zeitschrift für Zellforschung und mikroskopische Anatomie, 82, 479–494.
- {{cite key="reg254-bib-0150" doi="10.1007/s00018-010-0551-z" pmid="20960023" text="reg254-bib-0150"}}  (2011). Maeda, S.
 & 
Tsukihara, T.
 (2011). Structure of the gap junction channel and its implications for its biological functions. Cell Mol Life Sci, 68, 1115–1129.
- {{cite key="reg254-bib-0151" doi="10.1098/rsif.2014.1335" pmid="25652466" text="reg254-bib-0151"}}  (2015). Maisto, D.
, 
Donnarumma, F.
 & 
Pezzulo, G.
 (2015). Divide et impera: subgoaling reduces the complexity of probabilistic inference and problem solving. Journal of the royal society, interface / the royal society, 12:20141335.
- {{cite key="reg254-bib-0152" doi="10.1371/journal.pcbi.1000303" pmid="19282965" text="reg254-bib-0152"}}  (2009). Manu, 
Surkova, S.
, 
Spirov, A.V.
, 
Gursky, V.V.
, 
Janssens, H.
 & 
Kim, A.R.
 et al. (2009). Canalization of gene expression and domain shifts in the Drosophila blastoderm by dynamical attractors. PLoS Computational Biol, 5, e1000303.
- {{cite key="reg254-bib-0153" pmid="20342775" text="reg254-bib-0153"}}  (1947). Marsh, G.
 & 
Beams, H.W.
 (1947). Electrical control of growth polarity in regenerating Dugesia tigrina
. Fed Proc, 6, 163–164.
- {{cite key="reg254-bib-0154" doi="10.1002/jcp.1030390203" pmid="14946235" text="reg254-bib-0154"}}  (1952). Marsh, G.
 & 
Beams, H.W.
 (1952). Electrical control of morphogenesis in regenerating Dugesia tigrina
. I. Relation of axial polarity to field strength. J Cell Comp Physiol, 39, 191.
- {{cite key="reg254-bib-0155" doi="10.1016/j.ydbio.2010.01.018" pmid="20100474" text="reg254-bib-0155"}}  (2010). Martín‐Durán, J.M.
, 
Amaya, E.
 & 
Romero, R.
 (2010). Germ layer specification and axial patterning in the embryonic development of the freshwater planarian Schmidtea polychroa
. Dev Biol, 340, 145–158.
- {{cite key="reg254-bib-0156" doi="10.1016/j.ajhg.2014.12.011" pmid="25620207" text="reg254-bib-0156"}}  (2015). Masotti, A.
, 
Uva, P.
, 
Davis‐Keppen, L.
, 
Basel‐Vanagaite, L.
, 
Cohen, L.
 & 
Pisaneschi, E.
 et al. (2015). Keppen−lubinsky syndrome is caused by mutations in the inwardly rectifying K(+) channel encoded by KCNJ6. Am J Hum Genet, 96,
- {{cite key="reg254-bib-0157" doi="10.1152/physrev.00020.2004" pmid="15987799" text="reg254-bib-0157"}}  (2005). McCaig, C.D.
, 
Rajnicek, A.M.
, 
Song, B.
 & 
Zhao, M.
 (2005). Controlling cell behavior electrically: current views and future potential. Physiol Rev, 85, 943–978.
- {{cite key="reg254-bib-0158" text="reg254-bib-0158"}}  (1965). McConnell, J.V.
 (1965). A Manual of Psychological Experimentation on Planarians. The Worm Runner's Digest, Ann Arbor, MI, USA, p. 111.
- {{cite key="reg254-bib-0159" doi="10.1037/h0048028" pmid="13641455" text="reg254-bib-0159"}}  (1959). McConnell, J.V.
, 
Jacobson, A.L.
 & 
Kimble, D.P.
 (1959). The effects of regeneration upon retention of a conditioned response in the planarian. J Comp Physiol Psychol, 52, 1–5.
- {{cite key="reg254-bib-0160" text="reg254-bib-0160"}}  (1982). Meinhardt, H.
 (1982). Models of Biological Pattern Formation. Academic Press, Cambridge, MA, USA.
- {{cite key="reg254-bib-0161" doi="10.1101/cshperspect.a001362" pmid="20066097" text="reg254-bib-0161"}}  (2009). Meinhardt, H.
 (2009). Models for the generation and interpretation of gradients. Cold Spring Harbor Perspectives in Biology, 1 (4), a001362.
- {{cite key="reg254-bib-0162" doi="10.1002/1521-1878(200008)22:8<753::AID-BIES9>3.0.CO;2-Z" pmid="10918306" text="reg254-bib-0162"}}  (2000). Meinhardt, H.
 & 
Gierer, A.
 (2000). Pattern formation by local self‐activation and lateral inhibition. BioEssays, 22, 753–760.
- {{cite key="reg254-bib-0163" doi="10.1016/j.expneurol.2010.11.002" pmid="21092738" text="reg254-bib-0163"}}  (2011). Meng, X.
, 
Arocena, M.
, 
Penninger, J.
, 
Gage, F.H.
, 
Zhao, M.
 & 
Song, B.
 (2011). PI3K mediated electrotaxis of embryonic and adult neural progenitor cells in the presence of growth factors. Exp Neurol, 227, 210–217.
- {{cite key="reg254-bib-0164" doi="10.1016/j.ydbio.2007.08.019" pmid="17905225" text="reg254-bib-0164"}}  (2007). Molina, M.D.
, 
Saló, E.
 & 
Cebrià, F.
 (2007). The BMP pathway is essential for re‐specification and maintenance of the dorsoventral axis in regenerating and intact planarians. Dev Biol, 311, 79–94.
- {{cite key="reg254-bib-0165" doi="10.1371/journal.pone.0024953" pmid="21949803" text="reg254-bib-0165"}}  (2011). Mondia, J.P.
, 
Levin, M.
, 
Omenetto, F.G.
, 
Orendorff, R.D.
, 
Branch, M.R.
 & 
Adams, D.S.
 (2011). Long‐distance signals are required for morphogenesis of the regenerating Xenopus tadpole tail, as shown by femtosecond‐laser ablation. P
- {{cite key="reg254-bib-0166" doi="10.1371/journal.pone.0092594" pmid="24671205" text="reg254-bib-0166"}}  (2014). Monteiro, J.
, 
Aires, R.
, 
Becker, J.D.
, 
Jacinto, A.
, 
Certal, A.C.
 & 
Rodriguez‐Leon, J.
 (2014). V‐ATPase proton pumping activity is required for adult zebrafish appendage regeneration. PloS One, 9, e92594.
- {{cite key="reg254-bib-0167" doi="10.1387/ijdb.072335jm" pmid="18311712" text="reg254-bib-0167"}}  (2008). Moraczewski, J.
, 
Archacka, K.
, 
Brzoska, E.
, 
Ciemerych, M.A.
, 
Grabowska, I.
 & 
Janczyk‐Ilach, K.
 et al. (2008). From planarians to mammals―the many faces of regeneration. Int J Dev Biol, 52, 219–227.
- {{cite key="reg254-bib-0168" text="reg254-bib-0168"}}  (). Morgan, T.
 (1898). Experimental studies of the regeneration of Planaria maculata
. Develop Genes Evol, 7, 364–397.
- {{cite key="reg254-bib-0169" text="reg254-bib-0169"}}  (1901). Morgan, T.H.
 (1901). Regeneration in the egg, embryo, and adult. Am Naturalist, 35, 949–973.
- {{cite key="reg254-bib-0170" doi="10.1159/000129628" pmid="18453744" text="reg254-bib-0170"}}  (2008). Morokuma, J.
, 
Blackiston, D.
 & 
Levin, M.
 (2008). KCNQ1 and KCNE1 K+ channel components are involved in early left−right patterning in Xenopus laevis embryos. Cellular Physiology and Biochemistry, 21, 357–372.
- {{cite key="reg254-bib-0171" doi="10.1038/nature03650" pmid="15902207" text="reg254-bib-0171"}}  (2005). Murata, Y.
, 
Iwasaki, H.
, 
Sasaki, M.
, 
Inaba, K.
 & 
Okamura, Y.
 (2005). Phosphoinositide phosphatase activity coupled to an intrinsic voltage sensor. Nature, 435, 1239–1243.
- {{cite key="reg254-bib-0172" text="reg254-bib-0172"}}  (2014). Mustard, J.
 & 
Levin, M.
 (2014). Bioelectrical mechanisms for programming growth and form: taming physiological networks for soft body robotics. Soft Robotics, 1, 169–191.
- {{cite key="reg254-bib-0173" doi="10.1113/jphysiol.2006.113340" pmid="16793900" text="reg254-bib-0173"}}  (2006). Nakanishi, S.
 & 
Okazawa, M.
 (2006). Membrane potential‐regulated Ca2+ signalling in development and maturation of mammalian cerebellar granule cells. J Physiol, 575, 389–395.
- {{cite key="reg254-bib-0174" doi="10.1038/nrg759" pmid="11972158" text="reg254-bib-0174"}}  (2002). Newmark, P.A.
 & 
Alvarado, A.S.
 (2002). Not your father's planarian: a classic model enters the era of functional genomics. Nat Rev Genet, 3, 210–219.
- {{cite key="reg254-bib-0175" text="reg254-bib-0175"}}  (2008). Nicolas, C.
, 
Abramson, C.
 & 
Levin, M.
 (2008). Analysis of behavior in the planarian model In: Planaria: A Model for Drug Action and Abuse (eds
Raffa R. & Rawls S.). RG Landes Co, Austin, TX, USA, pp. 83–94.
- {{cite key="reg254-bib-0176" doi="10.1038/nn.2130" pmid="18536712" text="reg254-bib-0176"}}  (2008). Nishiyama, M.
, 
von Schimmelmann, M.J.
, 
Togashi, K.
, 
Findley, W.M.
 & 
Hong, K.
 (2008). Membrane potential shifts caused by diffusible guidance signals direct growth‐cone turning. Nat Neurosci, 11, 762–771.
- {{cite key="reg254-bib-0177" doi="10.1002/mrd.22049" pmid="22565827" text="reg254-bib-0177"}}  (2012). Nodono, H.
 & 
Matsumoto, M.
 (2012). Reproductive mode and ovarian morphology regulation in chimeric planarians composed of asexual and sexual neoblasts. Mol Reprod Dev, 79, 451–460.
- {{cite key="reg254-bib-0178" doi="10.1016/j.ydbio.2005.09.002" pmid="16243308" text="reg254-bib-0178"}}  (2005). Nogi, T.
 & 
Levin, M.
 (2005). Characterization of innexin gene expression and functional roles of gap‐junctional communication in planarian regeneration. Dev Biol, 287, 314–335.
- {{cite key="reg254-bib-0179" doi="10.1080/1357650054200001440" pmid="16028337" text="reg254-bib-0179"}}  (2005). Nogi, T.
, 
Yuan, Y.E.
, 
Sorocco, D.
, 
Perez‐Tomas, R.
 & 
Levin, M.
 (2005). Eye regeneration assay reveals an invariant functional left−right asymmetry in the early bilaterian, Dugesia japonica
. Laterality, 10, 193–205.
- {{cite key="reg254-bib-0180" doi="10.1371/journal.pntd.0000464" pmid="19554083" text="reg254-bib-0180"}}  (2009). Nogi, T.
, 
Zhang, D.
, 
Chan, J.D.
 & 
Marchant, J.S.
 (2009). A novel biological activity of praziquantel requiring voltage‐operated Ca2+ channel Œ≤ subunits: subversion of flatworm regenerative polarity. PLoS Negl Trop Dis, 3, e464.
- {{cite key="reg254-bib-0181" doi="10.1002/bies.950050616" pmid="2436612" text="reg254-bib-0181"}}  (1986). Nuccitelli, R.
, 
Robinson, K.
 & 
Jaffe, L.
 (1986). On electrical currents in development. Bioessays, 5, 292–294.
- {{cite key="reg254-bib-0182" doi="10.1152/physiol.00035.2010" pmid="21357898" text="reg254-bib-0182"}}  (2011). Okamura, Y.
 & 
Dixon, J.E.
 (2011). Voltage‐sensing phosphatase: its molecular relationship with PTEN. Physiology (Bethesda), 26, 6–13.
- {{cite key="reg254-bib-0183" doi="10.1016/j.neuropharm.2013.02.020" pmid="23499663" text="reg254-bib-0183"}}  (2013). Orellana, J.A.
, 
Martinez, A.D.
 & 
Retamal, M.A.
 (2013). Gap junction channels and hemichannels in the CNS: regulation by signaling molecules. Neuropharmacology, 75, 567–582.
- {{cite key="reg254-bib-0184" doi="10.1111/j.1440-169X.2007.00931.x" pmid="17501910" text="reg254-bib-0184"}}  (2007). Orii, H.
 & 
Watanabe, K.
 (2007). Bone morphogenetic protein is required for dorso‐ventral patterning in the planarian Dugesia japonica
. Develop Growth Differ, 49, 345–349.
- {{cite key="reg254-bib-0185" doi="10.1016/j.semcdb.2009.04.005" pmid="19427247" text="reg254-bib-0185"}}  (2009). Oviedo, N.J.
 & 
Beane, W.S.
 (2009). Regeneration: the origin of cancer or a possible cure?
Semin Cell Dev Biol, 20, 557–564.
- {{cite key="reg254-bib-0186" doi="10.1242/dev.006635" pmid="17670787" text="reg254-bib-0186"}}  (2007). Oviedo, N.
 & 
Levin, M.
 (2007). smedinx‐11 is a planarian stem cell gap junction gene required for regeneration and homeostasis. Development, 134, 3121–3131.
- {{cite key="reg254-bib-0187" doi="10.1002/dvdy.10228" pmid="12557210" text="reg254-bib-0187"}}  (2003). Oviedo, N.J.
, 
Newmark, P.A.
 & 
Sánchez Alvarado, A.
 (2003). Allometric scaling and proportion regulation in the freshwater planarian Schmidtea mediterranea
. Dev Dyn, 226, 326–333.
- {{cite key="reg254-bib-0188" doi="10.1242/dmm.000117" pmid="19048075" text="reg254-bib-0188"}}  (2008). Oviedo, N.J.
, 
Pearson, B.J.
, 
Levin, M.
 & 
Alvarado, A.S.
 (2008). Planarian PTEN homologs regulate stem cells and regeneration through TOR signaling. Disease models & mechanisms, 1, 131–143.
- {{cite key="reg254-bib-0189" doi="10.1016/j.ydbio.2009.12.012" pmid="20026026" text="reg254-bib-0189"}}  (2010). Oviedo, N.J.
, 
Morokuma, J.
, 
Walentek, P.
, 
Kema, I.P.
, 
Gu, M.B.
 & 
Ahn, J.M.
 et al. (2010). Long‐range neural and gap junction protein‐mediated cues control polarity during planarian regeneration. Dev Biol, 339, 188–199.
- {{cite key="reg254-bib-0190" doi="10.1007/s00018-014-1632-1" pmid="24788043" text="reg254-bib-0190"}}  (2014). Ozkucur, N.
, 
Song, B.
, 
Bola, S.
, 
Zhang, L.
, 
Reid, B.
 & 
Fu, G.
 et al. (2014). NHE3 phosphorylation via PKCeta marks the polarity and orientation of directionally migrating cells. Cellular and molecular life sciences : CMLS, 71, 46
- {{cite key="reg254-bib-0191" text="reg254-bib-0191"}}  (2014). Pagán, O.R.
 (2014). The First Brain: The Neuroscience of Planarians, Oxford University Press, New York, USA.
- {{cite key="reg254-bib-0192" doi="10.1242/dev.073759" pmid="22159581" text="reg254-bib-0192"}}  (2012). Pai, V.P.
, 
Aw, S.
, 
Shomrat, T.
, 
Lemire, J.M.
 & 
Levin, M.
 (2012). Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis
. Development, 139, 313–323.
- {{cite key="reg254-bib-0193" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="reg254-bib-0193"}}  (). Pai, V.P.
, 
Lemire, J.M.
, 
Pare, J.F.
, 
Lin, G.
, 
Chen, Y.
 & 
Levin, M.
 (2015a). Endogenous gradients of resting potential instructively pattern embryonic neural tissue via notch signaling and regulation of proliferation. J Neurosci,
- {{cite key="reg254-bib-0194" doi="10.1002/reg2.48" pmid="27499876" text="reg254-bib-0194"}}  (). Pai, V.P.
, 
Martyniuk, C.J.
, 
Echeverri, K.
, 
Sundelacruz, S.
, 
Kaplan, D.L.
 & 
Levin, M.
 (2015b). Genome‐wide analysis reveals conserved transcriptional responses downstream of resting potential change in Xenopus embryos, axolotl reg
- {{cite key="reg254-bib-0195" doi="10.1073/pnas.0901923106" pmid="19706392" text="reg254-bib-0195"}}  (2009). Palacios‐Prado, N.
 & 
Bukauskas, F.F.
 (2009). Heterotypic gap junction channels as voltage‐sensitive valves for intercellular signaling. Proc Natl Acad Sci USA, 106, 14855–14860.
- {{cite key="reg254-bib-0196" doi="10.1016/j.bbamem.2011.09.001" pmid="21930112" text="reg254-bib-0196"}}  (2012). Palacios‐Prado, N.
 & 
Bukauskas, F.F.
 (2012). Modulation of metabolic communication through gap junction channels by transjunctional voltage; synergistic and antagonistic effects of gating and ionophoresis. Biochimica et Biophysica Acta (
- {{cite key="reg254-bib-0197" doi="10.1016/j.ydbio.2009.09.015" pmid="19766622" text="reg254-bib-0197"}}  (2010). Pellettieri, J.
, 
Fitzgerald, P.
, 
Watanabe, S.
, 
Mancuso, J.
, 
Green, D.R.
 & 
Sánchez Alvarado, A.
 (2010). Cell death and tissue remodeling in planarian regeneration. Dev Biol, 338, 76–85.
- {{cite key="reg254-bib-0198" doi="10.1371/journal.pgen.1004080" pmid="24453984" text="reg254-bib-0198"}}  (2014). Perathoner, S.
, 
Daane, J.M.
, 
Henrion, U.
, 
Seebohm, G.
, 
Higdon, C.W.
 & 
Johnson, S.L.
 et al. (2014). Bioelectric signaling regulates size in zebrafish fins. PLoS Genet, 10, e1004080.
- {{cite key="reg254-bib-0199" doi="10.1016/j.bbamem.2012.05.026" pmid="22659675" text="reg254-bib-0199"}}  (2013). Pereda, A.E.
, 
Curti, S.
, 
Hoge, G.
, 
Cachope, R.
, 
Flores, C.E.
 & 
Rash, J.E.
 (2013). Gap junction‐mediated electrical transmission: regulatory mechanisms and plasticity. Biochim Biophys Acta, 1828, 134–146.
- {{cite key="reg254-bib-0200" doi="10.1371/journal.pcbi.0020051" pmid="16710449" text="reg254-bib-0200"}}  (2006). Perkins, T.J.
, 
Jaeger, J.
, 
Reinitz, J.
 & 
Glass, L.
 (2006). Reverse engineering the gap gene network of Drosophila melanogaster
. PLoS Computational Biology, 2, 417–428.
- {{cite key="reg254-bib-0201" doi="10.1126/science.1149943" pmid="18063755" text="reg254-bib-0201"}}  (2008). Petersen, C.P.
 & 
Reddien, P.W.
 (2008). Smed‐βcatenin‐1 is required for anteroposterior blastema polarity in planarian regeneration. Science, 319, 327–330.
- {{cite key="reg254-bib-0202" doi="10.1073/pnas.0906823106" pmid="19805089" text="reg254-bib-0202"}}  (2009). Petersen, C.P.
 & 
Reddien, P.W.
 (2009). A wound‐induced Wnt expression program controls planarian regeneration polarity. Proc Natl Acad Sci USA, 106, 17061–17066.
- {{cite key="reg254-bib-0203" doi="10.1126/science.1202143" pmid="21566195" text="reg254-bib-0203"}}  (2011). Petersen, C.P.
 & 
Reddien, P.W.
 (2011). Polarized notum activation at wounds inhibits Wnt function to promote planarian head regeneration. Science, 332, 852–855.
- {{cite key="reg254-bib-0204" doi="10.1039/c5ib00221d" pmid="26571046" text="reg254-bib-0204"}}  (2015). Pezzulo, G.
 & 
Levin, M.
 (2015). Re‐membering the body: applications of computational neuroscience to the top‐down control of regeneration of limbs and other complex organs. Integr Biol, (Camb).
- {{cite key="reg254-bib-0205" doi="10.1016/j.bbamem.2004.10.004" pmid="15921654" text="reg254-bib-0205"}}  (2005). Phelan, P.
 (2005). Innexins: members of an evolutionarily conserved family of gap‐junction proteins. Biochimica et Biophysica Acta (BBA) ‐ Biomembranes, 1711, 225–245.
- {{cite key="reg254-bib-0206" doi="10.1016/s0168-9525(98)01547-9" pmid="9769729" text="reg254-bib-0206"}}  (1998). Phelan, P.
, 
Bacon, J.P.
, 
Davies, J.A.
, 
Stebbings, L.A.
, 
Todman, M.G.
 & 
Avery, L.
 et al. (1998). Innexins: a family of invertebrate gap‐junction proteins. Trends in genetics: TIG, 14, 348–349.
- {{cite key="reg254-bib-0207" doi="10.1155/2015/392476" pmid="26180588" text="reg254-bib-0207"}}  (2015). Pirotte, N.
, 
Stevens, A.‐S.
, 
Fraguas, S.
, 
Plusquin, M.
, 
Van Roten, A.
 & 
Van Belleghem, F.
 et al. (2015). Reactive oxygen species in planarian regeneration: an upstream necessity for correct patterning and brain formation. Oxidati
- {{cite key="reg254-bib-0208" pmid="3076065" text="reg254-bib-0208"}}  (1988). Pitts, J.D.
, 
Finbow, M.E.
 & 
Kam, E.
 (1988). Junctional communication and cellular differentiation. Br J Cancer Suppl, 9, 52–57.
- {{cite key="reg254-bib-0209" doi="10.1038/nature15709" pmid="26503040" text="reg254-bib-0209"}}  (2015). Prindle, A.
, 
Liu, J.
, 
Asally, M.
, 
Ly, S.
, 
Garcia‐Ojalvo, J.
 & 
Suel, G.M.
 (2015). Ion channels enable electrical communication in bacterial communities. Nature, 527, 59–63.
- {{cite key="reg254-bib-0210" text="reg254-bib-0210"}}  (2011). Pullar, C.E.
 (2011). The Physiology of Bioelectricity in Development, Tissue Regeneration, and Cancer. CRC Press, Boca Raton, FL, USA.
- {{cite key="reg254-bib-0211" doi="10.1016/j.chembiol.2013.11.005" pmid="24333002" text="reg254-bib-0211"}}  (2013). Rea, A.C.
, 
Vandenberg, L.N.
, 
Ball, R.E.
, 
Snouffer, A.A.
, 
Hudson, A.G.
 & 
Zhu, Y.
 et al. (2013). Light‐activated serotonin for exploring its action in biological systems. Chem Biol, 20, 1536–1546.
- {{cite key="reg254-bib-0212" doi="10.1242/dev.080499" pmid="23404104" text="reg254-bib-0212"}}  (2013). Reddien, P.W.
 (2013). Specialized progenitors and regeneration. Development, 140, 951–957.
- {{cite key="reg254-bib-0213" doi="10.1242/dev.007138" pmid="17942485" text="reg254-bib-0213"}}  (2007). Reddien, P.W.
, 
Bermange, A.L.
, 
Kicza, A.M.
 & 
Alvarado, A.S.
 (2007). BMP signaling regulates the dorsal planarian midline and is needed for asymmetric regeneration. Development, 134, 4043–4051.
- {{cite key="reg254-bib-0214" doi="10.4161/cib.4.5.16182" pmid="22046453" text="reg254-bib-0214"}}  (2011). Reid, B.
 & 
Zhao, M.
 (2011). Ion‐selective self‐referencing probes for measuring specific ion flux. Communicative Integrative Biol, 4, 524–527.
- {{cite key="reg254-bib-0215" doi="10.4161/cib.4.4.15545" pmid="21966572" text="reg254-bib-0215"}}  (2011). Reid, B.
, 
Vieira, A.C.
, 
Cao, L.
, 
Mannis, M.J.
, 
Schwab, I.R.
 & 
Zhao, M.
 (2011). Specific ion fluxes generate cornea wound electric currents. Communicative Integrative Biol, 4, 462–465.
- {{cite key="reg254-bib-0216" doi="10.1002/jez.1402710106" pmid="7852948" text="reg254-bib-0216"}}  (1995). Reinitz, J.
, 
Mjolsness, E.
 & 
Sharp, D.H.
 (1995). Model for cooperative control of positional information in drosophila by bicoid and maternal hunchback. J Exp Zoo, 271, 47–56.
- {{cite key="reg254-bib-0217" doi="10.1002/(SICI)1520-6408(1998)23:1<11::AID-DVG2>3.0.CO;2-9" pmid="9706690" text="reg254-bib-0217"}}  (1998). Reinitz, J.
, 
Kosman, D.
, 
Vanario‐Alonso, C.E.
 & 
Sharp, D.H.
 (1998). Stripe forming architecture of the gap gene system. Dev Genet, 23, 11–27.
- {{cite key="reg254-bib-0218" doi="10.1017/S0031182005008565" pmid="16569290" text="reg254-bib-0218"}}  (2005). Ribeiro, P.
, 
El‐Shehabi, F.
 & 
Patocka, N.
 (2005). Classical transmitters and their receptors in flatworms. Parasitology, 131, S19‐S40.
- {{cite key="reg254-bib-0219" doi="10.1007/s00427-012-0426-4" pmid="23138344" text="reg254-bib-0219"}}  (2013). Rink, J.
 (2013). Stem cell systems and regeneration in planaria. Dev Genes Evol, 223, 67–84.
- {{cite key="reg254-bib-0220" doi="10.1126/science.1178712" pmid="19933103" text="reg254-bib-0220"}}  (2009). Rink, J.C.
, 
Gurley, K.A.
, 
Elliott, S.A.
 & 
Sánchez Alvarado, A.
 (2009). Planarian Hh signaling regulates regeneration polarity and links Hh pathway evolution to cilia. Science, 326, 1406–1410.
- {{cite key="reg254-bib-0221" doi="10.1016/B978-0-12-391498-9.00004-8" pmid="24512706" text="reg254-bib-0221"}}  (2014). Robb, S.M.
 & 
Sanchez Alvarado, A.
 (2014). Histone modifications and regeneration in the planarian Schmidtea mediterranea
. Current topics in Dev Biol, 108, 71–93.
- {{cite key="reg254-bib-0222" doi="10.1016/j.gde.2015.01.009" pmid="25703843" text="reg254-bib-0222"}}  (2015). Roberts‐Galbraith, R.H.
 & 
Newmark, P.A.
 (2015). On the organ trail: insights into organ regeneration in the planarian. Current Opinion in Genetics & Development, 32, 37–46.
- {{cite key="reg254-bib-0223" text="reg254-bib-0223"}}  (1996). Robinson, K.R.
 & 
Messerli, M.A.
 (1996). Electric embryos: the embryonic epithelium as a generator of developmental information In: Nerve Growth and Guidance (ed. McCaig C.D.). Portland Press, London, UK, pp. 131–150.
- {{cite key="reg254-bib-0224" doi="10.1111/j.1460-9568.1996.tb01312.x" pmid="8921259" text="reg254-bib-0224"}}  (1996). Rorig, B.
 & 
Sutor, B.
 (1996). Serotonin regulates gap junction coupling in the developing rat somatosensory cortex. Eur J Neurosci, 8, 1685–1695.
- {{cite key="reg254-bib-0225" doi="10.1007/s00018-007-7426-y" pmid="18030424" text="reg254-bib-0225"}}  (2008). Rossi, L.
, 
Salvetti, A.
, 
Batistoni, R.
, 
Deri, P.
 & 
Gremigni, V.
 (2008). Planarians, a tale of stem cells. Cell Mol Life Sci, 65, 16–23.
- {{cite key="reg254-bib-0226" doi="10.1101/cshperspect.a008797" pmid="22855725" text="reg254-bib-0226"}}  (2012). Ryoo, H.D.
 & 
Bergmann, A.
 (2012). The role of apoptosis‐induced proliferation for regeneration and cancer. Cold Spring Harbor perspectives in biology, 4, a008797‐a008797.
- {{cite key="reg254-bib-0227" doi="10.1016/j.crvi.2007.05.005" pmid="17631444" text="reg254-bib-0227"}}  (2007). Sanchez Alvarado, A.
 (2007). Stem cells and the planarian Schmidtea mediterranea
. Comptes rendus biologies, 330, 498–503.
- {{cite key="reg254-bib-0228" text="reg254-bib-0228"}}  (1929). Santos, F.V.
 (1929). Studies on transplantation in Planaria. Biol Bull, 57, 188–197.
- {{cite key="reg254-bib-0229" doi="10.1017/s031716710003537x" pmid="4084864" text="reg254-bib-0229"}}  (1985). Sarnat, H.B.
 & 
Netsky, M.G.
 (1985). The brain of the planarian as the ancestor of the human brain. Can J Neurol Sci, 12, 296–302.
- {{cite key="reg254-bib-0230" doi="10.1017/S1740925X08000069" pmid="18634611" text="reg254-bib-0230"}}  (2007). Scemes, E.
, 
Suadicani, S.O.
, 
Dahl, G.
 & 
Spray, D.C.
 (2007). Connexin and pannexin mediated cell−cell communication. Neuron Glia Biol, 3, 199–208.
- {{cite key="reg254-bib-0231" doi="10.1016/j.ydbio.2015.08.014" pmid="26282894" text="reg254-bib-0231"}}  (2015). Schatzberg, D.
, 
Lawton, M.
, 
Hadyniak, S.E.
, 
Ross, E.J.
, 
Carney, T.
 & 
Beane, W.S.
 et al. (2015). H+/K+ ATPase activity is required for biomineralization in sea urchin embryos. Dev Biol, 406, 259–270.
- {{cite key="reg254-bib-0232" doi="10.1016/j.pbiomolbio.2010.12.007" pmid="21187110" text="reg254-bib-0232"}}  (2011). Schiffmann, Y.
 (2011). Turing−Child field underlies spatial periodicity in Drosophila and planarians. Progress in biophysics and molecular biology, 105, 258–269.
- {{cite key="reg254-bib-0233" doi="10.1126/science.1165893" pmid="19342586" text="reg254-bib-0233"}}  (2009). Schmidt, M.
 & 
Lipson, H.
 (2009). Distilling free‐form natural laws from experimental data. Science, 324, 81–85.
- {{cite key="reg254-bib-0234" doi="10.1016/j.stemcr.2014.06.001" pmid="25254346" text="reg254-bib-0234"}}  (2014). Scimone, M L.
, 
Kravarik, Kellie M.
, 
Lapan, Sylvain W.
 & 
Reddien, Peter W.
 (2014). Neoblast specialization in regeneration of the planarian Schmidtea mediterranea
. Stem Cell Rep, 3, 339–352.
- {{cite key="reg254-bib-0235" doi="10.1038/jid.2014.502" pmid="25431847" text="reg254-bib-0235"}}  (2015). Sebastian, A.
, 
Iqbal, S.A.
, 
Colthurst, J.
, 
Volk, S.W.
 & 
Bayat, A.
 (2015). Electrical stimulation enhances epidermal proliferation in human cutaneous wounds by modulating p53‐SIVA1 interaction. The Journal of investigative dermatolo
- {{cite key="reg254-bib-0236" text="reg254-bib-0236"}}  (1965). Seilern‐Aspang, F.
 & 
Kratochwil, K.
 (1965). Relation between regeneration and tumor growth. In Proceedings of the Regeneration in Animals and Related Problems. (eds Kiortsis, V. & Trampusch, H.A.L.)
North‐Holland, Amsterdam, Holland, p.
- {{cite key="reg254-bib-0237" doi="10.1074/jbc.M011264200" pmid="11278873" text="reg254-bib-0237"}}  (2001). Shan, Q.
, 
Haddrill, J.L.
 & 
Lynch, J.W.
 (2001). Ivermectin, an unconventional agonist of the glycine receptor chloride channel. J Biol Chemi, 276, 12556–12564.
- {{cite key="reg254-bib-0238" pmid="20429372" text="reg254-bib-0238"}}  (2010). Sheiman, I.M.
, 
Kreshchenko, N.D.
 & 
Netreba, M.V.
 (2010). Regeneration processes in various species of planarians. Russ J Dev Biol, 41, 88–93.
- {{cite key="reg254-bib-0239" doi="10.1152/ajpcell.00266.2006" pmid="16822945" text="reg254-bib-0239"}}  (2006). Shibata, T.
, 
Hibino, H.
, 
Doi, K.
, 
Suzuki, T.
, 
Hisa, Y.
 & 
Kurachi, Y.
 (2006). Gastric type H+,K+‐ATPase in the cochlear lateral wall is critically involved in formation of the endocochlear potential. American Journal of Physiology
- {{cite key="reg254-bib-0240" doi="10.1242/jeb.087809" pmid="23821717" text="reg254-bib-0240"}}  (2013). Shomrat, T.
 & 
Levin, M.
 (2013). An automated training paradigm reveals long‐term memory in planarians and its persistence through head regeneration. J Exp Biol, 216, 3799–3810.
- {{cite key="reg254-bib-0241" doi="10.1155/2012/167265" pmid="23024658" text="reg254-bib-0241"}}  (2012). Simanov, D.
, 
Mellaart‐Straver, I.
, 
Sormacheva, I.
 & 
Berezikov, E.
 (2012). The flatworm Macrostomum lignano is a powerful model organism for ion channel and stem cell research. Stem Cells Int, 2012, doi: 10.1155/2012/167265.
- {{cite key="reg254-bib-0242" doi="10.1186/1471-2105-11-59" pmid="20105328" text="reg254-bib-0242"}}  (2010). Sirbu, A.
, 
Ruskin, H.
 & 
Crane, M.
 (2010). Comparison of evolutionary algorithms in gene regulatory network model inference. Bmc Bioinformatics, 11, 59.
- {{cite key="reg254-bib-0243" text="reg254-bib-0243"}}  (1931). Sivickis, P.B.
 (1931). A quantitative study of regeneration along the main axis of the triclad body. Arch Zool Ital, 16, 430–449.
- {{cite key="reg254-bib-0244" doi="10.1016/0022-5193(80)90092-2" pmid="7401653" text="reg254-bib-0244"}}  (1980). Slack, J.M.W.
 (1980). A serial threshold theory of regeneration. J Theoretical Biol, 82, 105–140.
- {{cite key="reg254-bib-0245" doi="10.1152/ajpcell.2001.280.1.C1" pmid="11121371" text="reg254-bib-0245"}}  (2001). Smith, P.J.
 & 
Trimarchi, J.
 (2001). Noninvasive measurement of hydrogen and potassium ion flux from single cells and epithelial structures. Am J Physiol Cell Physiol, 280, C1‐11.
- {{cite key="reg254-bib-0246" pmid="11291841" text="reg254-bib-0246"}}  (2001). Spemann, H.
 & 
Mangold, H.
 (2001). Induction of embryonic primordia by implantation of organizers from a different species (Reprinted from Archiv Mikroskopische Anatomie Entwicklungsmechanik, vol 100, pp. 599–638, 1924). Int J Dev Biol, 4
- {{cite key="reg254-bib-0247" doi="10.1002/bies.20656" pmid="17935197" text="reg254-bib-0247"}}  (2007). Stewart, S.
, 
Rojas‐Munoz, A.
 & 
Izpisua Belmonte, J.C.
 (2007). Bioelectricity and epimorphic regeneration. BioEssays, 29, 1133–1137.
- {{cite key="reg254-bib-0248" doi="10.1016/s0025-5564(96)00186-1" pmid="9125858" text="reg254-bib-0248"}}  (1997). Stone, J.R.
 (1997). The spirit of D'Arcy Thompson dwells in empirical morphospace. Math Biosci, 142, 13–30.
- {{cite key="reg254-bib-0249" doi="10.1016/j.cub.2013.02.026" pmid="23541726" text="reg254-bib-0249"}}  (2013). Sun, Y.
, 
Do, H.
, 
Gao, J.
, 
Zhao, R.
, 
Zhao, M.
 & 
Mogilner, A.
 (2013). Keratocyte fragments and cells utilize competing pathways to move in opposite directions in an electric field. Current biology : CB, 23, 569–574.
- {{cite key="reg254-bib-0250" doi="10.1371/journal.pone.0003737" pmid="19011685" text="reg254-bib-0250"}}  (2008). Sundelacruz, S.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2008). Membrane potential controls adipogenic and osteogenic differentiation of mesenchymal stem cells. PLoS One, 3, e3737.
- {{cite key="reg254-bib-0251" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="reg254-bib-0251"}}  (2009). Sundelacruz, S.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2009). Role of membrane potential in the regulation of cell proliferation and differentiation. Stem Cell Rev Rep, 5, 231–246.
- {{cite key="reg254-bib-0252" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="reg254-bib-0252"}}  (1908). Sundelacruz, S.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2013a). Depolarization alters phenotype, maintains plasticity of predifferentiated mesenchymal stem cells. Tissue engineering. Part A, 19, 1889–1908.
- {{cite key="reg254-bib-0253" doi="10.1016/j.biomaterials.2013.05.040" pmid="23764116" text="reg254-bib-0253"}}  (). Sundelacruz, S.
, 
Li, C.
, 
Choi, Y.J.
, 
Levin, M.
 & 
Kaplan, D.L.
 (2013b). Bioelectric modulation of wound healing in a 3D in vitro model of tissue‐engineered bone. Biomaterials, 34, 6695–6705.
- {{cite key="reg254-bib-0254" doi="10.1242/dev.060764" pmid="21610023" text="reg254-bib-0254"}}  (2011). Tasaki, J.
, 
Shibata, N.
, 
Nishimura, O.
, 
Itomi, K.
, 
Tabata, Y.
 & 
Son, F.
 et al. (2011). ERK signaling controls blastema cell differentiation during planarian regeneration. Development, 138, 2417–2427.
- {{cite key="reg254-bib-0255" doi="10.1242/dev.115139" pmid="26062938" text="reg254-bib-0255"}}  (2015). Tejada‐Romero, B.
, 
Carter, J.‐M.
, 
Mihaylova, Y.
, 
Neumann, B.
 & 
Aboobaker, A.A.
 (2015). JNK signalling is necessary for a Wnt‐ and stem cell‐dependent regeneration programme. Development, 142, 2413–2424.
- {{cite key="reg254-bib-0256" doi="10.1037/h0041147" pmid="14354075" text="reg254-bib-0256"}}  (1955). Thompson, R.
 & 
McConnell, J.
 (1955). Classical conditioning in the planarian, Dugesia dorotocephala
. Journal of comparative and physiological psychology, 48, 65.
- {{cite key="reg254-bib-0257" doi="10.1016/j.neuron.2014.01.003" pmid="24559673" text="reg254-bib-0257"}}  (2014). Tochitsky, I.
, 
Polosukhina, A.
, 
Degtyar, V.E.
, 
Gallerani, N.
, 
Smith, C.M.
 & 
Friedman, A.
 et al. (2014). Restoring visual function to blind mice with a photoswitch that exploits electrophysiological remodeling of retinal ganglion
- {{cite key="reg254-bib-0258" doi="10.1007/s10441-015-9249-9" pmid="25822060" text="reg254-bib-0258"}}  (2015). Tosenberger, A.
, 
Bessonov, N.
, 
Levin, M.
, 
Reinberg, N.
, 
Volpert, V.
 & 
Morozova, N.
 (2015). A Conceptual Model of Morphogenesis and Regeneration. Acta Biotheoretica, 63, 283–294.
- {{cite key="reg254-bib-0259" doi="10.1002/ar.22495" pmid="22933452" text="reg254-bib-0259"}}  (). Tseng, A.S.
 & 
Levin, M.
 (2012a). Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration. Anatomical Record, 295, 1541–1551.
- {{cite key="reg254-bib-0260" doi="10.1016/j.ydbio.2006.10.048" pmid="17150209" text="reg254-bib-0260"}}  (2007). Tseng, A.S.
, 
Adams, D.S.
, 
Qiu, D.
, 
Koustubhan, P.
 & 
Levin, M.
 (2007). Apoptosis is required during early stages of tail regeneration in Xenopus laevis
. Dev Biol, 301, 62–69.
- {{cite key="reg254-bib-0261" doi="10.1523/JNEUROSCI.3315-10.2010" pmid="20881138" text="reg254-bib-0261"}}  (2010). Tseng, A.S.
, 
Beane, W.S.
, 
Lemire, J.M.
, 
Masi, A.
 & 
Levin, M.
 (2010). Induction of vertebrate regeneration by a transient sodium current. J Neurosci, 30, 13192–13200.
- {{cite key="reg254-bib-0262" doi="10.1016/s0014-2999(01)01489-3" pmid="11755132" text="reg254-bib-0262"}}  (2001). Tsuda, T.
, 
Ohmori, Y.
, 
Muramatsu, H.
, 
Hosaka, Y.
, 
Takiguchi, K.
 & 
Saitoh, F.
 et al. (2001). Inhibitory effect of M50054, a novel inhibitor of apoptosis, on anti‐Fas‐antibody‐induced hepatitis and chemotherapy‐induced alopecia. Eu
- {{cite key="reg254-bib-0263" doi="10.1098/rstb.2014.0218" pmid="25750229" text="reg254-bib-0263"}}  (1952). Turing, A.M.
 (1952). The chemical basis of morphogenesis. Philosophical Transactions of the Royal Society of London. Series B, Biological Sciences, 237, 37–72.
- {{cite key="reg254-bib-0264" text="reg254-bib-0264"}}  (2014). Umesono, Y.
 (2014). Determination of stem cell fate in planarian regeneration. In New Principles in Developmental Processes (eds. Kondoh, H. & Kuroiwa, A.). Springer, Tokyo, Japan, pp. 71–83.
- {{cite key="reg254-bib-0265" doi="10.1002/cne.10429" pmid="12442316" text="reg254-bib-0265"}}  (2002). Umino, Y.
 & 
Saito, T.
 (2002). Spatial and temporal patterns of distribution of the gap junctional protein connexin43 during retinal regeneration of adult newt. Journal of Comparative Neurology, 454, 255–262.
- {{cite key="reg254-bib-0266" doi="10.1002/dvdy.22685" pmid="21761475" text="reg254-bib-0266"}}  (2011). Vandenberg, L.N.
, 
Morrie, R.D.
 & 
Adams, D.S.
 (2011). V‐ATPase‐dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis. Dev Dyn, 240, 1889–1904.
- {{cite key="reg254-bib-0267" doi="10.1371/journal.pone.0139284" pmid="26402555" text="reg254-bib-0267"}}  (2015). Villanueva, S.
, 
Burgos, J.
, 
Lopez‐Cayuqueo, K.I.
, 
Lai, K.M.
, 
Valenzuela, D.M.
 & 
Cid, L.P.
 et al. (2015). Cleft Palate, Moderate Lung Developmental Retardation and Early Postnatal Lethality in Mice Deficient in the Kir7.1 Inwardly
- {{cite key="reg254-bib-0268" pmid="7911023" text="reg254-bib-0268"}}  (1993). Villar, D.
 & 
Schaeffer, D.J.
 (1993). Morphogenetic action of neurotransmitters on regenerating planarians―a review. Biomed Environ Sci, 6, 327–347.
- {{cite key="reg254-bib-0269" doi="10.1101/gad.1951010" pmid="20844018" text="reg254-bib-0269"}}  (2010). Wang, Y.
, 
Stary, J.M.
, 
Wilhelm, J.E.
 & 
Newmark, P.A.
 (2010). A functional genomic screen in planarians identifies novel regulators of germ cell development. Genes Dev, 24, 2081–2092.
- {{cite key="reg254-bib-0270" text="reg254-bib-0270"}}  (1967). Wells, P.H.
 (1967). Training flatworms in a Van Oye maze In: Chemistry of Learning (eds Corning W.C. & Ratner S.C.). Plenum, New York, USA, pp. 251–254.
- {{cite key="reg254-bib-0271" doi="10.1016/j.ydbio.2010.06.017" pmid="20599901" text="reg254-bib-0271"}}  (2010). Wenemoser, D.
 & 
Reddien, P.W.
 (2010). Planarian regeneration involves distinct stem cell responses to wounds and tissue absence. Dev Biol, 344, 979–991.
- {{cite key="reg254-bib-0272" doi="10.1101/gad.187377.112" pmid="22549959" text="reg254-bib-0272"}}  (2012). Wenemoser, D.
, 
Lapan, S.W.
, 
Wilkinson, A.W.
, 
Bell, G.W.
 & 
Reddien, P.W.
 (2012). A molecular wound response program associated with regeneration initiation in planarians. Genes Dev, 26, 988–1002.
- {{cite key="reg254-bib-0273" doi="10.1103/PhysRevLett.114.138101" pmid="25884138" text="reg254-bib-0273"}}  (2015). Werner, S.
, 
Stückemann, T.
, 
Beirán Amigo, M.
, 
Rink, J.C.
, 
Jülicher, F.
 & 
Friedrich, B.M.
 (2015). Scaling and Regeneration of Self‐Organized Patterns. Phys Rev Lett, 114, 138101.
- {{cite key="reg254-bib-0274" doi="10.1126/science.1108905" pmid="15879220" text="reg254-bib-0274"}}  (2005). Wills, T.J.
, 
Lever, C.
, 
Cacucci, F.
, 
Burgess, N.
 & 
O'Keefe, J.
 (2005). Attractor dynamics in the hippocampal representation of the local environment. Science, 308, 873–876.
- {{cite key="reg254-bib-0275" doi="10.1016/s0022-5193(69)80016-0" pmid="4390734" text="reg254-bib-0275"}}  (1969). Wolpert, L.
 (1969). Positional information and the spatial pattern of cellular differentiation. Journal of Theoretical Biology, 25, 1–47.
- {{cite key="reg254-bib-0288" doi="10.1523/JNEUROSCI.3733-05.2006" pmid="16436619" text="reg254-bib-0288"}}  (2006). Wong, K.‐F.
 & 
Wang, X.‐J.
(2006). A Recurrent Network Mechanism of Time Integration in Perceptual Decisions. J Neurosci, 26, 1314–1328.
- {{cite key="reg254-bib-0276" text="reg254-bib-0276"}}  (2008). Wong, K.‐F.
 (2008). Phase Planes, p. Figure 4. Available at: https://web.math.princeton.edu/∼kfwong/research.
- {{cite key="reg254-bib-0277" doi="10.3389/neuro.01.028.2008" pmid="19225598" text="reg254-bib-0277"}}  (2008). Wong, K.‐F.
 & 
Huk, A.C.
 (2008). Temporal dynamics underlying perceptual decision making: insights from the interplay between an attractor model and parietal neurophysiology. Frontiers Neurosci, 2, 245.
- {{cite key="reg254-bib-0278" doi="10.1007/s12015-008-9038-9" pmid="18704771" text="reg254-bib-0278"}}  (2008). Wong, R.C.B.
, 
Pera, M.F.
 & 
Pébay, A.
 (2008). Role of gap junctions in embryonic and somatic stem cells. Stem Cell Rev, 4, 283–292.
- {{cite key="reg254-bib-0279" doi="10.1111/j.1742-4658.2009.07439.x" pmid="19895580" text="reg254-bib-0279"}}  (2010). Yamashita, M.
 (2010). Synchronization of Ca2+ oscillations: a capacitative (AC) electrical coupling model in neuroepithelium. FEBS J, 277, 293–299.
- {{cite key="reg254-bib-0280" doi="10.1016/j.bbrc.2012.12.115" pmid="23291175" text="reg254-bib-0280"}}  (2013). Yamashita, M.
 (2013). Electric axon guidance in embryonic retina: galvanotropism revisited. Biochem. Biophys Res Commun, 431, 280–283.
- {{cite key="reg254-bib-0281" doi="10.3389/fphys.2013.00185" pmid="23882223" text="reg254-bib-0281"}}  (2013). Yang, M.
 & 
Brackenbury, W.J.
 (2013). Membrane potential and cancer progression. Front Physiol, 4:185.
- {{cite key="reg254-bib-0282" doi="10.1073/pnas.092576199" pmid="11983907" text="reg254-bib-0282"}}  (2002). Yeung, M.K.S.
, 
Tegnér, J.
 & 
Collins, J.J.
 (2002). Reverse engineering gene networks using singular value decomposition and robust regression. Proc Nat Acad Sci, 99, 6163–6168.
- {{cite key="reg254-bib-0283" doi="10.1111/wrr.12347" pmid="26220146" text="reg254-bib-0283"}}  (2015). Zhang, W.
 & 
Bei, M.
 (2015). Kcnh2 and Kcnj8 Interactively Regulate Skin Wound Healing and Regeneration. Wound repair and regeneration, 23, 797–806.
- {{cite key="reg254-bib-0284" doi="10.1002/dvdy.22016" pmid="19618466" text="reg254-bib-0284"}}  (2009). Zhang, Y.
 & 
Levin, M.
 (2009). Particle tracking model of electrophoretic morphogen movement reveals stochastic dynamics of embryonic gradient. Dev Dyn, 238, 1923–1935.
- {{cite key="reg254-bib-0285" doi="10.1523/JNEUROSCI.3029-11.2011" pmid="22049441" text="reg254-bib-0285"}}  (2011). Zhang, D.
, 
Chan, J.D.
, 
Nogi, T.
 & 
Marchant, J.S.
 (2011). Opposing roles of voltage‐gated Ca2+ channels in neuronal control of regenerative patterning. J Neurosci, 31, 15983–15995.
- {{cite key="reg254-bib-0286" doi="10.1038/nature04925" pmid="16871217" text="reg254-bib-0286"}}  (2006). Zhao, M.
, 
Song, B.
, 
Pu, J.
, 
Wada, T.
, 
Reid, B.
 & 
Tai, G.
 et al. (2006). Electrical signals control wound healing through phosphatidylinositol‐3‐OH kinase‐gamma and PTEN. Nature, 442, 457–460.
- {{cite key="reg254-bib-0287" doi="10.1126/science.aaa5619" pmid="26293964" text="reg254-bib-0287"}}  (2015). Zhou, Y.
, 
Wong, C.O.
, 
Cho, K.J.
, 
van der Hoeven, D.
, 
Liang, H.
 & 
Thakur, D.P.
 et al. (2015). Signal Transduction. Membrane potential modulates plasma membrane phospholipid dynamics and K‐Ras signaling. Science, 349, 873–876.
