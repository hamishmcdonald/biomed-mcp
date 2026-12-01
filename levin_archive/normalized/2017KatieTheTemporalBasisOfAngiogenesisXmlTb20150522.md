---
title: "The temporal basis of angiogenesis"
year: "2017"
doi: "10.1098/rstb.2015.0522"
source_format: "xml"
source_path: "levin_archive/papers/2017KatieTheTemporalBasisOfAngiogenesis.xml"
quality: "ok"
quality_reasons: ""
---

# The temporal basis of angiogenesis

## Abstract

The process of new blood vessel growth (angiogenesis) is highly dynamic, involving complex coordination of multiple cell types. Though the process must carefully unfold over time to generate functional, well-adapted branching networks, we seldom hear about the time-based properties of angiogenesis, despite timing being central to other areas of biology. Here, we present a novel, time-based formulation of endothelial cell behaviour during angiogenesis and discuss a flurry of our recent, integrated in silico/in vivo studies, put in context to the wider literature, which demonstrate that tissue conditions can locally adapt the timing of collective cell behaviours/decisions to grow different vascular network architectures. A growing array of seemingly unrelated ‘temporal regulators’ have recently been uncovered, including tissue derived factors (e.g. semaphorins or the high levels of VEGF found in cancer) and cellular processes (e.g. asymmetric cell division or filopodia extension) that act to alter the speed of cellular decisions to migrate. We will argue that ‘temporal adaptation’ provides a novel account of organ/disease-specific vascular morphology and reveals ‘timing’ as a new target for therapeutics. We therefore propose and explain a conceptual shift towards a ‘temporal adaptation’ perspective in vascular biology, and indeed other areas of biology where timing remains elusive.

This article is part of the themed issue ‘Systems morphodynamics: understanding the development of tissue hardware’.

## Introduction

Temporal questions are integral to our everyday life: how long will it take? When is the deadline? Am I getting delayed by conversations in the hall? We are ever aware of our ability to be on time or late for events, and the role that local environment (e.g. obstacles or people talking in hallways) may play in affecting our punctuality. We also tend to appreciate that hard decisions take time to make; we set time aside for committees to discuss and deliberate before arriving at important decisions. However, in biology, the *time* it takes for cells to make ‘decisions’, or perform certain behaviours given their current local environmental conditions, is not always considered. This is particularly true in the field of vascular biology and in particular the study of angiogenesis (the specific process of blood vessel formation by ‘sprouting’ of new vessels from pre-existing ones) (figure 1*a*).

Angiogenesis is triggered in response to hypoxic tissue cues and is critical to the development of every tissue in the body, though each organ has markedly different vascular structures [{{cite key="RSTB20150522C2" doi="10.1146/annurev.med.57.121304.131306" pmid="16409133" label="2." text="2."}}–{{cite key="RSTB20150522C4" doi="10.1016/j.cell.2011.08.039" pmid="21925313" label="4." text="4."}}]. Pathological angiogenesis, where vessels can take on tortuous, bulbous and poorly branched morphologies are a hallmark of many diseases such as cancer and diabetic retinopathy [{{cite key="RSTB20150522C5" doi="10.1038/nature04478" pmid="16355210" label="5." text="5."}}–{{cite key="RSTB20150522C7" doi="10.1038/nature09917" pmid="21499261" label="7." text="7."}}]. Though angiogenesis is a highly dynamic and complex multicellular morphogenetic process, consensus on the biological mechanisms involved has been predominantly reached without consideration of the relative timing of events involved. In §2, we will describe the important initial process of cell competition during angiogenesis using a novel time-based formulation. In §3, we will discuss a number of studies arising from our collaborations with several independent experimental groups that show how temporal modulation of collective endothelial cell (EC) competition to migrate (specifically slowing it down, speeding it up and synchronizing it) can be achieved by modulating a surprising variety of molecular pathways and cellular processes/behaviours to generate different vessel shapes and network topologies. Together, these studies give a first glimpse towards a possible unification of disparate organ- and/or disease-specific vascular structures as *temporal adaptations* of a common pattern generating mechanism, which is simply temporally altered by the local tissue environment or prevailing conditions.

In several sub-disciplines of biological research, timing is very much of the essence; for example, research into the circadian rhythms that dominate our waking/sleeping cycles [{{cite key="RSTB20150522C8" doi="10.1038/nrn1177" pmid="12894240" label="8." text="8."}}–{{cite key="RSTB20150522C10" doi="10.1038/nrg1633" pmid="15951747" label="10." text="10."}}] or the Notch driven somite oscillatory clock that determines vertebrae spacing with every peak and trough [{{cite key="RSTB20150522C11" doi="10.1371/journal.pbio.0050150" pmid="17535112" label="11." text="11."}}–{{cite key="RSTB20150522C13" doi="10.1016/j.gde.2004.06.014" pmid="15261657" label="13." text="13."}}] and intracellular spatio-temporal signalling such as calcium waves [{{cite key="RSTB20150522C14" doi="10.1152/physrev.00029.2011" pmid="22811430" label="14." text="14."}}–{{cite key="RSTB20150522C16" doi="10.1038/nrm1838" pmid="16482094" label="16." text="16."}}]. Historically, however, investigation in vascular biology can be considered to primarily have followed a ‘static paradigm’, largely due to the early necessity to rely on fixed tissue studies to observe vessels *in situ*. Recents advances in *in vivo* live imaging methods and fluorescent labelling tools for *in vitro* studies [{{cite key="RSTB20150522C17" doi="10.1126/scisignal.2005077" pmid="24692594" label="17." text="17."}}–{{cite key="RSTB20150522C19" doi="10.1038/nprot.2011.349" pmid="21886101" label="19." text="19."}}] have facilitated a shift towards the growing acquisition of dynamic datasets. Likewise, the increasing integration of computational simulations, where hypothesized mechanisms and processes are iterated over time, is providing a window into the nonlinear and often counter-intuitive nature of angiogenesis dynamics [{{cite key="RSTB20150522C20" doi="10.1109/MEMB.2009.931791" pmid="19349248" label="20." text="20."}}–{{cite key="RSTB20150522C26" doi="10.1093/cvr/cvw091" pmid="27142980" label="26." text="26."}}]. The dramatic difference in conceptual frameworks and perspectives taken by biologists specializing in different sub-domains or tissues can, in part, be understood as a result of the necessity to think within the practical bounds of ‘obtainable results’ by the prevailing tools used by that community. Even when tools and approaches advance, humans are, after all, creatures of habit, communities can take time to adapt, with studies driven by conceptual frameworks imposed by past limitations. Thus, we are careful here to make a distinction between (a) studies that obtain/utilize dynamic datasets, e.g. live imaging data or simulation results and (b) researching from a truly ‘*temporal* perspective’. This is because it is entirely feasible to formulate a study that yields dynamic datasets by using a ‘static perspective’; for example, if the central question of the study which utilizes dynamic imaging is ‘does gene X control behaviour Y?’ and not ‘what is the *relative timing* of different aspects of behaviour Y?’ or ‘*how long* does gene X take to trigger behaviour Y?’ Conversely, it is entirely feasible to answer temporal questions using static techniques. For example, if a spatial proxy for time delays in a system can be verified, static imaging is sufficient. This was masterfully demonstrated in [{{cite key="RSTB20150522C27" doi="10.1126/science.1085887" pmid="12869750" label="27." text="27."}}], where a spatial distance was correlated to a specific gene expression time delay in the embryonic somite clock. Likewise, comparison between fixed tissues utilizing fluorescent-reporters with short versus long half-lives was recently used to demonstrate how Von Willebrand Factor (vWF) dynamically switches over long periods in the adult endothelium [{{cite key="RSTB20150522C28" doi="10.1038/ncomms10160" pmid="26744078" label="28." text="28."}}]. Thus to elucidate the temporal-basis of a process, we need to only start by asking time-based questions, and not necessarily be defined by our tools: *How long* does gene X take to *initiate* behaviour Y? *When* does behaviour Y occur, *before, after* or *during* behaviour Z? Can we *alter the rate* or *ordering* of behaviours Y and Z with gene X?

## A novel time-based formulation of endothelial cell competition to migrate during angiogenesis

Endothelial cells, lining pre-existing blood vessels, migrate and proliferate to form new vessel ‘sprouts’ in response to hypoxia (low oxygen) signals from the surrounding tissue, such as vascular endothelial growth factor (VEGF). Sprouts must iteratively extend, lumenize and fuse, creating an immature plexus (figure 1*a*), then vessels either mature (e.g. by recruiting mural cells) or are pruned away (e.g. by reduced flow), the entire process requiring substantial cell rearrangement and heterogeneous collective migration, eventually establishing a functional, hierarchical vascular network perfusing the surrounding tissue with oxygen and nutrients [{{cite key="RSTB20150522C4" doi="10.1016/j.cell.2011.08.039" pmid="21925313" label="4." text="4."}}]. In the initial stages of angiogenesis, a leading ‘tip cell’ must be selected from the pre-existing vessel, which will lead the growing sprout. Dll4-Notch lateral inhibition between neighbouring endothelial cells, in a feedback loop with VEGF–VEGFR (receptor) signalling is well characterized to be the ‘central pattern generating’ (CPG) mechanism by which migratory tip cells are selected (figure 1*b*) [{{cite key="RSTB20150522C3" doi="10.1016/j.devcel.2009.01.015" pmid="19217422" label="3." text="3."}},{{cite key="RSTB20150522C29" doi="10.1016/j.molmed.2006.02.001" pmid="16513423" label="29." text="29."}}–{{cite key="RSTB20150522C32" doi="10.1038/nature05571" pmid="17259973" label="32." text="32."}}]. The tip cells inhibit their neighbouring cells, which are termed ‘stalk cells’. Stalk cells for a long time were considered to divide instead of migrating, following passively behind the tip to extend the sprout. However, the reality is far more complex and as the relative timing of cellular differences generated by the CPG change, so too can the network structure (figure 1*c*).

## Time-ordering the VEGF/Notch ‘central pattern generator’

(a).In order to begin to understand how cell competition and the CPG unfold over time, it is worth first taking time to think about ‘the way we think about time’ in biology. An interesting cognitive barrier to formulating temporal questions about signalling processes could be argued to lie in the standardized nature of biological signalling diagrams. We will show that if we are careful to reorder such diagrams *chronologically* then ‘downstream and upstream’ can reverse, with important consequences for our understanding of how a biological process really works through time. ‘Signalling cascades’ are overarchingly presented, semantically and schematically, as ‘feed-forward’ processes, with the input signal located at the top of the diagram and the resulting output ‘behaviour’ located below. Even if the decision signalling network contains feedback loops, the overall process is represented as starting at the top and ending at the bottom. Time ordering of the events is subconsciously implied by the nature of how we culturally read information downwards on a page. To illustrate, consider the CPG in this style (figure 2*a*): a signal (VEGF) is detected by the EC in a pre-existing vessel by its VEGF-receptors (-1,-2 and -3); this triggers a ‘deciding process’ among the cells (Dll4-Notch lateral inhibition signalling between cells), as pVEGFR-2 (VEGFR-2 activation) upregulates Dll4. Notch1 is present on all ECs [{{cite key="RSTB20150522C33" doi="10.1128/MCB.23.1.14" pmid="12482957" label="33." text="33."}}]. Dll4 then binds to Notch1 on the neighbouring cells, resulting in altered regulation of the VEGF-receptors and other factors via the Notch-target genes Hes1, Hey2 and Her1 [{{cite key="RSTB20150522C3" doi="10.1016/j.devcel.2009.01.015" pmid="19217422" label="3." text="3."}}], the net result being that the pVEGFR-2 level of the neighbouring cell is reduced, thus affecting the neighbouring cell's *ability to sense* VEGF. As the EC migratory responses (actin filopodia and lamella formation) are triggered by pVEGF-2 signalling, the end result is that the cell with the higher pVEGFR-2 and Dll4 will become migratory and the other cell is inhibited from movement due to Notch supressing VEGFR-2 activation. The implied temporal ordering of events in the classical schematic is: cells sense *then* decide *then* move.

## Stalk cell selection

(i).Now let us consider the temporal reality (figure 2*b*). Lateral inhibition requires *multiple cycles* of gene regulatory changes to alter the synthesis of protein levels in order to amplify small differences between the cells' initial input signals [{{cite key="RSTB20150522C34" doi="10.1006/jtbi.1996.0233" pmid="9015458" label="34." text="34."}}]; each cycle has recently been shown to occur on the order of 4–6 h in ECs [{{cite key="RSTB20150522C35" doi="10.7554/eLife.12167" pmid="27074663" label="35." text="35."}}]. In contrast, the dramatic cell shape changes involved in EC migration, where filopodia and lamellapodia repeatedly extend and retract [{{cite key="RSTB20150522C36" doi="10.1083/jcb.200302047" pmid="12810700" label="36." text="36."}}], occur much more rapidly (on the order of minutes) as they are powered by local activation and polymerization of sequestered actin at the cell surface, not gene expression in the nucleus [{{cite key="RSTB20150522C37" doi="10.1083/jcb.200709134" pmid="18362182" label="37." text="37."}}–{{cite key="RSTB20150522C39" doi="10.1016/S0962-8924(00)01876-6" pmid="11146297" label="39." text="39."}}]. It is thus clear that cell shape changes (filopodia) and early movements of the cell membrane must proceed *before* the establishment of a collective decision by lateral inhibition. Consequently, we propose that ‘move *while* deciding’ better captures the temporal ordering of the process, with early movement behaviours occurring *before* gene expression changes have taken place. This reversal of the schematic has several important implications; for example, filopodia are usually considered a feature of the *end* behaviour, and traditionally used to quantify fully selected tip cells [{{cite key="RSTB20150522C40" doi="10.1182/blood-2010-02-270819" pmid="20705756" label="40." text="40."}}], rather than a feature of the *initial* (‘deciding’) process occurring to some degree in all cells. Furthermore, how can the behaviour occur before it is selected? What about cause and effect? From a temporal perspective, it is easier to conceive that tip cells are not in fact ‘selected’ at all: all cells begin to migrate initially—it is their ‘default’ state [{{cite key="RSTB20150522C41" doi="10.1016/j.jtbi.2007.09.015" pmid="18028963" label="41." text="41."}}]; it is the *stalk cells* that are selected by Notch signalling. With this realization, cause followed by effect is restored!

## Active perception

(ii).As Dewey so elegantly stated in 1896 [42, pp. 137–138]: ‘*We begin not with a sensory stimulus, but with a sensorimotor co-ordination… In a certain sense it is the movement, which is primary, and the sensation which is secondary…’* We propose that filopodia and lamellapodia extension/retraction are a form of just such a sensorimotor coordination or ‘active perception’ by moving the cells' ‘sensors’ rapidly through the local environment they can better inform the cells on how to respond to the prevailing environmental conditions (figure 2*c*). In this way tissue-level feedback drives cellular decisions and adapts behaviour, rather than internal, genetic control dominating behaviour determination. Although critical for efficient complex decision-making and behaviour acquisition, such as language development in humans and visual guidance in robotics [{{cite key="RSTB20150522C43" label="43." text="43."}}–{{cite key="RSTB20150522C46" label="46." text="46."}}], active perception has received surprisingly little attention in cell biology as an aid to optimizing decision-making or cell behaviours, other than in adaptive systems research in relation to the flagellum of *E. coli* [{{cite key="RSTB20150522C47" doi="10.1177/105971230601400207" label="47." text="47."}}]. In a simulation study, we recently explored how active perception may be enhancing cell competition via the CPG and found that it provides a method to ‘temporally tune’, i.e. speed up, selection [{{cite key="RSTB20150522C48" label="48." text="48."}}]. With filopodia, decisions to switch between tip and stalk cell migratory states exhibited ‘bistability’, which means switches are rapid and robust to small changes, whereas without filopodia they were slow and gradual, going through intermediate states. Thus, when cells ‘move *while* deciding’ decisions are kept fast and robust; if they were to ‘decide *then* move’ decisions would be extremely slow and the sprouts may not extend well during this time. The computational model used in this particular study has been utilized and extended across many different experimental collaborations described herein, providing critical insight into the complex dynamics of the CPG. In this model the EC outer membrane is represented at a subcellular level by a collection of individual computational agents (‘memAgents’) connected by springs following Hooke's law, which represents tension in the actin cortex beneath [{{cite key="RSTB20150522C49" doi="10.1371/journal.pcbi.1000549" pmid="19876379" label="49." text="49."}}]. This ‘memAgent-Spring Model’ (MSM) allows simple, subcellular level rules to *generate* localized responses of individual memAgents on the cell surface by moving between on and off lattice modes, all together driving high resolution cell shape and gene expression changes in a realistic, *emergent* manner. Furthermore, the model was temporally well defined, in that all time delays involved were matched as far as possible to experimental data.

## Time-ordering of cell rearrangement dynamics during sprouting

(b).Experiments iteratively performed back and forth with the MSM model revealed that many of the (ECs) comprising the ‘stalk’ region of the sprout are far more ‘active’ and migratory than previously thought—where before only the tip cell was considered to be actively migrating [{{cite key="RSTB20150522C50" doi="10.1038/ncb2103" pmid="20871601" label="50." text="50."}}]. Moreover, by considering the CPG chronologically as above, it becomes surprisingly intuitive that there will be other ‘active’ (migratory) cells interspersed along the vessel in between the selected stalk cells, and that they might try to move through it (figure 3*a*). In an *in vitro* embryoid-body sprouting assay, individual ECs were observed to switch positions within the stalk, overtaking the tip cell every 3.7 h on average. Similarly, Arima *et al.* [{{cite key="RSTB20150522C52" doi="10.1242/dev.068023" pmid="21965612" label="52." text="52."}}] examined features of EC dynamics in an *in vitro* mouse aortic ring assay, terming it ‘cell-mixing’. Both studies experimentally demonstrated that Notch regulated this cell rearrangement behaviour.

To explore how Notch may regulate cell position changes and their timing, a substantial extension was made to the MSM model, incorporating cell–cell junction movements based on the widely used cellular Potts model (CPM) [{{cite key="RSTB20150522C53" label="53." text="53."}},{{cite key="RSTB20150522C54" doi="10.1103/PhysRevLett.70.694" pmid="10046374" label="54." text="54."}}]. The principle of differential adhesion driven cell rearrangements is one that was particularly well demonstrated with the CPM in [{{cite key="RSTB20150522C54" doi="10.1103/PhysRevLett.70.694" pmid="10046374" label="54." text="54."}}] and can be summarized as follows: differences in adhesion between two neighbouring cells confer a higher energy than if both cells were strongly adhesive [{{cite key="RSTB20150522C55" doi="10.1016/S0022-5193(75)80091-9" pmid="1207170" label="55." text="55."}}]. Furthermore, two adjacent, weakly adhesive cells are considered to be in an even higher energy state. Random local junctional movements that minimize high-energy junctions and move the entire system to a lower energy state are more likely to be propagated. This principle was found to be sufficient to explain self-organization ‘cell-sorting’ phenomena of initially well-mixed populations of differentially adhesive cells into clusters where all strongly adhesive cells ‘stick together’, pushing out the weakly adhesive cells to the periphery [{{cite key="RSTB20150522C56" doi="10.1016/j.ydbio.2004.11.012" pmid="15649477" label="56." text="56."}}]. VE-cadherin turnover was previously found to be higher in cells with higher pVEGFR-2 activation, which was rapidly reversible [{{cite key="RSTB20150522C57" doi="10.1038/ncb1486" pmid="17060906" label="57." text="57."}}]. The MSM-CPM model predicted, and follow-up *in vitro* and *in vivo* experiments confirmed, that Notch regulates VE-cadherin adhesion between ECs such that *individual* junctions in the sprout have different adhesive properties [{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}}]: active cells are weakly adhesive and inhibited stalk cells are more adhesive. This Notch regulated differential adhesion along the sprout was found to generate matching data to a wide range of experiments. In a later study using a different CPM-based model, Boas *et al.* [{{cite key="RSTB20150522C58" doi="10.1186/s12918-015-0230-7" pmid="26589386" label="58." text="58."}}] compared their data with those of Arima *et al.* [{{cite key="RSTB20150522C52" doi="10.1242/dev.068023" pmid="21965612" label="52." text="52."}}] and discussed how cell mixing can be seen as an emergent property of the ‘sprouting system’ as a whole; thus both studies agreed that positional interchanges/jostling can spontaneously occur when cells have differential motion and adhesion, but Notch/VEGF signalling is required to regulate this in a way to match the precise dynamics seen *in vitro* by both experimental teams [{{cite key="RSTB20150522C58" doi="10.1186/s12918-015-0230-7" pmid="26589386" label="58." text="58."}}].

So what is the temporal ordering of events during angiogenesis when cells rearrange within the vessel and how is it so rigidly coordinated to permit normal networks to grow, rather than degenerating into a complex mess? From [{{cite key="RSTB20150522C41" doi="10.1016/j.jtbi.2007.09.015" pmid="18028963" label="41." text="41."}},{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}},{{cite key="RSTB20150522C59" doi="10.1042/BST0371233" pmid="19909253" label="59." text="59."}}], we can formulate the following time-ordering (figure 3*b*): (i) cells are rapidly stimulated to extend migratory processes by VEGF; (ii) the CPG then selects inhibited stalk cells among the population exposed to VEGF, such that the remaining migratory cells are non-adjacently located and equally dispersed throughout the whole plexus (‘salt and pepper patterning’); (iii) this creates differential adhesion and junctional movements between neighbouring cells as the CPG regulates VE-cadherin and junctional stability; (iv) differential junctional activity drives cells to rearrange positions (this we know takes on average 3.7 h in total). Position switching must necessitate a disruption of the local alternating pattern of inhibited stalk cells, as differential adhesion self-organizes similarly adhesive cells to become adjacent (figure 2*a*). But as both active cells, high in Dll4, start to come into contact during their movement, the *ongoing* lateral inhibition in the CPG will have to act locally to re-establish a new salt and pepper pattern (step 1). Eventually, this will lead some cells to *switch* their migratory state to re-establish a salt and pepper pattern.

Thus with this time-ordering, the CPG coupled to the differential adhesion mechanism constitutes a collective level ‘active perception’ or ‘move *while* deciding’ mechanism where position-switching movements are part of the *precursor* for determining the selection of a new migratory state (based on the new local Dll4 environment encountered while moving through the other cells within the vessel). As an alternative theory, Beets *et al*. [{{cite key="RSTB20150522C60" doi="10.1016/j.tig.2012.11.008" pmid="23279848" label="60." text="60."}}] have proposed a different time-ordering, following a more traditional ‘decide *then* move’ account of events. The Notch-target gene, Hes1, is known to autorepress itself in many other systems (though not all), which can lead to oscillations. Bmp-Smad signalling, which crosstalks with Notch-Dll4 signalling in ECs by also regulating Notch-target genes independently can itself lead to non-synchronous oscillations. Beets *et al.* [{{cite key="RSTB20150522C60" doi="10.1016/j.tig.2012.11.008" pmid="23279848" label="60." text="60."}}] thus speculated that underlying non-synchronous oscillations which these pathways would cause in Notch-target gene regulation of VEGF-receptors and other factors among the ECs in the sprout, would provide an internal ‘molecular clock’ for cells to decide to regularly switch migratory states, leading to neighbours swapping positions, in time with the oscillations. Clearly, further study is needed to determine whether such a clock may exist, and whether it acts in competition or cooperation with any active perception processes.

## How long do endothelial cells take to decide to rearrange positions within a growing vessel?

(c).The next natural temporal question is how long does the CPG take to re-establish the salt and pepper pattern in order to drive the next round of positional interchanges (figure 3*b*)? In the ‘move while deciding’ mechanism above, the timing would be dependent on how long it takes the CPG to re-select the stalk cells to be fully inhibited and how different the cells' adhesion states need to be before junctional movements would begin to effectively move cells past each other again (i.e. How long can the CPG drive functional positional interchanges before it has fully finished the selection process?). Following the ‘decide then move’ time-ordering, rearrangements should presumably be quite regular, with the timing driven by gene expression delays in the Hes1 oscillator. In a related *in vivo* zebrafish study, Yokota *et al.* [{{cite key="RSTB20150522C61" doi="10.7554/eLife.08817" pmid="26588168" label="61." text="61."}}] asked the temporal question ‘*When* do ECs respond to VEGF?’ providing a tantalizing peak into exactly these kind of early selection dynamics. By utilizing the fast frame rates of lightsheet microscopy they live-imaged Ca2+ oscillations found to occur in VEGF–VEGFR-2 activated ECs during zebrafish intersegmental vessel (ISV) growth. They identified that ECs begin deciding early via the CPG while they reside within and across the entire dorsal aorta (DA), before a tip is selected to emerge as leader of a new sprout between somites. They also observed Ca2+ active cells being selected for the ‘stalk’ region of the sprout, which would follow up behind the tip cell in the sprout. As tip cells rarely overtake in the ISV sprout, they speculated that Notch signalling may be less effective once the cells are sprouting, leading to these adjacent active cells. However, cell rearrangement within the DA could be another explanation: the checkerboard of active cells initially selected in the DA by the CPG would drive positional interchanges along the DA, resulting in active cells becoming adjacent (figure 3*b*). If this occurred *concurrently* with the tip migrating up to form the sprout, one would observe the neighbouring stalk cell to be just as active. The amount of time it takes for the CPG to then re-establish a salt and pepper pattern within the somite space may be different, and take *longer* than it takes for the sprout to reach the top of the somite space and be complete. Indeed as we will discuss in §3, ISVs utilize an additional mechanism to create differential movement more quickly among neighbouring daughter cells after division, suggesting the CPG would be too slow alone in this region [{{cite key="RSTB20150522C62" doi="10.1038/ncb3443" pmid="27870831" label="62." text="62."}}].

## Changing the tempo to alter vascular structure

## Slowing down selection alters vascular branching density

(a).We first observed a curious phenomenon of the CPG ‘slowing down’ or more precisely ‘cells taking longer to collectively decide on their differential movement states' in a small simulation study on how Sirtuin 1 (SIRT1) loss drives a sparser branching phenotype in the mouse retina [{{cite key="RSTB20150522C7" doi="10.1038/nature09917" pmid="21499261" label="7." text="7."}}]. SIRT1 associates with the Notch intracellular domain (NICD), which becomes cleaved during Dll4 activation of Notch and travels to the nucleus to affect gene expression. SIRT1 functions as an NICD deacetylase, which opposes the acetylation-induced stabilization of NICD [{{cite key="RSTB20150522C7" doi="10.1038/nature09917" pmid="21499261" label="7." text="7."}}]. When SIRT1 is removed, NICD remains stable for longer, extending its effect on gene regulation by 2.5 times. Computational modelling, using the MSM model, integrated within this experimental study demonstrated that the CPG took longer to decide on the ECs' differential states because all cells were more inhibited from the start, meaning fewer filopodia extended from the cells. Simulations discussed earlier [{{cite key="RSTB20150522C48" label="48." text="48."}}] indicated that anything that results in a reduction of the active perception ability of the cells will slow down the collective decision-making process as the cells will otherwise have more similar Dll4 levels without the additional positive feedback that active perception provides, which means more cycles through the CPG are required to amplify and generate the big differences needed to define differential states. However, once selected, tip cells were phenotypically normal, with many long filopodia because they were by then no longer receiving any further inhibition from their neighbours.

We wondered if this meant there could be a temporal explanation for other sparse branching phenotypes of vascular mutants and launched a full-scale study of the temporal dynamics involved in a pathway which produces a similarly sparse branching phenotype. Kim *et al.* [{{cite key="RSTB20150522C63" doi="10.1101/gad.2042011" pmid="21724832" label="63." text="63."}}] observed that Sema3E–Plexin-D1 signalling modulates VEGF-induced Dll4-Notch signalling via a feedback mechanism (figure 4*a*). Lack of Sema3E or Plexin-D1 resulted in an uneven vascular growth front, fewer tip cells, and a less dense network. Sema3E-Plexin-D1 interactions were simulated in the MSM model, which again predicted an overall delay in the CPG selection process [{{cite key="RSTB20150522C1" doi="10.7554/eLife.13212" pmid="26910011" label="1." text="1."}}]. Again, the elevated Dll4 levels, in the ECs drastically reduce the filopodia response in the first round of gene expression, forcing the system to rely solely on multiple cycles through lateral inhibition which, given the elevated Dll4 levels, also tends towards more oscillatory behaviour before a decision is reached (figure 4*b*; electronic supplementary material, figure S1*a*). The MSM-CPM model further predicted that ECs would take longer to switch positions during cell rearrangement in the sprout, by a factor of 1.26. To test these predictions experimentally, the Gu Laboratory developed a novel lung explant model for live imaging of individual cell dynamics during vessel sprouting within a *branched* network (as opposed to the linear sprouting assays used previously [{{cite key="RSTB20150522C50" doi="10.1038/ncb2103" pmid="20871601" label="50." text="50."}},{{cite key="RSTB20150522C52" doi="10.1242/dev.068023" pmid="21965612" label="52." text="52."}}]). Consistent with the computational model predictions, live imaging quantification of the explant indeed showed a significant delay in the selection of new tip cells by a factor of 1.5 (defined as both initiation of a new sprout, and overtaking within an extending vessel) in Plxnd1−/− explants, with the tip cell selection frequency slowed down in the mutants (electronic supplementary material figure S1*b*,*c*). Finally, the topology of the live-imaged lung explant model was quantified and found to be significantly less branched. It is interesting to note that Sema3E-Plexin-D1 signalling as the intersection between somites and the DA was found to affect the collective dynamics of EC activation [{{cite key="RSTB20150522C61" doi="10.7554/eLife.08817" pmid="26588168" label="61." text="61."}}].

Thus, it is important to quantify how EC collective dynamics change as vessels extend through different closely located regions of tissue space, as timing may well change dramatically in different regions along the vessel if local conditions alter, driving local changes in vessel morphology and branching structure. We explored the concept of explicitly considering each cell’s ‘Umwelt’ or unique experience of its current local tissue environment in a recent ordinary differential equation (ODE) model of the CPG. Interestingly simulations predict that slowing down decisions in the CPG could sometimes counter-intuitively act to increase branching, if conditions are such that cells are more active during the long ‘indecisive’ period of time rather than being regularly over inhibited by elevated Dll4 levels as they were in the SIRT1 and PlexinD1 knock-out conditions. For example, a hypothetical SIRT1 gain-of-function simulation was performed, which leaves Notch signalling so weak, due to the rapid degradation of the NICD, that not only does it take a long time to select the stalk cells, but they are all highly migratory during this time [{{cite key="RSTB20150522C64" doi="10.1371/journal.pone.0166489" pmid="27846305" label="64." text="64."}}].

## Speeding up selection maintains sprout extension in proliferative tissues

(b).We have seen that SIRT1 or Semaphorin loss can slow down selection in the CPG, reducing branching density (hyposprouting) *in vivo*. But how might cells speed up the CPG? Interestingly, the Herbert laboratory observed rapid assignment of differential motility in post-mitotic daughter cells in zebrafish ISVs [{{cite key="RSTB20150522C62" doi="10.1038/ncb3443" pmid="27870831" label="62." text="62."}}]. Simulations of this scenario using the MSM model predicted that the CPG, even with normal levels of active perception (which is generated in this model by virtue of the simulated filopodia) would be too slow to account for the observed rapid selection. The Herbert laboratory further found this selection to be Notch-independent, as Dll4 morpholino fish also exhibited differential motility rates of daughter cells after cell division. Simulation of asymmetric division, where, most importantly, cell size and/or VEGF-receptor mRNA levels were unequally partitioned between daughters, was predicted to provide the most likely mechanism. Indeed, follow-up *in vivo* experiments confirmed that daughter cell size was unequal (due to the entire mitotic spindle consistently shifting to the proximal pole during metaphase) and VEGF-receptor mRNA levels were asymmetrically partitioned [{{cite key="RSTB20150522C62" doi="10.1038/ncb3443" pmid="27870831" label="62." text="62."}}]. Thus, asymmetric division pre-biases the VEGF arm of the CPG so heavily that the slow selection process through Notch is no longer required, rapidly creating the differences needed to maintain the salt and pepper pattern of migratory cells in this fast moving system. This mechanism was found to be conserved in the mesencephalic veins of zebrafish, but only time will tell if it is required or utilized in other organs/organisms. Certainly, asymmetric division is a vital method for rapid differentiation of cell states in many other systems [{{cite key="RSTB20150522C65" doi="10.1016/j.devcel.2013.05.003" pmid="23763946" label="65." text="65."}},{{cite key="RSTB20150522C66" doi="10.1038/ncomms11963" pmid="27349214" label="66." text="66."}}] including lymphatic progenitor mergence [{{cite key="RSTB20150522C67" doi="10.1016/j.celrep.2015.10.055" pmid="26655899" label="67." text="67."}}], which is also interestingly VEGF dependent.

## Synchronized selection switches vessels from branching to expansion

(c).Loss of temporal coordination in cell rearrangements is known to entirely disrupt embryogenesis and the extension of epithelial tubes [{{cite key="RSTB20150522C68" doi="10.1038/sj.embor.7400597" pmid="16391535" label="68." text="68."}}–{{cite key="RSTB20150522C70" doi="10.1681/ASN.2004090729" pmid="15647336" label="70." text="70."}}], yet pathological disruption of cell rearrangements has only just begun to be explored in angiogenesis [{{cite key="RSTB20150522C35" doi="10.7554/eLife.12167" pmid="27074663" label="35." text="35."}},{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}},{{cite key="RSTB20150522C71" doi="10.1038/ncomms12240" pmid="27436424" label="71." text="71."}}]. Early simulations with the MSM model predicted that the CPG would undergo a phase shift in its dynamics when VEGF levels become pathologically elevated, which is a hallmark of diseases such as cancer and retinopathies [{{cite key="RSTB20150522C5" doi="10.1038/nature04478" pmid="16355210" label="5." text="5."}}]. The model predicted that the negative feedback loop of the CPG becomes overloaded by the elevated input, maximally inhibiting the cells at each cycle through the pathway, removing the ability of the CPG to amplify small differences and instead ‘resetting all the cells back to full activation’ each cycle through. This had a marked effect on sprouting: now no clear sprouts emerged; instead adjacent cells attempted to migrate out, fused and then all switched to retract back in when inhibited [{{cite key="RSTB20150522C35" doi="10.7554/eLife.12167" pmid="27074663" label="35." text="35."}},{{cite key="RSTB20150522C41" doi="10.1016/j.jtbi.2007.09.015" pmid="18028963" label="41." text="41."}},{{cite key="RSTB20150522C49" doi="10.1371/journal.pcbi.1000549" pmid="19876379" label="49." text="49."}}] (figure 5*a*). This was a striking simulation prediction, and given the propensity of Notch signalling to oscillate in many other biological systems [{{cite key="RSTB20150522C12" doi="10.1038/35044091" pmid="11100729" label="12." text="12."}},{{cite key="RSTB20150522C72" doi="10.1016/j.neuron.2008.02.014" pmid="18400163" label="72." text="72."}}], it was put to the test. This prediction was recently experimentally confirmed across a plethora of experimental assays and disease conditions including EC monolayers and embryoid-body sprouting assays exposed to high VEGF-A (electronic supplementary material, figure S2), intraocular injection of VEGF-A in the mouse retina (figure 5*b*), the oxygen induced retinopathy (OIR) model of ischaemia driven ocular neovascularization, and finally syngenic mouse glioblastoma tumours [{{cite key="RSTB20150522C35" doi="10.7554/eLife.12167" pmid="27074663" label="35." text="35."}}]. Across all assays, Dll4 levels were observed to be either all high or all low within large contiguous clusters of ECs, and to fluctuate in synchrony between the two states with a periodicity of 4–6 h. In contrast, under normal VEGF conditions, Dll4 levels were found to asynchronously fluctuate among individual neighbouring cells as previously predicted by the MSM-CPM model and indeed hypothesized by Beets *et al.* [{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}},{{cite key="RSTB20150522C60" doi="10.1016/j.tig.2012.11.008" pmid="23279848" label="60." text="60."}}].

Strikingly, this synchronization consistently correlated with a switch in vessel morphogenesis from branching to expansion in a proliferation independent manner. Intriguingly, cell-by-cell patterning of VE-cadherin at individual EC–EC junctions was also shown to switch from a differential pattern to large contiguous groups of cells with either all high or all low junctional activity in a number of different high VEGF tissues: glioblastoma vessels, mouse retinas intraocularly injected with high levels of VEGF-A or exposed to OIR [{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}}]. Furthermore, simulations with the MSM-CPM model under high VEGF predicted a dramatic inability of the cells to rearrange/interchange positions due to the lack of difference between the motion/activity of individual cells [{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}}]. Intercalation (positional interchanges during cell rearrangement) is known to drive lengthening of epithelial tubes and tissue in convergent extension [{{cite key="RSTB20150522C68" doi="10.1038/sj.embor.7400597" pmid="16391535" label="68." text="68."}},{{cite key="RSTB20150522C73" doi="10.1038/ncb438" pmid="17762892" label="73." text="73."}}], and we have found first evidence that without normal, differential cell rearrangements, when neighbouring cells become too similar/synchronized in their relative motion, position-switching is halted and blood vessels logically expand [{{cite key="RSTB20150522C35" doi="10.7554/eLife.12167" pmid="27074663" label="35." text="35."}},{{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}}].

## Targeting time for therapeutic normalization of vessels in disease

(d).In almost every disease, of every organ, the vasculature plays a role. Inflammation responses and drug delivery depend on a good transport network, and in many diseases complications arise directly because the normal function or growth of the vasculature is perturbed [{{cite key="RSTB20150522C4" doi="10.1016/j.cell.2011.08.039" pmid="21925313" label="4." text="4."}},{{cite key="RSTB20150522C5" doi="10.1038/nature04478" pmid="16355210" label="5." text="5."}}]. Therapeutic treatments targeting abnormal morphogenesis of the vasculature, e.g. in cancer, have historically aimed to fully inhibit growth (anti-angiogenic therapy), primarily by targeting VEGF; however, many contraindications have now been identified [{{cite key="RSTB20150522C74" doi="10.1016/j.ccell.2014.10.006" pmid="25517747" label="74." text="74."}}]. *Normalization* therapy provides a promising alternative with good indications for a reduction in metastasis due to reduced hypoxia and improved drug delivery in the primary tumour [{{cite key="RSTB20150522C75" doi="10.1038/nrd3455" pmid="21629292" label="75." text="75."}}], yet it remains unclear how to best achieve it. Notch signalling has shown promise as a cancer therapeutic and for normalization of arteriovenous malformations (AVMs) [{{cite key="RSTB20150522C76" doi="10.1126/scitranslmed.3002670" pmid="22261032" label="76." text="76."}},{{cite key="RSTB20150522C77" doi="10.1038/nature05313" pmid="17183323" label="77." text="77."}}]; however, being a ubiquitous pathway, it likely cannot be directly targeted without incurring systemic side effects. Here, by taking a temporal perspective, we can see there are many alternative ways to alter Notch dynamics and vessel growth by targeting ‘temporal regulators’ of the CPG, opening up a new world of possible strategies to restore the balance, normalizing speed and the asynchronous nature of Notch dynamics required for normal tip cell competition, cell rearrangement, sprouting and vessel diameter. This approach was recently explored in an integrated study extending the MSM-CPM model to include metabolic regulation of cell movement. Cruys *et al*. [{{cite key="RSTB20150522C71" doi="10.1038/ncomms12240" pmid="27436424" label="71." text="71."}}] predicted, and experimentally confirmed, that a combination of VEGF inhibitors with a drug targeting glycolytic ATP production would normalize cell rearrangement in high VEGF pathologies, utilizing the mouse retinal angiogenesis model. EC metabolism is therefore proposed as a target combined with VEGF inhibitors to best normalize tumour vasculature by altering the temporal dynamics of differential adhesion and cell rearrangement, promoting branching rather than expansion.

## Time to change our perspective?

By specifically asking time-based questions and considering the real-time ordering of events involved in angiogenic sprouting processes, we are beginning to uncover a new world of ‘temporal regulators’ of cell competition whose modulation can dramatically alter sprouting morphogenesis and ultimately vascular tree structure and function (figure 6).

It is not always easy to shift our conceptual framework, or ask questions from a different perspective. The way we think, our unconscious assumptions and our choice of questions/approaches are always biased by our previous training and experience. This is why cross-disciplinary collaborations can be so important and illuminating, allowing us to see the problem from a different vantage point. If discipline training acts like a perceptual filter, reducing the potential solutions that we perceive exist to a given problem, to solve real-world complex problems we may ultimately need to build teams with members from many different disciplines. Greater integration of computer simulation and analysis methods in the future is ultimately critical to comprehending the complex and often counter-intuitive dynamics in biological systems as they unfold over time [{{cite key="RSTB20150522C78" doi="10.1016/j.yexcr.2013.02.001" pmid="23415766" label="78." text="78."}},{{cite key="RSTB20150522C79" doi="10.1126/science.1166154" pmid="18927385" label="79." text="79."}}]. Computational simulations are essentially a means to specify events in a biological process in a sequential manner and, provided that temporal delays and assumptions are included, they can allow us to rigorously interrogate the dynamics in ways just not possible experimentally. Furthermore, the field of dynamic systems theory provides a wealth of tools and a mature knowledge base with which to rigorously explore and characterize the different dynamics possible in a biological system, as used in a small but growing number of studies of the endothelium [{{cite key="RSTB20150522C28" doi="10.1038/ncomms10160" pmid="26744078" label="28." text="28."}},{{cite key="RSTB20150522C80" doi="10.1161/CIRCRESAHA.111.261701" pmid="22723222" label="80." text="80."}}]. Therefore, if even just a few more time-based questions are asked, and temporal quantifications made in experimental studies of the vasculature, our understanding of this dimension to the process will grow rapidly; integrated computer simulations can be built utilizing small numbers of temporal parameters to generate a plethora of new predictions and untangle complex dynamics ready for iterative experimental validation. Indeed, several temporal quantifications already made provide an opportune launch pad for new time-based studies in the future. For example, Arima *et al*. [{{cite key="RSTB20150522C52" doi="10.1242/dev.068023" pmid="21965612" label="52." text="52."}}] found platelet-derived growth factor receptor antibody treatment, which reduces mural cell (pericyte) coverage of angiogenic sprouts, decreased mean tip duration and increased retrograde directional motility (away from the tip of the sprout), resulting in retarded branch elongation. Thus, the many other cells that interact with ECs may well alter the tempo in ways we need to understand next.

There are interesting parallels between the temporal modulation of angiogenesis by tissue environment factors (e.g. VEGF and Semaphorins) and recent revelations about the temporal regulation and ramifications of NF-κB oscillations [{{cite key="RSTB20150522C81" doi="10.7554/eLife.09100" pmid="26765569" label="81." text="81."}}]. NF-κB is a transcription factor (TF) that activates a variety of genes, some of which act to inactivate NF-κB, establishing oscillations. Recently, studies by Zambrano *et al.* [{{cite key="RSTB20150522C81" doi="10.7554/eLife.09100" pmid="26765569" label="81." text="81."}}] have shown that small perturbations in environmental conditions can gradually adjust the oscillations rates, causing the oscillations among neighbouring cells to synchronize. The authors propose that the need for NF-κB to shuttle back and forth in and out of the nucleus during these oscillations confers the cell with an incredible ability to wipe its *memory* (break regulation of genes biased by previous local tissue conditions and potentially adjust course in light of new conditions). They put forward a very interesting temporal hypothesis: ‘TF oscillatory dynamics is a means of segmenting time to provide renewing opportunity windows for decisions’, suggesting a temporal basis for adaptive behaviour. It is interesting to consider whether the CPG's temporal flexibility also confers ECs with an ability to perceive time past and present differently, permitting a very plastic and adaptive response in the complex and changing tissue environment during angiogenesis.

Although it has been noted that traditionally gene circuits were assumed to generate stable signals to constant external stimuli, the dynamics are now being revealed as more elaborate, including pulsed phases which again drive changes to behaviour [{{cite key="RSTB20150522C82" doi="10.1126/science.1239999" pmid="24311681" label="82." text="82."}}]. The products of TF genes such as NF-κB also demonstrate a variety of temporal dynamics, accumulating quickly or slowly, oscillating themselves and all modulatable by external stimuli, with each class of gene related to specific behaviours unfolding sequentially or in specific time schedules [{{cite key="RSTB20150522C81" doi="10.7554/eLife.09100" pmid="26765569" label="81." text="81."}}]. In conclusion, it feels we are just still scratching the surface of how time is perceived, utilized and manipulated by cellular systems to generate complex adaptive behaviours. A wide, shimmering array of unexplored temporal regulatory factors and time-based cellular mechanisms likely remains to be discovered in angiogenesis and beyond.

## Supplementary Material

## Acknowledgements

K.B. would like to thank Holger Gerhardt for taking the time to educate a computer scientist in vascular biology and the many experimentalists who have invested great time and effort to develop and test the *in silico* models contributing to this time-based theory, in particular Chenghua Gu, Michael Potente, Peter Carmeliet and Shane Herbert.

## Authors' contributions

K.B. conceived of the theory and wrote the manuscript, S.C. surveyed the literature.

## Competing interests

We have no competing interests.

## Funding

K.B. is funded by NSF Bilateral BBSRC-NSF BIO 1517390, the Knut and Alice Wallenberg Foundation and the Association for International Cancer Research/Worldwide Cancer Research (grant no. 13-1295), and NEI 1 R21 EY027067-01. S.C. is funded by NSF Bilateral BBSRC-NSF BIO 1517390. This research is also funded by the Beth Israel Deaconess Medical Center.

## References

Kur E, Kim J, Tata A, Comin CH, Harrington KI, Costa LdaF, Bentley K, Gu C. 

Temporal modulation of collective cell behavior controls vascular network topology. Elife
5, e13212 ( 10.7554/eLife.13212)2.Folkman J.

Angiogenesis. Annu. Rev. Med. 57, 1–18. ( 10.1146/annurev.med.57.121304.131306)3.Phng LK, Gerhardt H. 

Angiogenesis: a team effort coordinated by Notch. Dev. Cell. 16, 196–208. ( 10.1016/j.devcel.2009.01.015)4.Potente M, Gerhardt H, Carmeliet P. 

Basic and therapeutic aspects of angiogenesis. Cell
146, 873–887. ( 10.1016/j.cell.2011.08.039)5.Carmeliet P.

Angiogenesis in life, disease and medicine. Nature
438, 932–936. ( 10.1038/nature04478)6.Carmeliet P, Jain RK. 

Angiogenesis in cancer and other diseases. Nature
407, 249–257. ( 10.1038/35025220)7.Guarani V, et al. 

Acetylation-dependent regulation of endothelial Notch signalling by the SIRT1 deacetylase. Nature
473, 234–238. ( 10.1038/nature09917)8.Hastings MH, Reddy AB, Maywood ES. 

A clockwork web: circadian timing in brain and periphery, in health and disease. Nat. Rev. Neurosci. 4, 649–661. ( 10.1038/nrn1177)9.Reppert SM, Weaver DR. 

Coordination of circadian timing in mammals. Nature
418, 935–941. ( 10.1038/nature00965)10.Bell-Pedersen D, Cassone VM, Earnest DJ, Golden SS, Hardin PE, Thomas TL, Zoran MJ. 

Circadian rhythms from multiple oscillators: lessons from diverse organisms. Nat. Rev. Genet. 6, 544–556. ( 10.1038/nrg1633)11.Giudicelli F, Ozbudak EM, Wright GJ, Lewis J. 

Setting the tempo in development: an investigation of the zebrafish somite clock mechanism. PLoS Biol.
5, e150 ( 10.1371/journal.pbio.0050150)12.Jiang YJ, Aerne BL, Smithers L, Haddon C, Ish-Horowicz D, Lewis J. 

Notch signalling and the synchronization of the somite segmentation clock. Nature
408, 475–479. ( 10.1038/35044091)13.Giudicelli F, Lewis J. 

The vertebrate segmentation clock. Curr. Opin. Genet. Dev. 14, 407–414. ( 10.1016/j.gde.2004.06.014)14.2+15.Goldbeter A.

Computational approaches to cellular rhythms. Nature
420, 238–245. ( 10.1038/nature01259)16.Kholodenko B.

Cell-signalling dynamics in time and space. Nat. Rev. Mol. Cell Biol. 7, 165–176. ( 10.1038/nrm1838)17.Doupé DP, Perrimon N. 

Visualizing and manipulating temporal signaling dynamics with fluorescence-based tools. Sci. Signal. 7, re1. ( 10.1126/scisignal.2005077)18.Godinho L.

Live imaging of zebrafish development. Cold Spring Harb. Protoc. 6, 770–777. ( 10.1101/pdb.top119)19.In vivo20.Qutub A, Gabhann F, Karagiannis E, Vempati P, Popel A. 

Multiscale models of angiogenesis. IEEE Eng. Med. Biol. Mag.
28, 14–31. ( 10.1109/MEMB.2009.931791)21.Secomb TW, Alberding JP, Hsu R, Dewhirst MW, Pries AR. 

Angiogenesis: an adaptive dynamic biological patterning problem. PLoS Comput. Biol. 9, e1002983 ( 10.1371/journal.pcbi.1002983)22.Bartha K, Rieger H. 

Vascular network remodeling via vessel cooption, regression and growth in tumors. J. Theor. Biol. 241, 903–918. ( 10.1016/j.jtbi.2006.01.022)23.McDougall S, Anderson A, Chaplain M. 

Mathematical modelling of dynamic adaptive tumour-induced angiogenesis: clinical implications and therapeutic targeting strategies. J. Theor. Biol. 241, 564–589. ( 10.1016/j.jtbi.2005.12.022)24.Bentley K, Philippides A, Ravasz Regan E. 

Do endothelial cells dream of eclectic shape?
Dev. Cell
29, 146–158. ( 10.1016/j.devcel.2014.03.019)25.Walpole J, Chappell JC, Cluceru JG, Mac Gabhann F, Bautch VL, Peirce SM. 

Agent-based model of angiogenesis simulates capillary sprout initiation in multicellular networks. Integr. Biol. (Camb). 7, 987–997. ( 10.1039/c5ib00024f)26.Chappell JC, et al. 

Flt-1 (VEGFR-1) coordinates discrete stages of blood vessel formation. Cardiovasc. Res. 111, 84–93. ( 10.1093/cvr/cvw091)27.Pourquié O.

The segmentation clock: converting embryonic time into spatial pattern. Science
301, 328–330. ( 10.1126/science.1085887)28.Yuan L, et al. 

A role of stochastic phenotype switching in generating mosaic endothelial cell heterogeneity. Nat. Commun. 7, 10160 ( 10.1038/ncomms10160)29.Sainson RC, Harris AL. 

Hypoxia-regulated differentiation: let's step it up a Notch. Trends Mol. Med. 12, 141–143. ( 10.1016/j.molmed.2006.02.001)30.Lobov IB, Renard RA, Papadopoulos N, Gale NW, Thurston G, Yancopoulos GD, Wiegand SJ. 

Delta-like ligand 4 (Dll4) is induced by VEGF as a negative regulator of angiogenic sprouting. Proc. Natl Acad. Sci. USA
104, 3219–3224. ( 10.1073/pnas.0611206104)31.Leslie JD, Ariza-McNaughton L, Bermange AL, McAdow R, Johnson SL, Lewis J. 

Endothelial signalling by the Notch ligand Delta-like 4 restricts angiogenesis. Development
134, 839–844. ( 10.1242/dev.003244)32.Hellström M, et al. 

Dll4 signalling through Notch1 regulates formation of tip cells during angiogenesis. Nature
445, 776–780. ( 10.1038/nature05571)33.Liu Z-J, Shirakawa T, Li Y, Soma A, Oka M, Dotto GP, Fairman RM, Velazquez OC, Herlyn M. 

Regulation of Notch1 and Dll4 by vascular endothelial growth factor in arterial endothelial cells: implications for modulating arteriogenesis and angiogenesis. Mol. Cell. Biol. 23, 14–25. ( 10.1128/MCB.23.1.14)34.Collier JR, Monk NA, Maini PK, Lewis JH. 

Pattern formation by lateral inhibition with feedback: a mathematical model of delta-notch intercellular signalling. J. Theor. Biol. 183, 429–446. ( 10.1006/jtbi.1996.0233)35.Ubezio B, Blanco RA, Geudens I, Stanchi F, Mathivet T, Jones ML, Ragab A, Bentley K, Gerhardt H. 

Synchronization of endothelial Dll4-Notch dynamics switch blood vessels from branching to expansion. Elife
5, e12167 ( 10.7554/eLife.12167)36.Gerhardt H, et al. 

VEGF guides angiogenic sprouting utilizing endothelial tip cell filopodia. J. Cell Biol. 161, 1163–1177. ( 10.1083/jcb.200302047)37.Nemethova M, Auinger S, Small JV. 

Building the actin cytoskeleton: filopodia contribute to the construction of contractile bundles in the lamella. J. Cell Biol. 180, 1233–1244. ( 10.1083/jcb.200709134)38.Mattila PK, Lappalainen P. 

Filopodia: molecular architecture and cellular functions. Nat. Rev. Mol. Cell Biol. 9, 446–454. ( 10.1038/nrm2406)39.Holt MR, Koffer A. 

Cell motility: proline-rich proteins promote protrusions. Trends Cell Biol.
11, 38–46. ( 10.1016/S0962-8924(00)01876-6)40.Del Toro R, et al. 

Identification and functional analysis of endothelial tip cell-enriched genes. Blood
116, 4025–4033. ( 10.1182/blood-2010-02-270819)41.Bentley K, Gerhardt H, Bates PA. 

Agent-based simulation of notch-mediated tip cell selection in angiogenic sprout initialisation. J. Theor. Biol. 250, 25–36. ( 10.1016/j.jtbi.2007.09.015)42.Dewey J.

The reflex arc concept in psychology. Psychol. Rev. 3, 357–370. ( 10.1037/h0070405)43.Piaget J.

The mechanisms of perception. Abingdon on Thames, UK: Routledge.44.Ballard DH.

Active perception. In Encyclopedia of neuroscience, pp. 31–37. Cambridge, MA: Academic Press.45.Pulvermüller F, Fadiga L. 

Active perception: sensorimotor circuits as a cortical basis for language. Nat. Rev. Neurosci. 11, 351–360. ( 10.1038/nrn2811)46.Bajcsy R.

Active perception and exploratory robotics. In Robots and biological systems: towards a new bionics? pp. 3–20. Berlin, Germany: Springer.47.van Duijn M.

Principles of minimal cognition: casting cognition as sensorimotor coordination. Adapt. Behav. 14, 157–170. ( 10.1177/105971230601400207)48.Artificial Life 14:Proc. 14th International Conference on the Synthesis and Simulation of Living Systems49.Bentley K, Mariggi G, Gerhardt H, Bates PA. 

Tipping the balance: robustness of tip cell selection, migration and fusion in angiogenesis. PLoS Comput. Biol. 5, e1000549 ( 10.1371/journal.pcbi.1000549)50.Jakobsson L, et al. 

Endothelial cells dynamically compete for the tip cell position during angiogenic sprouting. Nat. Cell Biol. 12, 943–953. ( 10.1038/ncb2103)51.Bentley K, et al. 

The role of differential VE-cadherin dynamics in cell rearrangement during angiogenesis. Nat. Cell Biol. 16, 309–321. ( 10.1038/ncb2926)52.Arima S, et al. 

Angiogenic morphogenesis driven by dynamic and heterogeneous collective endothelial cell movement. Development
138, 4763–4776. ( 10.1242/dev.068023)53.Savill NJ, Merks RMH. 

The cellular Potts model in biomedicine. In Single-cell-based models in biology and medicine
(eds KA Rejniak, A Anderson, M Chaplain), pp. 137–150. Basel, Switzerland: Birkhäuser.54.Graner F, Glazier JA. 

Simulation of biological cell sorting using two-dimensional extended Potts model. Phys. Rev. Lett. 69, 2013–2016. ( 10.1103/PhysRevLett.70.694)55.Steinberg MS.

Adhesion-guided multicellular assembly: a commentary upon the postulates, real and imagined, of the differential adhesion hypothesis, with special attention to computer simulations of cell sorting. J. Theor. Biol. 55, 431–443. ( 10.1016/S0022-5193(75)80091-9)56.Foty RA, Steinberg MS. 

The differential adhesion hypothesis: a direct evaluation. Dev. Biol. 278, 255–263. ( 10.1016/j.ydbio.2004.11.012)57.Gavard J, Gutkind JS. 

VEGF controls endothelial-cell permeability by promoting the beta-arrestin-dependent endocytosis of VE-cadherin. Nat. Cell Biol. 8, 1223–1234. ( 10.1038/ncb1486)58.Boas SEM, Merks RMH. 

Tip cell overtaking occurs as a side effect of sprouting in computational models of angiogenesis. BMC Syst. Biol. 9, 86 ( 10.1186/s12918-015-0230-7)59.Jakobsson L, Bentley K, Gerhardt H. 

VEGFRs and Notch: a dynamic collaboration in vascular patterning. Biochem. Soc. Trans. 37, 1233–1236. ( 10.1042/BST0371233)60.Beets K, Huylebroeck D, Moya IM, Umans L, Zwijsen A. 

Robustness in angiogenesis: Notch and BMP shaping waves. Trends Genet.
29, 140–149. ( 10.1016/j.tig.2012.11.008)61.2+in vivo62.Costa G, Harrington K, Lovegrove H, Page D, Chakravartula S, Bentley K, Herbert S. 

Asymmetric division coordinates collective cell migration in angiogenesis. Nat. Cell Biol. 18, 1292–1301. ( 10.1038/ncb3443)63.Kim J, Oh WJ, Gaiano N, Yoshida Y, Gu C. 

Semaphorin 3E-Plexin-D1 signaling regulates VEGF function in developmental angiogenesis via a feedback mechanism. Genes Dev.
25, 1399–1411. ( 10.1101/gad.2042011)64.Venkatraman L, Regan ER, Bentley K. 

Time to decide? Dynamical analysis predicts partial tip/stalk patterning states arise during angiogenesis. PLoS ONE
11, e0166489 ( 10.1371/journal.pone.0166489)65.Li R.

The art of choreographing asymmetric cell division. Dev. Cell. 25, 439–450. ( 10.1016/j.devcel.2013.05.003)66.Akanuma T, Chen C, Sato T, Merks RMH, Sato TN. 

Memory of cell shape biases stochastic fate decision-making despite mitotic rounding. Nat. Commun. 7, 11963 ( 10.1038/ncomms11963)67.Koltowska K, Lagendijk AK, Pichol-Thievend C, Fischer JC, Francois M, Ober EA, Yap AS, Hogan BM. 

VEGFC regulates bipotential precursor division and Prox1 expression to promote lymphatic identity in zebrafish. Cell Rep. 13, 1828–1841. ( 10.1016/j.celrep.2015.10.055)68.Neumann M, Affolter M. 

Remodelling epithelial tubes through cell rearrangements: from cells to molecules. EMBO Rep.
7, 36–40. ( 10.1038/sj.embor.7400597)69.Keller R.

Shaping the vertebrate body plan by polarized embryonic cell movements. Science
298, 1950–1954. ( 10.1126/science.1079478)70.Drosophila71.Cruys B, et al. 

Glycolytic regulation of cell rearrangement in angiogenesis. Nat. Commun. 7, 12240 ( 10.1038/ncomms12240)72.Shimojo H, Ohtsuka T, Kageyama R. 

Oscillations in Notch signaling regulate maintenance of neural progenitors. Neuron
58, 52–64. ( 10.1016/j.neuron.2008.02.014)73.Green JBA, Davidson LA. 

Convergent extension and the hexahedral cell. Nat. Cell Biol. 9, 1010–1015. ( 10.1038/ncb438)74.Jain RK.

Antiangiogenesis strategies revisited: from starving tumors to alleviating hypoxia. Cancer Cell
26, 605–622. ( 10.1016/j.ccell.2014.10.006)75.Carmeliet P, Jain RK. 

Principles and mechanisms of vessel normalization for cancer and other angiogenic diseases. Nat. Rev. Drug Discov. 10, 417–427. ( 10.1038/nrd3455)76.Murphy PA, Kim TN, Lu G, Bollen AW, Schaffer CB, Wang RA. 

Notch4 normalization reduces blood vessel size in arteriovenous malformations. Sci. Transl. Med. 4, 117ra8. ( 10.1126/scitranslmed.3002670)77.Ridgway J, et al. 

Inhibition of Dll4 signalling inhibits tumour growth by deregulating angiogenesis. Nature
444, 1083–1087. ( 10.1038/nature05313)78.Bentley K, Jones M, Cruys B. 

Predicting the future: towards symbiotic computational and experimental angiogenesis research. Exp. Cell Res. 319, 1240–1246. ( 10.1016/j.yexcr.2013.02.001)79.Lewis J.

From signals to patterns: space, time, and mathematics in developmental biology. Science
322, 399–403. ( 10.1126/science.1166154)80.Regan ER, Aird WC. 

Dynamical systems approach to endothelial heterogeneity. Circ. Res. 111, 110–130. ( 10.1161/CIRCRESAHA.111.261701)81.Zambrano S, De Toma I, Piffer A, Bianchi ME, Agresti A. 

NF-κB oscillations translate into functionally related patterns of gene expression. Elife
5, e09100 ( 10.7554/eLife.09100)82.Levine JH, Lin Y, Elowitz MB. 

Functional roles of pulsing in genetic circuits. Science
342, 1193–1200. ( 10.1126/science.1239999)

## Associated Data

## Supplementary Materials

## Bibliography

- {{cite key="RSTB20150522C1" doi="10.7554/eLife.13212" pmid="26910011" label="1." text="1."}}  (2016). Kur E, Kim J, Tata A, Comin CH, Harrington KI, Costa LdaF, Bentley K, Gu C. 
2016. 
Temporal modulation of collective cell behavior controls vascular network topology. Elife
5, e13212 ( 10.7554/eLife.13212)
- {{cite key="RSTB20150522C2" doi="10.1146/annurev.med.57.121304.131306" pmid="16409133" label="2." text="2."}}  (2006). Folkman J.
2006. 
Angiogenesis. Annu. Rev. Med. 57, 1–18. ( 10.1146/annurev.med.57.121304.131306)
- {{cite key="RSTB20150522C3" doi="10.1016/j.devcel.2009.01.015" pmid="19217422" label="3." text="3."}}  (2009). Phng LK, Gerhardt H. 
2009. 
Angiogenesis: a team effort coordinated by Notch. Dev. Cell. 16, 196–208. ( 10.1016/j.devcel.2009.01.015)
- {{cite key="RSTB20150522C4" doi="10.1016/j.cell.2011.08.039" pmid="21925313" label="4." text="4."}}  (2011). Potente M, Gerhardt H, Carmeliet P. 
2011. 
Basic and therapeutic aspects of angiogenesis. Cell
146, 873–887. ( 10.1016/j.cell.2011.08.039)
- {{cite key="RSTB20150522C5" doi="10.1038/nature04478" pmid="16355210" label="5." text="5."}}  (2005). Carmeliet P.
2005. 
Angiogenesis in life, disease and medicine. Nature
438, 932–936. ( 10.1038/nature04478)
- {{cite key="RSTB20150522C6" doi="10.1038/35025220" pmid="11001068" label="6." text="6."}}  (2000). Carmeliet P, Jain RK. 
2000. 
Angiogenesis in cancer and other diseases. Nature
407, 249–257. ( 10.1038/35025220)
- {{cite key="RSTB20150522C7" doi="10.1038/nature09917" pmid="21499261" label="7." text="7."}}  (2011). Guarani V, et al. 
2011. 
Acetylation-dependent regulation of endothelial Notch signalling by the SIRT1 deacetylase. Nature
473, 234–238. ( 10.1038/nature09917)
- {{cite key="RSTB20150522C8" doi="10.1038/nrn1177" pmid="12894240" label="8." text="8."}}  (2003). Hastings MH, Reddy AB, Maywood ES. 
2003. 
A clockwork web: circadian timing in brain and periphery, in health and disease. Nat. Rev. Neurosci. 4, 649–661. ( 10.1038/nrn1177)
- {{cite key="RSTB20150522C9" doi="10.1038/nature00965" pmid="12198538" label="9." text="9."}}  (2002). Reppert SM, Weaver DR. 
2002. 
Coordination of circadian timing in mammals. Nature
418, 935–941. ( 10.1038/nature00965)
- {{cite key="RSTB20150522C10" doi="10.1038/nrg1633" pmid="15951747" label="10." text="10."}}  (2005). Bell-Pedersen D, Cassone VM, Earnest DJ, Golden SS, Hardin PE, Thomas TL, Zoran MJ. 
2005. 
Circadian rhythms from multiple oscillators: lessons from diverse organisms. Nat. Rev. Genet. 6, 544–556. ( 10.1038/nrg1633)
- {{cite key="RSTB20150522C11" doi="10.1371/journal.pbio.0050150" pmid="17535112" label="11." text="11."}}  (2007). Giudicelli F, Ozbudak EM, Wright GJ, Lewis J. 
2007. 
Setting the tempo in development: an investigation of the zebrafish somite clock mechanism. PLoS Biol.
5, e150 ( 10.1371/journal.pbio.0050150)
- {{cite key="RSTB20150522C12" doi="10.1038/35044091" pmid="11100729" label="12." text="12."}}  (2000). Jiang YJ, Aerne BL, Smithers L, Haddon C, Ish-Horowicz D, Lewis J. 
2000. 
Notch signalling and the synchronization of the somite segmentation clock. Nature
408, 475–479. ( 10.1038/35044091)
- {{cite key="RSTB20150522C13" doi="10.1016/j.gde.2004.06.014" pmid="15261657" label="13." text="13."}}  (2004). Giudicelli F, Lewis J. 
2004. 
The vertebrate segmentation clock. Curr. Opin. Genet. Dev. 14, 407–414. ( 10.1016/j.gde.2004.06.014)
- {{cite key="RSTB20150522C14" doi="10.1152/physrev.00029.2011" pmid="22811430" label="14." text="14."}}  (2012). Leybaert L, Sanderson MJ. 
2012. 
Intercellular Ca2+ waves: mechanisms and function. Physiol. Rev. 92, 1359–1392. ( 10.1152/physrev.00029.2011)
- {{cite key="RSTB20150522C15" doi="10.1038/nature01259" pmid="12432409" label="15." text="15."}}  (2002). Goldbeter A.
2002. 
Computational approaches to cellular rhythms. Nature
420, 238–245. ( 10.1038/nature01259)
- {{cite key="RSTB20150522C16" doi="10.1038/nrm1838" pmid="16482094" label="16." text="16."}}  (2006). Kholodenko B.
2006. 
Cell-signalling dynamics in time and space. Nat. Rev. Mol. Cell Biol. 7, 165–176. ( 10.1038/nrm1838)
- {{cite key="RSTB20150522C17" doi="10.1126/scisignal.2005077" pmid="24692594" label="17." text="17."}}  (2014). Doupé DP, Perrimon N. 
2014. 
Visualizing and manipulating temporal signaling dynamics with fluorescence-based tools. Sci. Signal. 7, re1. ( 10.1126/scisignal.2005077)
- {{cite key="RSTB20150522C18" doi="10.1101/pdb.top119" pmid="21724823" label="18." text="18."}}  (2011). Godinho L.
2011. 
Live imaging of zebrafish development. Cold Spring Harb. Protoc. 6, 770–777. ( 10.1101/pdb.top119)
- {{cite key="RSTB20150522C19" doi="10.1038/nprot.2011.349" pmid="21886101" label="19." text="19."}}  (2011). Palmer GM, Fontanella AN, Shan S, Hanna G, Zhang G, Fraser CL, Dewhirst MW. 
2011. 
In vivo optical molecular imaging and analysis in mice using dorsal window chamber models applied to hypoxia, vasculature and fluorescent reporters. Nat. Pr
- {{cite key="RSTB20150522C20" doi="10.1109/MEMB.2009.931791" pmid="19349248" label="20." text="20."}}  (2009). Qutub A, Gabhann F, Karagiannis E, Vempati P, Popel A. 
2009. 
Multiscale models of angiogenesis. IEEE Eng. Med. Biol. Mag.
28, 14–31. ( 10.1109/MEMB.2009.931791)
- {{cite key="RSTB20150522C21" doi="10.1371/journal.pcbi.1002983" pmid="23555218" label="21." text="21."}}  (2013). Secomb TW, Alberding JP, Hsu R, Dewhirst MW, Pries AR. 
2013. 
Angiogenesis: an adaptive dynamic biological patterning problem. PLoS Comput. Biol. 9, e1002983 ( 10.1371/journal.pcbi.1002983)
- {{cite key="RSTB20150522C22" doi="10.1016/j.jtbi.2006.01.022" pmid="16545398" label="22." text="22."}}  (2006). Bartha K, Rieger H. 
2006. 
Vascular network remodeling via vessel cooption, regression and growth in tumors. J. Theor. Biol. 241, 903–918. ( 10.1016/j.jtbi.2006.01.022)
- {{cite key="RSTB20150522C23" doi="10.1016/j.jtbi.2005.12.022" pmid="16487543" label="23." text="23."}}  (2006). McDougall S, Anderson A, Chaplain M. 
2006. 
Mathematical modelling of dynamic adaptive tumour-induced angiogenesis: clinical implications and therapeutic targeting strategies. J. Theor. Biol. 241, 564–589. ( 10.1016/j.jtbi.2005.12.022)
- {{cite key="RSTB20150522C24" doi="10.1016/j.devcel.2014.03.019" pmid="24780735" label="24." text="24."}}  (2014). Bentley K, Philippides A, Ravasz Regan E. 
2014. 
Do endothelial cells dream of eclectic shape?
Dev. Cell
29, 146–158. ( 10.1016/j.devcel.2014.03.019)
- {{cite key="RSTB20150522C25" doi="10.1039/c5ib00024f" pmid="26158406" label="25." text="25."}}  (2015). Walpole J, Chappell JC, Cluceru JG, Mac Gabhann F, Bautch VL, Peirce SM. 
2015. 
Agent-based model of angiogenesis simulates capillary sprout initiation in multicellular networks. Integr. Biol. (Camb). 7, 987–997. ( 10.1039/c5ib00024f)
- {{cite key="RSTB20150522C26" doi="10.1093/cvr/cvw091" pmid="27142980" label="26." text="26."}}  (2016). Chappell JC, et al. 
2016. 
Flt-1 (VEGFR-1) coordinates discrete stages of blood vessel formation. Cardiovasc. Res. 111, 84–93. ( 10.1093/cvr/cvw091)
- {{cite key="RSTB20150522C27" doi="10.1126/science.1085887" pmid="12869750" label="27." text="27."}}  (2003). Pourquié O.
2003. 
The segmentation clock: converting embryonic time into spatial pattern. Science
301, 328–330. ( 10.1126/science.1085887)
- {{cite key="RSTB20150522C28" doi="10.1038/ncomms10160" pmid="26744078" label="28." text="28."}}  (2016). Yuan L, et al. 
2016. 
A role of stochastic phenotype switching in generating mosaic endothelial cell heterogeneity. Nat. Commun. 7, 10160 ( 10.1038/ncomms10160)
- {{cite key="RSTB20150522C29" doi="10.1016/j.molmed.2006.02.001" pmid="16513423" label="29." text="29."}}  (2006). Sainson RC, Harris AL. 
2006. 
Hypoxia-regulated differentiation: let's step it up a Notch. Trends Mol. Med. 12, 141–143. ( 10.1016/j.molmed.2006.02.001)
- {{cite key="RSTB20150522C30" doi="10.1073/pnas.0611206104" pmid="17296940" label="30." text="30."}}  (2007). Lobov IB, Renard RA, Papadopoulos N, Gale NW, Thurston G, Yancopoulos GD, Wiegand SJ. 
2007. 
Delta-like ligand 4 (Dll4) is induced by VEGF as a negative regulator of angiogenic sprouting. Proc. Natl Acad. Sci. USA
104, 3219–3224. ( 10.1073
- {{cite key="RSTB20150522C31" doi="10.1242/dev.003244" pmid="17251261" label="31." text="31."}}  (2007). Leslie JD, Ariza-McNaughton L, Bermange AL, McAdow R, Johnson SL, Lewis J. 
2007. 
Endothelial signalling by the Notch ligand Delta-like 4 restricts angiogenesis. Development
134, 839–844. ( 10.1242/dev.003244)
- {{cite key="RSTB20150522C32" doi="10.1038/nature05571" pmid="17259973" label="32." text="32."}}  (2007). Hellström M, et al. 
2007. 
Dll4 signalling through Notch1 regulates formation of tip cells during angiogenesis. Nature
445, 776–780. ( 10.1038/nature05571)
- {{cite key="RSTB20150522C33" doi="10.1128/MCB.23.1.14" pmid="12482957" label="33." text="33."}}  (2003). Liu Z-J, Shirakawa T, Li Y, Soma A, Oka M, Dotto GP, Fairman RM, Velazquez OC, Herlyn M. 
2003. 
Regulation of Notch1 and Dll4 by vascular endothelial growth factor in arterial endothelial cells: implications for modulating arteriogenesis a
- {{cite key="RSTB20150522C34" doi="10.1006/jtbi.1996.0233" pmid="9015458" label="34." text="34."}}  (1996). Collier JR, Monk NA, Maini PK, Lewis JH. 
1996. 
Pattern formation by lateral inhibition with feedback: a mathematical model of delta-notch intercellular signalling. J. Theor. Biol. 183, 429–446. ( 10.1006/jtbi.1996.0233)
- {{cite key="RSTB20150522C35" doi="10.7554/eLife.12167" pmid="27074663" label="35." text="35."}}  (2016). Ubezio B, Blanco RA, Geudens I, Stanchi F, Mathivet T, Jones ML, Ragab A, Bentley K, Gerhardt H. 
2016. 
Synchronization of endothelial Dll4-Notch dynamics switch blood vessels from branching to expansion. Elife
5, e12167 ( 10.7554/eLife.12
- {{cite key="RSTB20150522C36" doi="10.1083/jcb.200302047" pmid="12810700" label="36." text="36."}}  (2003). Gerhardt H, et al. 
2003. 
VEGF guides angiogenic sprouting utilizing endothelial tip cell filopodia. J. Cell Biol. 161, 1163–1177. ( 10.1083/jcb.200302047)
- {{cite key="RSTB20150522C37" doi="10.1083/jcb.200709134" pmid="18362182" label="37." text="37."}}  (2008). Nemethova M, Auinger S, Small JV. 
2008. 
Building the actin cytoskeleton: filopodia contribute to the construction of contractile bundles in the lamella. J. Cell Biol. 180, 1233–1244. ( 10.1083/jcb.200709134)
- {{cite key="RSTB20150522C38" doi="10.1038/nrm2406" pmid="18464790" label="38." text="38."}}  (2008). Mattila PK, Lappalainen P. 
2008. 
Filopodia: molecular architecture and cellular functions. Nat. Rev. Mol. Cell Biol. 9, 446–454. ( 10.1038/nrm2406)
- {{cite key="RSTB20150522C39" doi="10.1016/S0962-8924(00)01876-6" pmid="11146297" label="39." text="39."}}  (2001). Holt MR, Koffer A. 
2001. 
Cell motility: proline-rich proteins promote protrusions. Trends Cell Biol.
11, 38–46. ( 10.1016/S0962-8924(00)01876-6)
- {{cite key="RSTB20150522C40" doi="10.1182/blood-2010-02-270819" pmid="20705756" label="40." text="40."}}  (2010). Del Toro R, et al. 
2010. 
Identification and functional analysis of endothelial tip cell-enriched genes. Blood
116, 4025–4033. ( 10.1182/blood-2010-02-270819)
- {{cite key="RSTB20150522C41" doi="10.1016/j.jtbi.2007.09.015" pmid="18028963" label="41." text="41."}}  (2008). Bentley K, Gerhardt H, Bates PA. 
2008. 
Agent-based simulation of notch-mediated tip cell selection in angiogenic sprout initialisation. J. Theor. Biol. 250, 25–36. ( 10.1016/j.jtbi.2007.09.015)
- {{cite key="RSTB20150522C42" doi="10.1037/h0070405" label="42." text="42."}}  (). Dewey J.
1896. 
The reflex arc concept in psychology. Psychol. Rev. 3, 357–370. ( 10.1037/h0070405)
- {{cite key="RSTB20150522C43" label="43." text="43."}}  (2006). Piaget J.
2006. 
The mechanisms of perception. Abingdon on Thames, UK: Routledge.
- {{cite key="RSTB20150522C44" label="44." text="44."}}  (2010). Ballard DH.
2010. 
Active perception. In Encyclopedia of neuroscience, pp. 31–37. Cambridge, MA: Academic Press.
- {{cite key="RSTB20150522C45" doi="10.1038/nrn2811" pmid="20383203" label="45." text="45."}}  (2010). Pulvermüller F, Fadiga L. 
2010. 
Active perception: sensorimotor circuits as a cortical basis for language. Nat. Rev. Neurosci. 11, 351–360. ( 10.1038/nrn2811)
- {{cite key="RSTB20150522C46" label="46." text="46."}}  (1993). Bajcsy R.
1993. 
Active perception and exploratory robotics. In Robots and biological systems: towards a new bionics? pp. 3–20. Berlin, Germany: Springer.
- {{cite key="RSTB20150522C47" doi="10.1177/105971230601400207" label="47." text="47."}}  (2006). van Duijn M.
2006. 
Principles of minimal cognition: casting cognition as sensorimotor coordination. Adapt. Behav. 14, 157–170. ( 10.1177/105971230601400207)
- {{cite key="RSTB20150522C48" label="48." text="48."}}  (2014). Bentley K, Harrington K, Regan E. 
2014. 
Can active perception generate bistability? Heterogeneous collective dynamics and vascular patterning. In Artificial Life 14:Proc. 14th International Conference on the Synthesis and Simulation of Li
- {{cite key="RSTB20150522C49" doi="10.1371/journal.pcbi.1000549" pmid="19876379" label="49." text="49."}}  (2009). Bentley K, Mariggi G, Gerhardt H, Bates PA. 
2009. 
Tipping the balance: robustness of tip cell selection, migration and fusion in angiogenesis. PLoS Comput. Biol. 5, e1000549 ( 10.1371/journal.pcbi.1000549)
- {{cite key="RSTB20150522C50" doi="10.1038/ncb2103" pmid="20871601" label="50." text="50."}}  (2010). Jakobsson L, et al. 
2010. 
Endothelial cells dynamically compete for the tip cell position during angiogenic sprouting. Nat. Cell Biol. 12, 943–953. ( 10.1038/ncb2103)
- {{cite key="RSTB20150522C51" doi="10.1038/ncb2926" pmid="24658686" label="51." text="51."}}  (2014). Bentley K, et al. 
2014. 
The role of differential VE-cadherin dynamics in cell rearrangement during angiogenesis. Nat. Cell Biol. 16, 309–321. ( 10.1038/ncb2926)
- {{cite key="RSTB20150522C52" doi="10.1242/dev.068023" pmid="21965612" label="52." text="52."}}  (2011). Arima S, et al. 
2011. 
Angiogenic morphogenesis driven by dynamic and heterogeneous collective endothelial cell movement. Development
138, 4763–4776. ( 10.1242/dev.068023)
- {{cite key="RSTB20150522C53" label="53." text="53."}}  (2007). Savill NJ, Merks RMH. 
2007. 
The cellular Potts model in biomedicine. In Single-cell-based models in biology and medicine
(eds KA Rejniak, A Anderson, M Chaplain), pp. 137–150. Basel, Switzerland: Birkhäuser.
- {{cite key="RSTB20150522C54" doi="10.1103/PhysRevLett.70.694" pmid="10046374" label="54." text="54."}}  (1992). Graner F, Glazier JA. 
1992. 
Simulation of biological cell sorting using two-dimensional extended Potts model. Phys. Rev. Lett. 69, 2013–2016. ( 10.1103/PhysRevLett.70.694)
- {{cite key="RSTB20150522C55" doi="10.1016/S0022-5193(75)80091-9" pmid="1207170" label="55." text="55."}}  (1975). Steinberg MS.
1975. 
Adhesion-guided multicellular assembly: a commentary upon the postulates, real and imagined, of the differential adhesion hypothesis, with special attention to computer simulations of cell sorting. J. Theor. Biol. 55, 4
- {{cite key="RSTB20150522C56" doi="10.1016/j.ydbio.2004.11.012" pmid="15649477" label="56." text="56."}}  (2005). Foty RA, Steinberg MS. 
2005. 
The differential adhesion hypothesis: a direct evaluation. Dev. Biol. 278, 255–263. ( 10.1016/j.ydbio.2004.11.012)
- {{cite key="RSTB20150522C57" doi="10.1038/ncb1486" pmid="17060906" label="57." text="57."}}  (2006). Gavard J, Gutkind JS. 
2006. 
VEGF controls endothelial-cell permeability by promoting the beta-arrestin-dependent endocytosis of VE-cadherin. Nat. Cell Biol. 8, 1223–1234. ( 10.1038/ncb1486)
- {{cite key="RSTB20150522C58" doi="10.1186/s12918-015-0230-7" pmid="26589386" label="58." text="58."}}  (2015). Boas SEM, Merks RMH. 
2015. 
Tip cell overtaking occurs as a side effect of sprouting in computational models of angiogenesis. BMC Syst. Biol. 9, 86 ( 10.1186/s12918-015-0230-7)
- {{cite key="RSTB20150522C59" doi="10.1042/BST0371233" pmid="19909253" label="59." text="59."}}  (2009). Jakobsson L, Bentley K, Gerhardt H. 
2009. 
VEGFRs and Notch: a dynamic collaboration in vascular patterning. Biochem. Soc. Trans. 37, 1233–1236. ( 10.1042/BST0371233)
- {{cite key="RSTB20150522C60" doi="10.1016/j.tig.2012.11.008" pmid="23279848" label="60." text="60."}}  (2013). Beets K, Huylebroeck D, Moya IM, Umans L, Zwijsen A. 
2013. 
Robustness in angiogenesis: Notch and BMP shaping waves. Trends Genet.
29, 140–149. ( 10.1016/j.tig.2012.11.008)
- {{cite key="RSTB20150522C61" doi="10.7554/eLife.08817" pmid="26588168" label="61." text="61."}}  (2015). Yokota Y, Nakajima H, Wakayama Y, Muto A, Kawakami K, Fukuhara S, Mochizuki N. 
2015. 
Endothelial Ca2+ oscillations reflect VEGFR signaling-regulated angiogenic capacity in vivo. Elife
4, e08817 ( 10.7554/eLife.08817)
- {{cite key="RSTB20150522C62" doi="10.1038/ncb3443" pmid="27870831" label="62." text="62."}}  (2016). Costa G, Harrington K, Lovegrove H, Page D, Chakravartula S, Bentley K, Herbert S. 
2016. 
Asymmetric division coordinates collective cell migration in angiogenesis. Nat. Cell Biol. 18, 1292–1301. ( 10.1038/ncb3443)
- {{cite key="RSTB20150522C63" doi="10.1101/gad.2042011" pmid="21724832" label="63." text="63."}}  (2011). Kim J, Oh WJ, Gaiano N, Yoshida Y, Gu C. 
2011. 
Semaphorin 3E-Plexin-D1 signaling regulates VEGF function in developmental angiogenesis via a feedback mechanism. Genes Dev.
25, 1399–1411. ( 10.1101/gad.2042011)
- {{cite key="RSTB20150522C64" doi="10.1371/journal.pone.0166489" pmid="27846305" label="64." text="64."}}  (2016). Venkatraman L, Regan ER, Bentley K. 
2016. 
Time to decide? Dynamical analysis predicts partial tip/stalk patterning states arise during angiogenesis. PLoS ONE
11, e0166489 ( 10.1371/journal.pone.0166489)
- {{cite key="RSTB20150522C65" doi="10.1016/j.devcel.2013.05.003" pmid="23763946" label="65." text="65."}}  (2013). Li R.
2013. 
The art of choreographing asymmetric cell division. Dev. Cell. 25, 439–450. ( 10.1016/j.devcel.2013.05.003)
- {{cite key="RSTB20150522C66" doi="10.1038/ncomms11963" pmid="27349214" label="66." text="66."}}  (2016). Akanuma T, Chen C, Sato T, Merks RMH, Sato TN. 
2016. 
Memory of cell shape biases stochastic fate decision-making despite mitotic rounding. Nat. Commun. 7, 11963 ( 10.1038/ncomms11963)
- {{cite key="RSTB20150522C67" doi="10.1016/j.celrep.2015.10.055" pmid="26655899" label="67." text="67."}}  (2015). Koltowska K, Lagendijk AK, Pichol-Thievend C, Fischer JC, Francois M, Ober EA, Yap AS, Hogan BM. 
2015. 
VEGFC regulates bipotential precursor division and Prox1 expression to promote lymphatic identity in zebrafish. Cell Rep. 13, 1828–1841
- {{cite key="RSTB20150522C68" doi="10.1038/sj.embor.7400597" pmid="16391535" label="68." text="68."}}  (2006). Neumann M, Affolter M. 
2006. 
Remodelling epithelial tubes through cell rearrangements: from cells to molecules. EMBO Rep.
7, 36–40. ( 10.1038/sj.embor.7400597)
- {{cite key="RSTB20150522C69" doi="10.1126/science.1079478" pmid="12471247" label="69." text="69."}}  (2002). Keller R.
2002. 
Shaping the vertebrate body plan by polarized embryonic cell movements. Science
298, 1950–1954. ( 10.1126/science.1079478)
- {{cite key="RSTB20150522C70" doi="10.1681/ASN.2004090729" pmid="15647336" label="70." text="70."}}  (2005). Jung AC, Denholm B, Skaer H, Affolter M. 
2005. 
Renal tubule development in Drosophila: a closer look at the cellular level. J. Am. Soc. Nephrol. 16, 322–328. ( 10.1681/ASN.2004090729)
- {{cite key="RSTB20150522C71" doi="10.1038/ncomms12240" pmid="27436424" label="71." text="71."}}  (2016). Cruys B, et al. 
2016. 
Glycolytic regulation of cell rearrangement in angiogenesis. Nat. Commun. 7, 12240 ( 10.1038/ncomms12240)
- {{cite key="RSTB20150522C72" doi="10.1016/j.neuron.2008.02.014" pmid="18400163" label="72." text="72."}}  (2008). Shimojo H, Ohtsuka T, Kageyama R. 
2008. 
Oscillations in Notch signaling regulate maintenance of neural progenitors. Neuron
58, 52–64. ( 10.1016/j.neuron.2008.02.014)
- {{cite key="RSTB20150522C73" doi="10.1038/ncb438" pmid="17762892" label="73." text="73."}}  (2007). Green JBA, Davidson LA. 
2007. 
Convergent extension and the hexahedral cell. Nat. Cell Biol. 9, 1010–1015. ( 10.1038/ncb438)
- {{cite key="RSTB20150522C74" doi="10.1016/j.ccell.2014.10.006" pmid="25517747" label="74." text="74."}}  (2014). Jain RK.
2014. 
Antiangiogenesis strategies revisited: from starving tumors to alleviating hypoxia. Cancer Cell
26, 605–622. ( 10.1016/j.ccell.2014.10.006)
- {{cite key="RSTB20150522C75" doi="10.1038/nrd3455" pmid="21629292" label="75." text="75."}}  (2011). Carmeliet P, Jain RK. 
2011. 
Principles and mechanisms of vessel normalization for cancer and other angiogenic diseases. Nat. Rev. Drug Discov. 10, 417–427. ( 10.1038/nrd3455)
- {{cite key="RSTB20150522C76" doi="10.1126/scitranslmed.3002670" pmid="22261032" label="76." text="76."}}  (2012). Murphy PA, Kim TN, Lu G, Bollen AW, Schaffer CB, Wang RA. 
2012. 
Notch4 normalization reduces blood vessel size in arteriovenous malformations. Sci. Transl. Med. 4, 117ra8. ( 10.1126/scitranslmed.3002670)
- {{cite key="RSTB20150522C77" doi="10.1038/nature05313" pmid="17183323" label="77." text="77."}}  (2006). Ridgway J, et al. 
2006. 
Inhibition of Dll4 signalling inhibits tumour growth by deregulating angiogenesis. Nature
444, 1083–1087. ( 10.1038/nature05313)
- {{cite key="RSTB20150522C78" doi="10.1016/j.yexcr.2013.02.001" pmid="23415766" label="78." text="78."}}  (2013). Bentley K, Jones M, Cruys B. 
2013. 
Predicting the future: towards symbiotic computational and experimental angiogenesis research. Exp. Cell Res. 319, 1240–1246. ( 10.1016/j.yexcr.2013.02.001)
- {{cite key="RSTB20150522C79" doi="10.1126/science.1166154" pmid="18927385" label="79." text="79."}}  (2008). Lewis J.
2008. 
From signals to patterns: space, time, and mathematics in developmental biology. Science
322, 399–403. ( 10.1126/science.1166154)
- {{cite key="RSTB20150522C80" doi="10.1161/CIRCRESAHA.111.261701" pmid="22723222" label="80." text="80."}}  (2012). Regan ER, Aird WC. 
2012. 
Dynamical systems approach to endothelial heterogeneity. Circ. Res. 111, 110–130. ( 10.1161/CIRCRESAHA.111.261701)
- {{cite key="RSTB20150522C81" doi="10.7554/eLife.09100" pmid="26765569" label="81." text="81."}}  (2016). Zambrano S, De Toma I, Piffer A, Bianchi ME, Agresti A. 
2016. 
NF-κB oscillations translate into functionally related patterns of gene expression. Elife
5, e09100 ( 10.7554/eLife.09100)
- {{cite key="RSTB20150522C82" doi="10.1126/science.1239999" pmid="24311681" label="82." text="82."}}  (2013). Levine JH, Lin Y, Elowitz MB. 
2013. 
Functional roles of pulsing in genetic circuits. Science
342, 1193–1200. ( 10.1126/science.1239999)
