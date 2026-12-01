---
title: "Rules of collective migration: from the wildebeest to the neural crest"
year: "2020"
doi: "10.1098/rstb.2019.0387"
source_format: "xml"
source_path: "levin_archive/papers/2020AdamRulesOfCollectiveMigrationFromTheWildebeestTo.xml"
quality: "ok"
quality_reasons: ""
---

# Rules of collective migration: from the wildebeest to the neural crest

## Abstract

Collective migration, the movement of groups in which individuals affect the behaviour of one another, occurs at practically every scale, from bacteria up to whole species' populations. Universal principles of collective movement can be applied at all levels. In this review, we will describe the rules governing collective motility, with a specific focus on the neural crest, an embryonic stem cell population that undergoes extensive collective migration during development. We will discuss how the underlying principles of individual cell behaviour, and those that emerge from a supracellular scale, can explain collective migration.

This article is part of the theme issue ‘Multi-scale analysis and modelling of collective migration in biological systems’.

## Collective migration

The annual migration of the great wildebeest in the Serengeti, a group of malignant cancer cells escaping into a blood vessel, bacteria swarming over solid surfaces to produce a biofilm: all of these are examples of collective behaviour, which refers to the phenomenon that an individual unit's actions are dominated by the influence of others. More specifically, these are all examples of collective migration, which is defined by the movement of groups whereby individuals both move in concert with one another and affect each other's behaviour. This differs from individual migration, whereby movement is undertaken solitarily, and individuals do not influence each other. The interactions between individuals migrating collectively leads to emergent behaviour. For instance, birds show patterns of movement that are only achieved when they are part of a flock [{{cite key="RSTB20190387C1" doi="10.1098/rstb.2017.0009" pmid="29581394" label="1." text="1."}}], and swarming bacteria perform large-scale swirling and streaming motions which are not seen during individual bacterial migration (which instead, move by swimming) [{{cite key="RSTB20190387C2" doi="10.1038/nature20817" pmid="28114301" label="2." text="2."}},{{cite key="RSTB20190387C3" doi="10.1038/nrmicro2405" pmid="20694026" label="3." text="3."}}].

Collective migration can offer distinct advantages over solitary migration. The swarming behaviour of bacteria, whereby movement of multicellular bacterial aggregates is powered by rotating flagella, optimizes the search for nutrients and other necessary resources [{{cite key="RSTB20190387C4" doi="10.1038/ncomms9396" pmid="26403719" label="4." text="4."}}]. Most invasive cancers infiltrate collectively [{{cite key="RSTB20190387C5" doi="10.1038/ncb2548" pmid="22854810" label="5." text="5."}}], which defines malignant function, and cancer aggression is likened more to collective cell migration than to single-cell migration [{{cite key="RSTB20190387C6" doi="10.1038/nrc1075" pmid="12724734" label="6." text="6."}}]. At the other end of the spectrum, animals like the great wildebeest must relocate to new sources of food; their enormous herd size providing protection and a greater chance of survival from predators during their migration. Collective motion also appears as an emergent trait in artificial self-propelled particles [{{cite key="RSTB20190387C7" doi="10.1126/science.1230020" pmid="23371555" label="7." text="7."}}] and other non-living systems. Thus, collective migration is evident at practically all scales (figure 1), in both natural and artificial systems.

The universality of this phenomenon [{{cite key="RSTB20190387C8" label="8." text="8."}}] has led to intense investigation; collective migration has been studied substantially in animals [{{cite key="RSTB20190387C1" doi="10.1098/rstb.2017.0009" pmid="29581394" label="1." text="1."}},{{cite key="RSTB20190387C9" doi="10.1016/j.cub.2008.04.035" pmid="18472424" label="9." text="9."}}], but only comparatively recently in cells. The fact that collective motion is conserved at different scales suggests that there may be common, underlying principles that govern the movement of groups. It has long been noted in animals that there is a remarkable degree of long-range organization that cannot be apparent to each individual, meaning there must be some degree of leadership or communication [{{cite key="RSTB20190387C10" doi="10.1098/rstb.2017.0006" pmid="29581391" label="10." text="10."}}]. Likewise, embryonic morphogenesis involves large-scale tissue movements that presumably require cells to direct one another because communication and influence are necessary to organize large groups.

## Rules for collective migration

Altogether, the combined empirical evidence and computational simulations of collective motion of different entities suggests that three ‘rules’ are sufficient to describe and explain collective movement: repulsion, attraction and alignment (box 1).

Firstly, repulsion, whereby individuals separate to avoiding crossing neighbours, is exhibited between all individuals of the group. Individuals cannot exist in the same space as one another; rather, they are loosely connected. Secondly, the group's cohesion is driven by individuals being attracted to one another, which means that individuals steer towards the average position of neighbours, which ensures that the group migrates collectively rather than individually. Repulsion is finely balanced with attraction to maintain the integrity of the group as a loose collective [{{cite key="RSTB20190387C11" doi="10.1371/journal.pone.0104969" pmid="25181349" label="11." text="11."}}]. Thirdly, the movement of neighbouring individuals is aligned, meaning they coordinate motion and move in the same direction (the average heading of neighbours). For example, starlings decide their orientation from only the six or seven closest birds [{{cite key="RSTB20190387C12" doi="10.1073/pnas.1118633109" pmid="22427355" label="12." text="12."}}]. When neighbour velocities are not aligned, the group becomes disorganized and collective motility is impaired. The ubiquity of these ‘rules’ has led to intense investigation. For example, these principles form the basis of a multiplicity of mathematical models that are used to study collective motion. One of the first simulations of collective motion was an artificial program called Boids, which simulates the flocking behaviour of birds [{{cite key="RSTB20190387C13" doi="10.1145/37402.37406" label="13." text="13."}}]. Since then, the principles of swarm intelligence, the collective behaviour of self-organized systems, has even been employed in artificial intelligence, such as robotics [{{cite key="RSTB20190387C14" label="14." text="14."}}]. In this review, we will focus on how these rules work during collective cell migration, and how they fit with phenomena that emerge at a higher level: that of the whole migratory group.

## Collective cell migration: epithelial versus mesenchymal cells

Collective cell movements underly many developmental and pathological processes including embryonic morphogenesis, wound healing and diseases like cancer invasion [{{cite key="RSTB20190387C15" doi="10.1038/nrm2720" pmid="19546857" label="15." text="15."}},{{cite key="RSTB20190387C16" doi="10.1083/jcb.201508047" pmid="26783298" label="16." text="16."}}]. During collective cell migration, many cells move together, cooperatively and coordinately, in a manner similar to that of animals. To a large degree, the behaviours exhibited depend on the type of cells that are moving: collective migration events can involve epithelial sheets with cells retaining apicobasal polarity markers, including strong, stable intercellular junctions; alternatively, they can involve the cooperative interaction between looser mesenchymal cohorts mediated by transient adherens junctions (figure 2) [{{cite key="RSTB20190387C16" doi="10.1083/jcb.201508047" pmid="26783298" label="16." text="16."}}].

Epithelia are normally quiescent, with cells ‘jammed’ in their respective positions, lacking the energy to overcome high junctional tension. Fluidization of the tissue via an unjamming transition in which tension is reduced [{{cite key="RSTB20190387C17" doi="10.1242/jcs.187922" pmid="27550520" label="17." text="17."}}] permits collective motility of large epithelial groups, such as those cells involved in wound healing [{{cite key="RSTB20190387C18" doi="10.1038/s41567-019-0618-1" pmid="31700525" label="18." text="18."}}] or cells from asthmatic airway epithelium [{{cite key="RSTB20190387C19" doi="10.1038/nmat4357" pmid="26237129" label="19." text="19."}}]. During such large-scale movements, cell adhesion is high, and the group remain tightly bound, and all cells contribute equally to the group's movement [{{cite key="RSTB20190387C20" doi="10.1016/j.devcel.2017.02.003" pmid="28292425" label="20." text="20."}}–{{cite key="RSTB20190387C24" doi="10.1242/jcs.01577" pmid="15585576" label="24." text="24."}}]. For example, leader and follower cells produce protrusions oriented in the direction of migration, and both produce traction forces that pull on the substrate [{{cite key="RSTB20190387C23" doi="10.1038/nphys1269" label="23." text="23."}},{{cite key="RSTB20190387C25" doi="10.1016/j.devcel.2006.02.019" pmid="16678780" label="25." text="25."}}–{{cite key="RSTB20190387C27" doi="10.1038/ncb2917" pmid="24561621" label="27." text="27."}}]. The arrest of cellular monolayers can also be driven by strong cell–cell binding [{{cite key="RSTB20190387C28" doi="10.1073/pnas.1510973112" pmid="26627719" label="28." text="28."}}].

By contrast, mesenchymal cells, such as the mesendoderm (also called the prechordal plate) or neural crest, display front-rear polarity with weaker, more transient cell contacts, which may redirect protrusion formation contributing to the overall directionality [{{cite key="RSTB20190387C16" doi="10.1083/jcb.201508047" pmid="26783298" label="16." text="16."}}]. This allows them to migrate as a loosely connected pack [{{cite key="RSTB20190387C29" doi="10.1016/j.bpj.2012.11.834" pmid="23251032" label="29." text="29."}}]. Mesenchymal migration is, therefore, far more akin to the type of collective motion observed in animals, bacteria and synthesized self-propelled particles than epithelial migration is. Consequently, the three conserved ‘rules’ of collection motion are likely to be more applicable to mesenchymal migration than to epithelial migration.

Surprisingly, the concepts that emerge from the study of cells reveal that the types of interactions, behaviours and movements are like those of collectively moving animals. Repulsion between cells arises as a consequence of the formation of cell–cell contacts between individuals, and it has been observed in the collective migration of mesenchymal cell populations like the neural crest [{{cite key="RSTB20190387C30" doi="10.1038/nature07441" pmid="19078960" label="30." text="30."}}–{{cite key="RSTB20190387C32" doi="10.1016/j.celrep.2019.01.039" pmid="30726733" label="32." text="32."}}], the mesendoderm [{{cite key="RSTB20190387C33" doi="10.1073/pnas.1205870109" pmid="23027928" label="33." text="33."}},{{cite key="RSTB20190387C34" doi="10.1016/j.devcel.2011.10.013" pmid="22169071" label="34." text="34."}}] and cancer cells [{{cite key="RSTB20190387C35" doi="10.1038/ncb2122" pmid="21076414" label="35." text="35."}}–{{cite key="RSTB20190387C37" pmid="13858936" label="37." text="37."}}]. By contrast, in epithelia, repulsion does not occur as cells are tightly held together by strong intercellular junctions.

Group cohesion arises when cells express both a ligand and its receptor. This leads to cells being mutually attracted to each other [{{cite key="RSTB20190387C38" doi="10.1016/j.devcel.2011.10.012" pmid="22118769" label="38." text="38."}},{{cite key="RSTB20190387C39" doi="10.1073/pnas.1815063116" pmid="30782791" label="39." text="39."}}]. For example, *Dictyostelium* amoebae secrete the chemoattractant cyclic AMP (cAMP), which encourages aggregation [{{cite key="RSTB20190387C40" doi="10.1073/pnas.58.3.1152" pmid="4861307" label="40." text="40."}}], whereas mutual cell attraction is not required in epithelial cells because they maintain strong intercellular adhesions which keep them together.

Finally, in all the cases, cell motion is aligned [{{cite key="RSTB20190387C41" doi="10.1016/j.celrep.2016.04.067" pmid="27210753" label="41." text="41."}}–{{cite key="RSTB20190387C43" doi="10.1016/j.ydbio.2013.07.023" pmid="23933171" label="43." text="43."}}]. For instance, *Xenopus* axial mesoderm cells move in the same direction as one another [{{cite key="RSTB20190387C43" doi="10.1016/j.ydbio.2013.07.023" pmid="23933171" label="43." text="43."}}]. Surprisingly little is known about the mechanisms governing cell alignment, despite it being essential for collective motion. In some cases, such as the collective migration of keratinocytes *in vitro*, alignment is partially a consequence of each individual cell responding to growth factor signals, although this also does not totally account for their coordinated alignment [{{cite key="RSTB20190387C44" doi="10.1038/s41467-018-05578-7" pmid="30202009" label="44." text="44."}}]. Likewise, the orientation of daughter cells following mitosis can form locally ordered regions [{{cite key="RSTB20190387C45" doi="10.1039/c3sm52323c" pmid="24623001" label="45." text="45."}}], but this does not explain the aligned motion of non-proliferative cells. Instead, coordination of motion requires direct or indirect communication between cells of the migrating group.

Various models of self-propelled particles and inelastic collisions between particles have demonstrated that collision properties affect alignment [{{cite key="RSTB20190387C46" doi="10.1103/PhysRevLett.104.184502" pmid="20482178" label="46." text="46."}}–{{cite key="RSTB20190387C49" doi="10.1088/1367-2630/10/2/023036" label="49." text="49."}}]. The collision properties of certain malignant cancer cells also mediate the alignment of cell motion. Cells at the edge of the group have more propulsion than those in the centre because they experience less contact inhibition of locomotion—a mechanism of cell repulsion that repels cells away from cell–cell contacts—which leads to edge cells having stronger alignment interactions compared with those at the centre of the cluster [{{cite key="RSTB20190387C50" doi="10.1126/sciadv.aar8483" pmid="30214934" label="50." text="50."}}].

In fibroblasts, cell collision guidance, which refers to the reorientation of cells to one another after collision, is vital for generating long-range alignment patterns in a mechanism that involves suppression of the actomyosin machinery at the cell contact [{{cite key="RSTB20190387C51" doi="10.1038/s41563-019-0504-3" pmid="31659294" label="51." text="51."}}]. A consequence of this behaviour is the generation of an anisotropic extracellular matrix (ECM) [{{cite key="RSTB20190387C51" doi="10.1038/s41563-019-0504-3" pmid="31659294" label="51." text="51."}}], which then feeds back to cell alignment. For instance, contact guidance, which refers to the response of cells to the underlying substrate or hard boundaries, can mediate the orientation of cells [{{cite key="RSTB20190387C52" doi="10.1529/biophysj.108.133116" pmid="18775961" label="52." text="52."}},{{cite key="RSTB20190387C53" doi="10.1242/jcs.00383" pmid="12692189" label="53." text="53."}}]. Thus, mutual alignment between fibroblasts and underlying collagen fibres produces a long-range ordered cell pattern [{{cite key="RSTB20190387C51" doi="10.1038/s41563-019-0504-3" pmid="31659294" label="51." text="51."}},{{cite key="RSTB20190387C54" doi="10.1073/pnas.1707210114" pmid="28784754" label="54." text="54."}}].

The surge of research into collective migration over the past decade has led to various simulations being developed. Computational models that simulate collective cell migration in a variety of morphogenetic processes have also shown that, like for animal migration, repulsion is needed [{{cite key="RSTB20190387C55" doi="10.1016/j.ceb.2016.03.023" pmid="27085004" label="55." text="55."}},{{cite key="RSTB20190387C56" doi="10.1073/pnas.1420068112" pmid="25825752" label="56." text="56."}}]. Likewise, spontaneous emergent coordinated patterns of movement, such as streaming and swirling, arise in models as a consequence of the inherent cellular behaviours involved in contact-dependent repulsion, such as cell repolarization [{{cite key="RSTB20190387C57" doi="10.1038/embor.2012.149" pmid="23059978" label="57." text="57."}}–{{cite key="RSTB20190387C62" doi="10.1038/srep09172" pmid="25779619" label="62." text="62."}}].

Although collective migration can be simulated in various ways, the enormous availability of quantitative biological data on cells means quantitative mathematical models which incorporate experimental values can be of great benefit to understanding the relationship and relative importance of various parameters, such as attraction, repulsion and alignment. The quantitative information from cell dimensions, cell trajectories (such as velocity and persistence) and gene expression are all parameters that can be incorporated into models to test their relative contribution to collective behaviour. For example, quantitative modelling was important in concluding that although aligned fibroblasts are more persistent in their movement, this was insufficient to drive alignment and lead to anisotropic ECM [{{cite key="RSTB20190387C51" doi="10.1038/s41563-019-0504-3" pmid="31659294" label="51." text="51."}}].

Interestingly, many different experimental and theoretical studies have described that directional movement by chemotaxis is enhanced when cells cooperate as a group compared to if they responded as individuals, including neural crest cells, lymphocytes and breast organoids [{{cite key="RSTB20190387C63" doi="10.3791/59226" pmid="31180367" label="63." text="63."}}–{{cite key="RSTB20190387C66" doi="10.1103/PhysRevLett.116.098101" pmid="26991203" label="66." text="66."}}]. Thus, theory and empirical observations have shown that these simple interaction rules are sufficient to generate the mechanisms responsible for emergent group migratory properties and highly efficient collective behaviour [{{cite key="RSTB20190387C1" doi="10.1098/rstb.2017.0009" pmid="29581394" label="1." text="1."}},{{cite key="RSTB20190387C67" doi="10.1039/c4ib00115j" pmid="25056221" label="67." text="67."}}].

## Collective migration of neural crest cells

Many of the cellular mechanisms responsible for controlling these ‘rules’ have been discovered in a model system for collective mesenchymal migration: the neural crest [{{cite key="RSTB20190387C68" doi="10.4161/cam.5.6.18623" pmid="22274714" label="68." text="68."}}]. The neural crest is a multipotent stem cell population of vertebrate embryos. It is initially formed from the ectoderm, at the border of the neural plate. It then delaminates and undergoes extensive migration to colonize the pharyngeal arches on the other side of the embryo, where they contribute to many different tissues (figure 3) [{{cite key="RSTB20190387C69" doi="10.1016/j.ydbio2011.12.041" pmid="22261150" label="69." text="69."}}]. Different subpopulations of neural crest arise from and inhabit different regions along the embryo. For example, the cranial neural crest contributes most of the tissues that make up the craniofacial structures, including bones of the skull, cartilage and connective tissue of the nose and the underlying nerves.

Most neural crest migrate collectively as chains, in streams or as sheets [{{cite key="RSTB20190387C68" doi="10.4161/cam.5.6.18623" pmid="22274714" label="68." text="68."}},{{cite key="RSTB20190387C70" doi="10.1016/j.ydbio.2010.04.010" pmid="20399765" label="70." text="70."}}], in a manner that has been likened to invasive cancers [{{cite key="RSTB20190387C71" doi="10.1159/000348418" pmid="23774755" label="71." text="71."}},{{cite key="RSTB20190387C72" doi="10.1016/j.semcdb.2012.03.010" pmid="22430756" label="72." text="72."}}]. For example, cephalic neural crest cells maintain short and long-range cell–cell interactions [{{cite key="RSTB20190387C73" doi="10.1006/dbio.1998.9082" pmid="9882474" label="73." text="73."}}]. Like other cell types that have the capacity to migrate both collectively and individually, overall movement is faster and more directional when the cells migrate as a group [{{cite key="RSTB20190387C64" doi="10.1016/j.devcel.2010.06.012" pmid="20643349" label="64." text="64."}},{{cite key="RSTB20190387C65" doi="10.1016/j.cub.2014.11.030" pmid="25578904" label="65." text="65."}}], which indicates that interactions between individuals of the group promote directionality [{{cite key="RSTB20190387C73" doi="10.1006/dbio.1998.9082" pmid="9882474" label="73." text="73."}}]. Interestingly, the emergence of improved efficiency of motion in collectives, compared to individuals, is also evident at other scales; collective bacterial swarming is more efficient than solitary swimming [{{cite key="RSTB20190387C4" doi="10.1038/ncomms9396" pmid="26403719" label="4." text="4."}},{{cite key="RSTB20190387C74" doi="10.1016/j.bpj.2010.01.053" pmid="20483315" label="74." text="74."}}]. Similarly, chicks of king penguins, larval damselfish and pigeons all move straighter, faster and via more efficient routes when moving as a group rather than alone [{{cite key="RSTB20190387C1" doi="10.1098/rstb.2017.0009" pmid="29581394" label="1." text="1."}},{{cite key="RSTB20190387C75" doi="10.1016/j.anbehav.2014.04.031" label="75." text="75."}}–{{cite key="RSTB20190387C78" doi="10.1016/j.anbehav.2008.05.022" label="78." text="78."}}].

Repulsion between neural crest cells is mediated through contact inhibition of locomotion (CIL; figure 4*a*), which refers to the phenomenon by which colliding cells repolarize and move away from each other [{{cite key="RSTB20190387C79" doi="10.1007/s00018-015-2090-0" pmid="26585026" label="79." text="79."}},{{cite key="RSTB20190387C80" doi="10.1038/nrm.2016.118" pmid="27677859" label="80." text="80."}}]. CIL is the driving force for the collective cell migration of many different cell types [{{cite key="RSTB20190387C30" doi="10.1038/nature07441" pmid="19078960" label="30." text="30."}},{{cite key="RSTB20190387C80" doi="10.1038/nrm.2016.118" pmid="27677859" label="80." text="80."}}–{{cite key="RSTB20190387C82" doi="10.1016/j.cell.2014.03.045" pmid="24855950" label="82." text="82."}}]. The mechanism by which CIL occurs depends on the type of migratory cohort, but in the case of the neural crest it involves N-cadherin, ephrins and planar cell polarity signalling from sites of cell–cell contact, which leads to high levels of RhoA at the contact and high levels of Rac1 away from the contact [{{cite key="RSTB20190387C30" doi="10.1038/nature07441" pmid="19078960" label="30." text="30."}},{{cite key="RSTB20190387C31" doi="10.1038/s41467-018-05924-9" pmid="30154457" label="31." text="31."}},{{cite key="RSTB20190387C83" doi="10.1016/j.devcel.2015.06.012" pmid="26235046" label="83." text="83."}}]. These small GTPases regulate adhesive forces such that cells pull away from each other [{{cite key="RSTB20190387C84" doi="10.1016/j.devcel.2018.05.003" pmid="29870718" label="84." text="84."}}].

The attraction between neural crest cells is mediated by short-range chemotaxis (also called co-attraction; figure 4*b*). Each cell within the group expresses both chemoattractant, C3a, and its cognate receptor, C3aR, meaning cells are attracted to each other [{{cite key="RSTB20190387C38" doi="10.1016/j.devcel.2011.10.012" pmid="22118769" label="38." text="38."}}]. A balance between the repulsive and attractive mechanisms is essential for collective migration, ensuring the neural crest is maintained as a loosely connected migratory group, which behaves in a fluid-like manner [{{cite key="RSTB20190387C85" doi="10.1083/jcb.201402093" pmid="25002680" label="85." text="85."}}]. When the attraction is too strong, the group fails to move; when repulsion is too strong, the cells disperse away from each other, and migration becomes individualistic rather than collective [{{cite key="RSTB20190387C11" doi="10.1371/journal.pone.0104969" pmid="25181349" label="11." text="11."}},{{cite key="RSTB20190387C38" doi="10.1016/j.devcel.2011.10.012" pmid="22118769" label="38." text="38."}},{{cite key="RSTB20190387C86" doi="10.1083/jcb.201602083" pmid="27241911" label="86." text="86."}}].

Finally, cell tracking and particle image velocimetry has revealed that there is alignment of motion during collective neural crest migration, with neighbouring cells tending to move in the same direction at a similar speed (figure 4*c*) [{{cite key="RSTB20190387C41" doi="10.1016/j.celrep.2016.04.067" pmid="27210753" label="41." text="41."}},{{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}]. The mechanisms governing aligned cell movement are unclear, but likely involve space limitations and the fact that cells are adhered to one another. Also, N-cadherin-dependent adhesion junctions form between colliding cells, meaning that through physical attachment, cell movement is aligned until the repulsion stage is reached [{{cite key="RSTB20190387C79" doi="10.1007/s00018-015-2090-0" pmid="26585026" label="79." text="79."}}]. This is further supported by theoretical and experimental evidence, which shows that the emergence of persistently polarized collective cell movements when they are under confinement can arise from CIL between colliding cells [{{cite key="RSTB20190387C59" doi="10.1098/rsif.2013.0717" pmid="24047876" label="59." text="59."}}]. *Dictyostelium* cell alignment in collective migration is, in part, directed by the induction of a new leading edge from cell–cell contact and the accompanying forward protrusion, which has been called contact activation of locomotion (or contact following of locomotion) [{{cite key="RSTB20190387C39" doi="10.1073/pnas.1815063116" pmid="30782791" label="39." text="39."}},{{cite key="RSTB20190387C87" doi="10.1073/pnas.1807543115" pmid="30275335" label="87." text="87."}}], indicating that the effects of cell collision may be more multifaceted than initially thought.

## Directional collective migration requires external cues

Unlike the motion of some animal groups, like many shoals of fish, or synthetic self-propelled particles, collective cell migration normally displays persistent long-range directionality. However, whereas collective motion emerges from the ‘rules’ outlined above, when cells are confined, overall net displacement does not, because these ‘rules’ alone do not confer front-rear polarity on the group, nor necessarily a mechanism by which to move in a persistently directed manner. This implies that there are mechanisms of guidance. For the neural crest, it is the cell's interaction with the surrounding environment that directs their persistent directional movement. The directionality of neural crest migration is dependent on collective chemotaxis [{{cite key="RSTB20190387C64" doi="10.1016/j.devcel.2010.06.012" pmid="20643349" label="64." text="64."}}], which refers to the movement of a cell group along a gradient of soluble chemical cues. Various chemokines and growth factors have been identified for neural crest migration in different species and subpopulations [{{cite key="RSTB20190387C88" doi="10.1016/j.semcdb.2016.01.031" pmid="26820523" label="88." text="88."}}]. In *Xenopus* and zebrafish, placodal cells, which give rise to structures of the sensory nervous system, secrete the chemokine SDF1 (also called CXCL12), which attracts cranial neural crest cells [{{cite key="RSTB20190387C89" doi="10.1038/ncb2772" pmid="23770678" label="89." text="89."}}]. The neural crest expresses its cognate receptor, CXCR4, causing it to ‘chase’ after the placodes by collective chemotaxis. CIL mediates repulsion between the cell populations, meaning the placodal cells ‘run’ away [{{cite key="RSTB20190387C89" doi="10.1038/ncb2772" pmid="23770678" label="89." text="89."}}]. This ‘chase and run’ mechanism results in the directional movement of both populations. Computational and experimental evidence supports the idea that collective migratory streaming exhibited by the neural crest is an emergent property based on the combined interactions of neural crest cells with each other and with the placodes [{{cite key="RSTB20190387C90" doi="10.1371/journal.pcbi.1007002" pmid="31009457" label="90." text="90."}}]. Chemotaxis similarly mediates the directional migration of most of the other collectively migrating cell populations, including border cells [{{cite key="RSTB20190387C91" doi="10.1016/s0092-8674(01)00502-5" pmid="11595182" label="91." text="91."}}], the posterior lateral line primordium [{{cite key="RSTB20190387C92" doi="10.1073/pnas.252339399" pmid="12444253" label="92." text="92."}}], tracheal cells during branching morphogenesis [{{cite key="RSTB20190387C93" doi="10.1101/gad.6.9.1668" pmid="1325393" label="93." text="93."}},{{cite key="RSTB20190387C94" doi="10.1016/s0092-8674(00)81803-6" pmid="8978613" label="94." text="94."}}] and endothelial cells during angiogenesis [{{cite key="RSTB20190387C95" doi="10.1083/jcb.200302047" pmid="12810700" label="95." text="95."}}]. Non-artificial systems of collective migration also rely on external signals to direct motion; bacterial swarming is a chemotactic response to nutrient gradients, and many animal groups move along food gradients [{{cite key="RSTB20190387C96" doi="10.1086/668600" pmid="23234849" label="96." text="96."}},{{cite key="RSTB20190387C97" doi="10.1126/science.153.3737.708" pmid="4957395" label="97." text="97."}}].

A variety of other mechanisms also play a role during neural crest migration [{{cite key="RSTB20190387C98" doi="10.1146/annurev-genet-120417-031559" pmid="30476447" label="98." text="98."}}]. Repulsive signals, including ephrins, semaphorins, extracellular matrix molecules like versican and the BMP antagonist, DAN, exist between the neural crest to confine them into streams, promoting directional migration and preventing ectopic neural crest invasion [{{cite key="RSTB20190387C86" doi="10.1083/jcb.201602083" pmid="27241911" label="86." text="86."}},{{cite key="RSTB20190387C98" doi="10.1146/annurev-genet-120417-031559" pmid="30476447" label="98." text="98."}}–{{cite key="RSTB20190387C101" doi="10.1002/neu.20326" pmid="17443771" label="101." text="101."}}]. Mechanical signals of mesoderm stiffness are sensed by the overlying neural crest to controls its migration; it can only migrate when the mesoderm is rigid and not when it is soft [{{cite key="RSTB20190387C102" doi="10.1038/nature25742" pmid="29443958" label="102." text="102."}}], meaning both chemical and mechanical signals control collective neural crest migration. Confinement of neural crest cells also promotes directional persistence by optimizing density based on the parameters of CIL and co-attraction [{{cite key="RSTB20190387C86" doi="10.1083/jcb.201602083" pmid="27241911" label="86." text="86."}}]. These mechanisms all work together to regulate neural crest cell migration [{{cite key="RSTB20190387C103" doi="10.1016/j.gde.2019.06.004" pmid="31306988" label="103." text="103."}}], but they are not exclusive to the collective migration of neural crest: sensing of mechanical signals, chemorepellents and confinement also control collective cell migration in other systems [{{cite key="RSTB20190387C104" doi="10.4161/cib.23197" pmid="23750300" label="104." text="104."}}–{{cite key="RSTB20190387C107" doi="10.1038/s41556-017-0012-0" pmid="29269951" label="107." text="107."}}], and external attractive and repulsive cues are easily analogous with collective movement at other scales.

## Supracellular mechanism of collective chemotaxis

At all scales, although the three rules of attraction, repulsion and alignment can generate collective motility, they are insufficient to explain persistent directional collective migration; instead, external signals are required to direct movement. For the neural crest, collective chemotaxis to placodal cells secreting SDF1 is essential in determining directionality [{{cite key="RSTB20190387C64" doi="10.1016/j.devcel.2010.06.012" pmid="20643349" label="64." text="64."}},{{cite key="RSTB20190387C89" doi="10.1038/ncb2772" pmid="23770678" label="89." text="89."}},{{cite key="RSTB20190387C90" doi="10.1371/journal.pcbi.1007002" pmid="31009457" label="90." text="90."}}]. The mechanism by which the cranial neural crest of *Xenopus* and zebrafish undergo collective chemotaxis has been recently elucidated; this shows that the neural crest move by supracellular migration, which is a type of collective migration whereby movement can be better described by the behaviour and activity of the group as a whole rather than by the individuals of which it is comprised [{{cite key="RSTB20190387C108" doi="10.1242/jcs.226142" pmid="30988138" label="108." text="108."}}].

Neural crest cells at the edge of the group are mechanically connected by a multicellular actin cable, seemingly via N-cadherin adherens junctions across cell contacts [{{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}]. The actin cable is associated with the motor protein, non-muscle myosin II, which exerts contractile force synchronously between adjacent cells at the rear of neural crest groups. At the front, contraction is inhibited by neural crest chemoattractants such as SDF1 or PDGF [{{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}]. This contraction forces cells to intercalate forwards from the rear, with a knock-on effect causing those cells in front of them to move forward (figure 5). Overall, this causes cells in the group to flow forward, and they do so with liquid-like behaviour thanks to loose N-cadherin-dependent cell adhesions that are rapidly turned over [{{cite key="RSTB20190387C85" doi="10.1083/jcb.201402093" pmid="25002680" label="85." text="85."}}]. Thus, a physical supracellular mechanism coordinates long-range collective chemotaxis of neural crest cells.

Alongside contractile forces traction forces also contribute to the directed migration of collective chemotaxis. Cells at the free edge have larger protrusions than those in the centre [{{cite key="RSTB20190387C83" doi="10.1016/j.devcel.2015.06.012" pmid="26235046" label="83." text="83."}}], and SDF1 enhances Rac1 activity in leading cells [{{cite key="RSTB20190387C64" doi="10.1016/j.devcel.2010.06.012" pmid="20643349" label="64." text="64."}}], meaning traction forces are higher at the front than anywhere else. High traction at the front and high contraction at the rear likely work together to move the group forward, in a similar way to how single cells move [{{cite key="RSTB20190387C109" doi="10.1126/science.1092053" pmid="14657486" label="109." text="109."}}], therefore, making the cluster act like a ‘supracell’ [{{cite key="RSTB20190387C108" doi="10.1242/jcs.226142" pmid="30988138" label="108." text="108."}}].

## Integrating individual rules with supracellular behaviour

How do the three rules that govern collective cell migration (i.e. attraction, repulsion and alignment) espouse those at the supracellular level? Supracellular contractile forces make neighbouring neural crest cells come closer together (figure 6*a*) [{{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}]. These forces cause cells to intercalate forward from the rear (figure 6*b*, blue cell). This intercalation at the rear of the cluster moves this rear cell forward, increasing the contact with the cell immediately in front of it which was unpolarized (figure 6*b*, yellow cell). This increased contact leads to a CIL response in the front cell favouring its forward polarity (figure 6*c*, yellow cell). This polarized cell will move forward, contacting other cells and inducing the same cycle of polarization by CIL leading to the propagation of a forward wave of movement [{{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}] (figure 6*d*). Interestingly, the movement of edge cells into the middle was also observed and modelled in collective malignant cancer cell chemotaxis [{{cite key="RSTB20190387C50" doi="10.1126/sciadv.aar8483" pmid="30214934" label="50." text="50."}}].

The mechanism of supracellular contractility, therefore, complements the rules of collective motion. In the absence of an actomyosin cable, the neural crest are motile but do not display chemotaxis, which indicates it is required for directed movement but not cluster motility [{{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}]. Supracellular contractility supports co-attraction, by forcing cells to move together. In doing so, colliding cells form cell adherens junctions and often move together before the repulsion phase of CIL. Thus, contractility promotes the alignment of neighbouring cell motion by promoting CIL to generate directed flow. This enhancement of CIL may explain why clusters of neural crest cells are more persistent and directional than cells that move alone [{{cite key="RSTB20190387C64" doi="10.1016/j.devcel.2010.06.012" pmid="20643349" label="64." text="64."}}]. Cell flow is also dependent on the group's low intercellular adhesion strength [{{cite key="RSTB20190387C83" doi="10.1016/j.devcel.2015.06.012" pmid="26235046" label="83." text="83."}},{{cite key="RSTB20190387C85" doi="10.1083/jcb.201402093" pmid="25002680" label="85." text="85."}}]. In support of this idea, mathematical modelling has shown that collective movement can be heavily modulated by changing CIL parameters. Finally, the supracellular polarity of traction forces likely also contributes to aligned cell movement in the group [{{cite key="RSTB20190387C83" doi="10.1016/j.devcel.2015.06.012" pmid="26235046" label="83." text="83."}},{{cite key="RSTB20190387C84" doi="10.1016/j.devcel.2018.05.003" pmid="29870718" label="84." text="84."}}].

The role for supracellular behaviour may be different in other systems. However, similar to the neural crest, the actomyosin network is highly organized across epithelial sheets during wound healing, including a supracellular actomyosin cable at the wound edge that is required for coordination of cell movements and to prevent scarring [{{cite key="RSTB20190387C110" doi="10.1038/ncb3421" pmid="27749820" label="110." text="110."}},{{cite key="RSTB20190387C111" doi="10.1038/s41567-018-0111-2" label="111." text="111."}}].

## Conclusion

There is substantive evidence that repulsion, attraction and alignment are sufficient for the collective movement of animals, and equivalent behaviours have been described for the collective migration of many cell types, especially mesenchymal cells. We are now also beginning to understand the mechanisms by which directed movement emerges. The mechanism of directed migration for the neural crest is supracellular, however, it remains an interesting and open question as to whether supraorganismal behaviour exists. Like in cells, the long-range direction can be imparted through communication between individual animals within a group, and leader and follower individuals can emerge [{{cite key="RSTB20190387C112" doi="10.1016/j.cub.2018.04.044" pmid="30205074" label="112." text="112."}}]. In some animal groups, individuals do not take on specific roles of leaders and followers; instead, directed movement is imparted by each individual knowing how much local food there is [{{cite key="RSTB20190387C112" doi="10.1016/j.cub.2018.04.044" pmid="30205074" label="112." text="112."}}]. Unlike in cells, animals do not have a physical structure that coordinates their directed movement; instead, group awareness and behaviour can emerge when organisms move more quickly in unfavourable environments; this modulation of speed as a function of local conditions allows the group to detect gradients even when any particular individual cannot [{{cite key="RSTB20190387C112" doi="10.1016/j.cub.2018.04.044" pmid="30205074" label="112." text="112."}}]. These individual-to-individual behaviour differences result in fluid-like movement similar to that of supracells, which suggests some collective animal migration may be better understood at the level of the group. And in the case of animals, there is also growing evidence that migratory animals use social cues and that collective factors can shape movement [{{cite key="RSTB20190387C112" doi="10.1016/j.cub.2018.04.044" pmid="30205074" label="112." text="112."}}].

The cellular mechanisms by which alignment arises are also unclear. Although CIL can contribute to cell alignment, whether this is the predominant, or only, mechanism by which alignment occurs is not known. Given alignment only constitutes a portion of the CIL response, it is likely that other methods of cell–cell communication contribute to aligned motion.

## Data accessibility

This article has no additional data.

## Competing interests

We declare we have no competing interests.

## Funding

Work in R.M. laboratory is supported by grants from the Medical Research Council (MR/S007792/1), Biotechnology and Biological Sciences Research Council (M008517) and Wellcome Trust (102489/Z/13/Z).

## References

Berdahl AM, Kao AB, Flack A, Westley PAH, Codling EA, Couzin ID, Dell AI, Biro D. 

Collective animal navigation and migratory culture: from theoretical models to empirical evidence. Phil. Trans. R. Soc. B
373,
20170009 ( 10.1098/rstb.2017.0009)2.Chen C, Liu S, Shi XQ, Chate H, Wu YL. 

Weak synchronization and large-scale collective oscillation in dense bacterial suspensions. Nature
542, 210–214. ( 10.1038/nature20817)3.Kearns DB.

A field guide to bacterial swarming motility. Nat. Rev. Microbiol.
8, 634–644. ( 10.1038/nrmicro2405)4.Ariel G, Rabani A, Benisty S, Partridge JD, Harshey RM, Be'er A. 

Swarming bacteria migrate by Levy Walk. Nat. Commun.
6, 8396 ( 10.1038/ncomms9396)5.Friedl P, Locker J, Sahai E, Segall JE. 

Classifying collective cancer cell invasion. Nat. Cell Biol.
14, 777–783. ( 10.1038/ncb2548)6.Friedl P, Wolf K. 

Tumour-cell invasion and migration: diversity and escape mechanisms. Nat. Rev. Cancer
3, 362–374. ( 10.1038/nrc1075)7.Palacci J, Sacanna S, Steinberg AP, Pine DJ, Chaikin PM. 

Living crystals of light-activated colloidal surfers. Science
339, 936–940. ( 10.1126/science.1230020)8.Vicsek T.

Universal patterns of collective motion from minimal models of flocking. In SASO 2008: Proc. 2nd IEEE Int. Conf. on Self-Adaptive and Self-Organizing Systems, Venice, Italy, 20–24 October, pp. 3–11. New York, NY: IEEE.9.Bazazi S, Buhl J, Hale JJ, Anstey ML, Sword GA, Simpson SJ, Couzin ID. 

Collective motion and cannibalism in locust migratory bands. Curr. Biol.
18, 735–739. ( 10.1016/j.cub.2008.04.035)10.Strandburg-Peshkin A, Papageorgiou D, Crofoot MC, Farine DR. 

Inferring influence and leadership in moving animal groups. Phil. Trans. R. Soc. B
373, 20170006 ( 10.1098/rstb.2017.0006)11.Woods ML, Carmona-Fontaine C, Barnes CP, Couzin ID, Mayor R, Page KM. 

Directional collective cell migration emerges as a property of cell interactions. PLoS ONE
9, e104969 ( 10.1371/journal.pone.0104969)12.Bialek W, Cavagna A, Giardina I, Mora T, Silvestri E, Viale M, Walczak AM. 

Statistical mechanics for natural flocks of birds. Proc. Natl Acad. Sci. USA
109, 4786–4791. ( 10.1073/pnas.1118633109)13.Reynolds CW.

Flocks, herds and schools: a distributed behavioral model. ACM SIGGRAPH Comput. Graph.
21, 25–34. ( 10.1145/37402.37406)14.Beni G, Wang J. 

Swarm intelligence in cellular robotic systems. In Robots and biological systems: towards a new bionics? (eds Dario P, Sandini G, Aebischer P), pp. 703–712. Berlin, Germany: Springer.15.Friedl P, Gilmour D. 

Collective cell migration in morphogenesis, regeneration and cancer. Nat. Rev. Mol. Cell Biol.
10, 445–457. ( 10.1038/nrm2720)16.Scarpa E, Mayor R. 

Collective cell migration in development. J. Cell Biol.
212, 143–155. ( 10.1083/jcb.201508047)17.Park JA, Atia L, Mitchel JA, Fredberg JJ, Butler JP. 

Collective migration and cell jamming in asthma, cancer and development. J. Cell Sci.
129, 3375–3383. ( 10.1242/jcs.187922)18.Tetley RJ, Staddon MF, Heller D, Hoppe A, Banerjee S, Mao Y. 

Tissue fluidity promotes epithelial wound healing. Nat. Phys.
15, 1195–1203. ( 10.1038/s41567-019-0618-1)19.Park JA, et al. 

Unjamming and cell shape in the asthmatic airway epithelium. Nat. Mater.
14, 1040 ( 10.1038/nmat4357)20.Barlan K, Cetera M, Horne-Badovinac S. 

Fat2 and Lar define a basally localized planar signaling system controlling collective cell migration. Dev. Cell
40, 467–477. ( 10.1016/j.devcel.2017.02.003)21.Drosophila22.Drosophila23.Trepat X, Wasserman MR, Angelini TE, Millet E, Weitz DA, Butler JP, Fredberg JJ. 

Physical forces during collective cell migration. Nat. Phys.
5, 426–430. ( 10.1038/nphys1269)24.Farooqui R, Fenteany G. 

Multiple rows of cells behind an epithelial wound edge extend cryptic lamellipodia to collectively drive cell-sheet movement. J. Cell Sci.
118, 51–63. ( 10.1242/jcs.01577)25.Haas P, Gilmour D. 

Chemokine signaling mediates self-organizing tissue migration in the zebrafish lateral line. Dev. Cell
10, 673–680. ( 10.1016/j.devcel.2006.02.019)26.Drosophila27.Reffay M, Parrini MC, Cochet-Escartin O, Ladoux B, Buguin A, Coscoy S, Amblard F, Camonis J, Silberzan P. 

Interplay of RhoA and mechanical forces in collective cell migration driven by leader cells. Nat. Cell Biol.
16, 217 ( 10.1038/ncb2917)28.Garcia S, Hannezo E, Elgeti J, Joanny JF, Silberzan P, Gov NS. 

Physics of active jamming during collective cellular motion in a monolayer. Proc. Natl Acad. Sci. USA
112, 15 314–15 319. ( 10.1073/pnas.1510973112)29.Vedel S, Tay S, Johnston DM, Bruus H, Quake SR. 

Migration of cells in a social context. Biophys. J.
104, 147A ( 10.1016/j.bpj.2012.11.834)30.Carmona-Fontaine C, Matthews HK, Kuriyama S, Moreno M, Dunn GA, Parsons M, Stern CD, Mayor R. 

Contact inhibition of locomotion in vivo controls neural crest directional migration. Nature
456, 957–961. ( 10.1038/nature07441)31.Yoon J, Hwang YS, Lee M, Sun J, Cho HJ, Knapik L, Daar IO. 

TBC1d24-ephrinB2 interaction regulates contact inhibition of locomotion in neural crest cell migration. Nat. Commun.
9, 3491 ( 10.1038/s41467-018-05924-9)32.In vivo33.Dumortier JG, Martin S, Meyer D, Rosa FM, David NB. 

Collective mesendoderm migration relies on an intrinsic directionality signal transmitted through cell contacts. Proc. Natl Acad. Sci. USA
109, 16 945–16 950. ( 10.1073/pnas.1205870109)34.Weber GF, Bjerke MA, DeSimone DW. 

A mechanoresponsive cadherin-keratin complex directs polarized protrusive behavior and collective cell migration. Dev. Cell
22, 104–115. ( 10.1016/j.devcel.2011.10.013)35.Astin JW, Batson J, Kadir S, Charlet J, Persad RA, Gillatt D, Oxley JD, Nobes CD. 

Competition amongst Eph receptors regulates contact inhibition of locomotion and invasiveness in prostate cancer cells. Nat. Cell Biol.
12, 1194 ( 10.1038/ncb2122)36.Batson J, MacCarthy-Morrogh L, Archer A, Tanton H, Nobes CD. 

EphA receptors regulate prostate cancer cell dissemination through Vav2-RhoA mediated cell–cell repulsion. Biol. Open
3, 453–462. ( 10.1242/bio.20146601)37.Abercrombie M, Ambrose EJ. 

Surface properties of cancer cells - a review. Cancer Res.
22, 525.38.Carmona-Fontaine C, Theveneau E, Tzekou A, Tada M, Woods M, Page KM, Parsons M, Lambris JD, Mayor R. 

Complement fragment C3a controls mutual cell attraction during collective cell migration. Dev. Cell
21, 1026–1037. ( 10.1016/j.devcel.2011.10.012)39.Fujimori T, Nakajima A, Shimada N, Sawai S. 

Tissue self-organization based on collective cell migration by contact activation of locomotion and chemotaxis. Proc. Natl Acad. Sci. USA
116, 4291–4296. ( 10.1073/pnas.1815063116)40.Konijn TM, Vandemee JG, Bonner JT, Barkley DS. 

Acrasin activity of adenosine-3′, 5′-cyclic phosphate. Proc. Natl Acad. Sci. USA
58, 1152 ( 10.1073/pnas.58.3.1152)41.Richardson J, et al. 

Leader cells define directionality of trunk, but not cranial, neural crest cell migration. Cell Rep.
15, 2076–2088. ( 10.1016/j.celrep.2016.04.067)42.Shellard A, Szabo A, Trepat X, Mayor R. 

Supracellular contraction at the rear of neural crest cell groups drives collective chemotaxis. Science
362, 339 ( 10.1126/science.aau3301)43.Xenopus44.Lang E, et al. 

Coordinated collective migration and asymmetric cell division in confluent human keratinocytes without wounding. Nat. Commun.
9, 3665 ( 10.1038/s41467-018-05578-7)45.Duclos G, Garcia S, Yevick HG, Silberzan P. 

Perfect nematic order in confined monolayers of spindle-shaped cells. Soft Matter
10, 2346–2353. ( 10.1039/c3sm52323c)46.Ginelli F, Peruani F, Bar M, Chate H. 

Large-scale collective properties of self-propelled rods. Phys. Rev. Lett.
104, 184502 ( 10.1103/PhysRevLett.104.184502)47.Peruani F, Deutsch A, Bar M. 

Nonequilibrium clustering of self-propelled rods. Phys. Rev. E
74, 030904 ( 10.1103/PhysRevE.74.030904)48.Grossmann R, Peruani F, Bar M. 

Mesoscale pattern formation of self-propelled rods with velocity reversal. Phys. Rev. E
94, 050602 ( 10.1103/PhysRevE.94.050602)49.Grossman D, Aranson IS, Ben Jacob E. 

Emergence of agent swarm migration and vortex formation through inelastic collisions. New J. Phys.
10, 023036 ( 10.1088/1367-2630/10/2/023036)50.Copenhagen K, Malet-Engra G, Yu WM, Scita G, Gov N, Gopinathan A. 

Frustration-induced phases in migrating cell clusters. Sci. Adv.
4, aar8483 ( 10.1126/sciadv.aar8483)51.Park D, Wershof E, Boeing S, Labernadie A, Jenkins RP, George S, Trepat X, Bates PA, Sahai E. 

Extracellular matrix anisotropy is determined by TFAP2C-dependent regulation of cell collisions. Nat. Mater.
19, 227–238. ( 10.1038/s41563-019-0504-3)52.Provenzano PP, Inman DR, Eliceiri KW, Trier SM, Keely PJ. 

Contact guidance mediated three-dimensional cell migration is regulated by Rho/ROCK-dependent matrix reorganization. Biophys. J.
95, 5374–5384. ( 10.1529/biophysj.108.133116)53.Teixeira AI, Abrams GA, Bertics PJ, Murphy CJ, Nealey PF. 

Epithelial contact guidance on well-defined micro- and nanostructured substrates. J. Cell Sci.
116, 1881–1892. ( 10.1242/jcs.00383)54.Li XF, Balagam R, He TF, Lee PP, Igoshin OA, Levine H. 

On the mechanism of long-range orientational order of fibroblasts. Proc. Natl Acad. Sci. USA
114, 8974–8979. ( 10.1073/pnas.1707210114)55.Szabo A, Mayor R. 

Modelling collective cell migration of neural crest. Curr. Opin Cell Biol.
42, 22–28. ( 10.1016/j.ceb.2016.03.023)56.Rosenthal SB, Twomey CR, Hartnett AT, Wu HS, Couzin ID. 

Revealing the hidden networks of interaction in mobile animal groups allows prediction of complex behavioral contagion. Proc. Natl Acad. Sci. USA
112, 4690–4695. ( 10.1073/pnas.1420068112)57.Rorth P.

Fellow travellers: emergent properties of collective cell migration. EMBO Rep.
13, 984–991. ( 10.1038/embor.2012.149)58.Camley BA, Zhang YS, Zhao YX, Li B, Ben-Jacob E, Levine H, Rappel WJ. 

Polarity mechanisms such as contact inhibition of locomotion regulate persistent rotational motion of mammalian cells on micropatterns. Proc. Natl Acad. Sci. USA
111, 14 770–14 775. ( 10.1073/pnas.1414498111)59.Desai RA, Gopal SB, Chen S, Chen CS. 

Contact inhibition of locomotion probabilities drive solitary versus collective cell migration. J. R. Soc. Interface
10, 20130717 ( 10.1098/rsif.2013.0717)60.Coburn L, Cerone L, Torney C, Couzin ID, Neufeld Z. 

Tactile interactions lead to coherent motion and enhanced chemotaxis of migrating cells. Phys. Biol.
10, 046002 ( 10.1088/1478-3975/10/4/046002)61.Landman KA, Fernando AE, Zhang DC, Newgreen DF. 

Building stable chains with motile agents: insights into the morphology of enteric neural crest cell migration. J. Theor. Biol.
276, 250–268. ( 10.1016/j.jtbi.2011.01.043)62.Lober J, Ziebert F, Aranson IS. 

Collisions of deformable cells lead to collective migration. Sci. Rep.
5, 9172 ( 10.1038/srep09172)63.Kang TY, Ellison D, Lee SH, Ewald AJ, Levchenko A. 

3D Analysis of multi-cellular responses to chemoattractant gradients. Jove-J. Vis. Exp.
24, e59226 ( 10.3791/59226)64.Theveneau E, Marchant L, Kuriyama S, Gull M, Moepps B, Parsons M, Mayor R. 

Collective chemotaxis requires contact-dependent cell polarity. Dev. Cell
19, 39–53. ( 10.1016/j.devcel.2010.06.012)65.Malet-Engra G, Yu WM, Oldani A, Rey-Barroso J, Gov NS, Scita G, Dupre L. 

Collective cell motility promotes chemotactic prowess and resistance to chemorepulsion. Curr. Biol.
25, 242–250. ( 10.1016/j.cub.2014.11.030)66.Camley BA, Zimmermann J, Levine H, Rappel WJ. 

Emergent collective chemotaxis without single-cell gradient sensing. Phys. Rev. Lett.
116, 098101 ( 10.1103/PhysRevLett.116.098101)67.Mehes E, Vicsek T. 

Collective motion of cells: from experiments to models. Integr. Biol.
6, 831–854. ( 10.1039/c4ib00115j)68.Theveneau E, Mayor R. 

Can mesenchymal cells undergo collective cell migration? The case of the neural crest. Cell Adhes. Migr.
5, 490–498. ( 10.4161/cam.5.6.18623)69.Theveneau E, Mayor R. 

Neural crest delamination and migration: from epithelium-to-mesenchyme transition to collective cell migration. Dev. Biol.
366, 34–54. ( 10.1016/j.ydbio2011.12.041)70.Kulesa PM, Bailey CM, Kasemeier-Kulesa JC, McLennan R. 

Cranial neural crest migration: new rules for an old road. Dev. Biol.
344, 543–554. ( 10.1016/j.ydbio.2010.04.010)71.Kulesa PM, Morrison JA, Bailey CM. 

The neural crest and cancer: a developmental spin on melanoma. Cells Tissues Organs
198, 12–21. ( 10.1159/000348418)72.Kerosuo L, Bronner-Fraser M. 

What is bad in cancer is good in the embryo: importance of EMT in neural crest development. Semin. Cell Dev. Biol.
23, 320–332. ( 10.1016/j.semcdb.2012.03.010)73.Kulesa PM, Fraser SE. 

Neural crest cell dynamics revealed by time-lapse video microscopy of whole embryo chick explant cultures. Dev. Biol.
204, 327–344. ( 10.1006/dbio.1998.9082)74.Darnton NC, Turner L, Rojevsky S, Berg HC. 

Dynamics of bacterial swarming. Biophys. J.
98, 2082–2090. ( 10.1016/j.bpj.2010.01.053)75.Nesterova AP, Flack A, van Loon EE, Marescot Y, Bonadonna F, Biro D.. 

Resolution of navigational conflict in king penguin chicks. Anim. Behav.
93, 221–228. ( 10.1016/j.anbehav.2014.04.031)76.Irisson JO, Paris CB, Leis JM, Yerman MN. 

With a little help from my friends: group orientation by larvae of a coral reef fish. PLoS ONE
10, e0144060 ( 10.1371/journal.pone.0144060)77.Biro D, Sumpter DJT, Meade J, Guilford T. 

From compromise to leadership in pigeon homing. Curr. Biol.
16, 2123–2128. ( 10.1016/j.cub.2006.08.087)78.Dell'Ariccia G, Dell'Omo G, Wolfer DP, Lipp HP. 

Flock flying improves pigeons' homing: GPS track analysis of individual flyers versus small groups. Anim. Behav.
76, 1165–1172. ( 10.1016/j.anbehav.2008.05.022)79.Roycroft A, Mayor R. 

Molecular basis of contact inhibition of locomotion. Cell. Mol. Life Sci.
73, 1119–1130. ( 10.1007/s00018-015-2090-0)80.Stramer B, Mayor R. 

Mechanisms and in vivo functions of contact inhibition of locomotion. Nat. Rev. Mol. Cell Biol.
18, 43–55. ( 10.1038/nrm.2016.118)81.Drosophila82.Cai D, Chen S-C, Prasad M, He L, Wang X, Choesmel-Cadamuro V, Sawyer JK, Danuser G, Montell DJ. 

Mechanical feedback through E-cadherin promotes direction sensing during collective cell migration. Cell
157, 1146–1159. ( 10.1016/j.cell.2014.03.045)83.Scarpa E, Szabo A, Bibonne A, Theveneau E, Parsons M, Mayor R. 

Cadherin switch during EMT in neural crest cells leads to contact inhibition of locomotion via repolarization of forces. Dev. Cell
34, 421–434. ( 10.1016/j.devcel.2015.06.012)84.Roycroft A, Szabo A, Bahm I, Daly L, Charras G, Parsons M, Mayor R. 

Redistribution of adhesive forces through Src/FAK drives contact inhibition of locomotion in neural crest. Dev. Cell
45, 565 ( 10.1016/j.devcel.2018.05.003)85.Kuriyama S, Theveneau E, Benedetto A, Parsons M, Tanaka M, Charras G, Kabla A, Mayor R. 

In vivo collective cell migration requires an LPAR2-dependent increase in tissue fluidity. J. Cell Biol.
206, 113–127. ( 10.1083/jcb.201402093)86.Szabo A, Melchionda M, Nastasi G, Woods ML, Campo S, Perris R, Mayor R. 

In vivo confinement promotes collective migration of neural crest cells. J. Cell Biol.
213, 543–555. ( 10.1083/jcb.201602083)87.Li D, Wang YL. 

Coordination of cell migration mediated by site-dependent cell–cell contact. Proc. Natl Acad. Sci. USA
115, 10 678–10 683. ( 10.1073/pnas.1807543115)88.Shellard A, Mayor R. 

Chemotaxis during neural crest migration. Semin. Cell Dev. Biol.
55, 111–118. ( 10.1016/j.semcdb.2016.01.031)89.Theveneau E, Steventon B, Scarpa E, Garcia S, Trepat X, Streit A, Mayor R. 

Chase-and-run between adjacent cell populations promotes directional collective migration. Nat. Cell Biol.
15, 763 ( 10.1038/ncb2772)90.Szabo A, Theveneau E, Turan M, Mayor R. 

Neural crest streaming as an emergent property of tissue interactions during morphogenesis. PLoS Comput. Biol.
15, e1007002 ( 10.1371/journal.pcbi.1007002)91.Drosophila92.David NB, Sapede D, Saint-Etienne L, Thisse C, Thisse B, Dambly-Chaudiere C, Rosa FM, Ghysen A. 

Molecular basis of cell migration in the fish lateral line: role of the chemokine receptor CXCR4 and of its ligand, SDF1. Proc. Natl Acad. Sci. USA
99, 16 297–16 302. ( 10.1073/pnas.252339399)93.Klambt C, Glazer L, Shilo BZ. 

Breathless, a Drosophila FGF receptor homolog, is essential for migration of tracheal and specific midline glial-cells. Genes Dev.
6, 1668–1678. ( 10.1101/gad.6.9.1668)94.branchless95.Gerhardt H, et al. 

VEGF guides angiogenic sprouting utilizing endothelial tip cell filopodia. J. Cell Biol.
161, 1163–1177. ( 10.1083/jcb.200302047)96.Shaw AK, Couzin ID. 

Migration or residency? The evolution of movement behavior and information usage in seasonal environments. Am. Nat.
181, 114–124. ( 10.1086/668600)97.Adler J.

Chemotaxis in bacteria. Science
153, 708 ( 10.1126/science.153.3737.708)98.Szabo A, Mayor R. 

Mechanisms of neural crest migration. Annu. Rev. Genet.
52, 43–63. ( 10.1146/annurev-genet-120417-031559)99.McLennan R, et al. 

DAN (NBL1) promotes collective neural crest migration by restraining uncontrolled invasion. J. Cell Biol.
216, 3339–3354. ( 10.1083/jcb.201612169)100.Santiago A, Erickson CA. 

Ephrin-B ligands play a dual role in the control of neural crest cell migration. Development
129, 3621–3632.101.Gammill LS, Gonzalez C, Bronner-Fraser M. 

Neuropilin 2/semaphorin 3F signaling is essential for cranial neural crest migration and trigeminal ganglion condensation. Dev. Neurobiol.
67, 47–56. ( 10.1002/neu.20326)102.Barriga EH, Franze K, Charras G, Mayor R. 

Tissue stiffening coordinates morphogenesis by triggering collective cell migration in vivo. Nature
554, 523 ( 10.1038/nature25742)103.Shellard A, Mayor R. 

Integrating chemical and mechanical signals in neural crest cell migration. Curr. Opin Genet. Dev.
57, 16–24. ( 10.1016/j.gde.2019.06.004)104.Leong M, Vedula S, Lim C, Ladoux B. 

Geometrical constraints and physical crowding direct collective migration of fibroblasts. Commun. Integr. Biol.
6, e23197.105.Vedula SRK, Leong MC, Lai TL, Hersen P, Kabla AJ, Lim CT, Ladoux B. 

Emerging modes of collective cell migration induced by geometrical constraints. Proc. Natl Acad. Sci. USA
109, 12 974–12 979. ( 10.1073/pnas.1119313109)106.De Pascalis C, Etienne-Manneville S.. 

Single and collective cell migration: the mechanics of adhesions. Mol. Biol. Cell
28, 1833–1846. ( 10.1091/mbc.E17-03-0134)107.van Helvert S, Storm C, Friedl P.. 

Mechanoreciprocity in cell migration. Nat. Cell Biol.
20, 8–20. ( 10.1038/s41556-017-0012-0)108.Shellard A, Mayor R. 

Supracellular migration—beyond collective cell migration. J. Cell Sci.
132, jcs226142 ( 10.1242/jcs.226142)109.Ridley AJ, Schwartz MA, Burridge K, Firtel RA, Ginsberg MH, Borisy G, Parsons JT, Horwitz AR. 

Cell migration: integrating signals from front to back. Science
302, 1704–1709. ( 10.1126/science.1092053)110.Drosophila111.Zulueta-Coarasa T, Fernandez-Gonzalez R. 

Dynamic force patterns promote collective cell movements during embryonic wound repair. Nat. Phys.
14, 750 ( 10.1038/s41567-018-0111-2)112.Couzin ID.

Collective animal migration. Curr. Biol.
28, R976–R980. ( 10.1016/j.cub.2018.04.044)

## Associated Data

## Data Availability Statement

This article has no additional data.

## Bibliography

- {{cite key="RSTB20190387C1" doi="10.1098/rstb.2017.0009" pmid="29581394" label="1." text="1."}}  (2018). Berdahl AM, Kao AB, Flack A, Westley PAH, Codling EA, Couzin ID, Dell AI, Biro D. 
2018. 
Collective animal navigation and migratory culture: from theoretical models to empirical evidence. Phil. Trans. R. Soc. B
373,
20170009 ( 10.1098/rstb
- {{cite key="RSTB20190387C2" doi="10.1038/nature20817" pmid="28114301" label="2." text="2."}}  (2017). Chen C, Liu S, Shi XQ, Chate H, Wu YL. 
2017. 
Weak synchronization and large-scale collective oscillation in dense bacterial suspensions. Nature
542, 210–214. ( 10.1038/nature20817)
- {{cite key="RSTB20190387C3" doi="10.1038/nrmicro2405" pmid="20694026" label="3." text="3."}}  (2010). Kearns DB.
2010. 
A field guide to bacterial swarming motility. Nat. Rev. Microbiol.
8, 634–644. ( 10.1038/nrmicro2405)
- {{cite key="RSTB20190387C4" doi="10.1038/ncomms9396" pmid="26403719" label="4." text="4."}}  (2015). Ariel G, Rabani A, Benisty S, Partridge JD, Harshey RM, Be'er A. 
2015. 
Swarming bacteria migrate by Levy Walk. Nat. Commun.
6, 8396 ( 10.1038/ncomms9396)
- {{cite key="RSTB20190387C5" doi="10.1038/ncb2548" pmid="22854810" label="5." text="5."}}  (2012). Friedl P, Locker J, Sahai E, Segall JE. 
2012. 
Classifying collective cancer cell invasion. Nat. Cell Biol.
14, 777–783. ( 10.1038/ncb2548)
- {{cite key="RSTB20190387C6" doi="10.1038/nrc1075" pmid="12724734" label="6." text="6."}}  (2003). Friedl P, Wolf K. 
2003. 
Tumour-cell invasion and migration: diversity and escape mechanisms. Nat. Rev. Cancer
3, 362–374. ( 10.1038/nrc1075)
- {{cite key="RSTB20190387C7" doi="10.1126/science.1230020" pmid="23371555" label="7." text="7."}}  (2013). Palacci J, Sacanna S, Steinberg AP, Pine DJ, Chaikin PM. 
2013. 
Living crystals of light-activated colloidal surfers. Science
339, 936–940. ( 10.1126/science.1230020)
- {{cite key="RSTB20190387C8" label="8." text="8."}}  (2008). Vicsek T.
2008. 
Universal patterns of collective motion from minimal models of flocking. In SASO 2008: Proc. 2nd IEEE Int. Conf. on Self-Adaptive and Self-Organizing Systems, Venice, Italy, 20–24 October, pp. 3–11. New York, NY: IEEE.
- {{cite key="RSTB20190387C9" doi="10.1016/j.cub.2008.04.035" pmid="18472424" label="9." text="9."}}  (2008). Bazazi S, Buhl J, Hale JJ, Anstey ML, Sword GA, Simpson SJ, Couzin ID. 
2008. 
Collective motion and cannibalism in locust migratory bands. Curr. Biol.
18, 735–739. ( 10.1016/j.cub.2008.04.035)
- {{cite key="RSTB20190387C10" doi="10.1098/rstb.2017.0006" pmid="29581391" label="10." text="10."}}  (2018). Strandburg-Peshkin A, Papageorgiou D, Crofoot MC, Farine DR. 
2018. 
Inferring influence and leadership in moving animal groups. Phil. Trans. R. Soc. B
373, 20170006 ( 10.1098/rstb.2017.0006)
- {{cite key="RSTB20190387C11" doi="10.1371/journal.pone.0104969" pmid="25181349" label="11." text="11."}}  (2014). Woods ML, Carmona-Fontaine C, Barnes CP, Couzin ID, Mayor R, Page KM. 
2014. 
Directional collective cell migration emerges as a property of cell interactions. PLoS ONE
9, e104969 ( 10.1371/journal.pone.0104969)
- {{cite key="RSTB20190387C12" doi="10.1073/pnas.1118633109" pmid="22427355" label="12." text="12."}}  (2012). Bialek W, Cavagna A, Giardina I, Mora T, Silvestri E, Viale M, Walczak AM. 
2012. 
Statistical mechanics for natural flocks of birds. Proc. Natl Acad. Sci. USA
109, 4786–4791. ( 10.1073/pnas.1118633109)
- {{cite key="RSTB20190387C13" doi="10.1145/37402.37406" label="13." text="13."}}  (1987). Reynolds CW.
1987. 
Flocks, herds and schools: a distributed behavioral model. ACM SIGGRAPH Comput. Graph.
21, 25–34. ( 10.1145/37402.37406)
- {{cite key="RSTB20190387C14" label="14." text="14."}}  (1993). Beni G, Wang J. 
1993. 
Swarm intelligence in cellular robotic systems. In Robots and biological systems: towards a new bionics? (eds Dario P, Sandini G, Aebischer P), pp. 703–712. Berlin, Germany: Springer.
- {{cite key="RSTB20190387C15" doi="10.1038/nrm2720" pmid="19546857" label="15." text="15."}}  (2009). Friedl P, Gilmour D. 
2009. 
Collective cell migration in morphogenesis, regeneration and cancer. Nat. Rev. Mol. Cell Biol.
10, 445–457. ( 10.1038/nrm2720)
- {{cite key="RSTB20190387C16" doi="10.1083/jcb.201508047" pmid="26783298" label="16." text="16."}}  (2016). Scarpa E, Mayor R. 
2016. 
Collective cell migration in development. J. Cell Biol.
212, 143–155. ( 10.1083/jcb.201508047)
- {{cite key="RSTB20190387C17" doi="10.1242/jcs.187922" pmid="27550520" label="17." text="17."}}  (2016). Park JA, Atia L, Mitchel JA, Fredberg JJ, Butler JP. 
2016. 
Collective migration and cell jamming in asthma, cancer and development. J. Cell Sci.
129, 3375–3383. ( 10.1242/jcs.187922)
- {{cite key="RSTB20190387C18" doi="10.1038/s41567-019-0618-1" pmid="31700525" label="18." text="18."}}  (2019). Tetley RJ, Staddon MF, Heller D, Hoppe A, Banerjee S, Mao Y. 
2019. 
Tissue fluidity promotes epithelial wound healing. Nat. Phys.
15, 1195–1203. ( 10.1038/s41567-019-0618-1)
- {{cite key="RSTB20190387C19" doi="10.1038/nmat4357" pmid="26237129" label="19." text="19."}}  (2015). Park JA, et al. 
2015. 
Unjamming and cell shape in the asthmatic airway epithelium. Nat. Mater.
14, 1040 ( 10.1038/nmat4357)
- {{cite key="RSTB20190387C20" doi="10.1016/j.devcel.2017.02.003" pmid="28292425" label="20." text="20."}}  (2017). Barlan K, Cetera M, Horne-Badovinac S. 
2017. 
Fat2 and Lar define a basally localized planar signaling system controlling collective cell migration. Dev. Cell
40, 467–477. ( 10.1016/j.devcel.2017.02.003)
- {{cite key="RSTB20190387C21" doi="10.1016/s0960-9822(01)00420-1" pmid="11553324" label="21." text="21."}}  (2001). Bateman J, Reddy RS, Saito H, Van Vactor D.. 
2001. 
The receptor tyrosine phosphatase Dlar and integrins organize actin filaments in the Drosophila follicular epithelium. Curr. Biol.
11, 1317–1327. ( 10.1016/s0960-9822(01)00420-1)
- {{cite key="RSTB20190387C22" pmid="2081548" label="22." text="22."}}  (1990). Gutzeit HO.
1990. 
The microfilament pattern in the somatic follicle cells of mid-vitellogenic ovarian follicles of Drosophila. Eur. J. Cell Biol.
53, 349–356.
- {{cite key="RSTB20190387C23" doi="10.1038/nphys1269" label="23." text="23."}}  (2009). Trepat X, Wasserman MR, Angelini TE, Millet E, Weitz DA, Butler JP, Fredberg JJ. 
2009. 
Physical forces during collective cell migration. Nat. Phys.
5, 426–430. ( 10.1038/nphys1269)
- {{cite key="RSTB20190387C24" doi="10.1242/jcs.01577" pmid="15585576" label="24." text="24."}}  (2005). Farooqui R, Fenteany G. 
2005. 
Multiple rows of cells behind an epithelial wound edge extend cryptic lamellipodia to collectively drive cell-sheet movement. J. Cell Sci.
118, 51–63. ( 10.1242/jcs.01577)
- {{cite key="RSTB20190387C25" doi="10.1016/j.devcel.2006.02.019" pmid="16678780" label="25." text="25."}}  (2006). Haas P, Gilmour D. 
2006. 
Chemokine signaling mediates self-organizing tissue migration in the zebrafish lateral line. Dev. Cell
10, 673–680. ( 10.1016/j.devcel.2006.02.019)
- {{cite key="RSTB20190387C26" doi="10.1016/j.cub.2008.10.062" pmid="19026547" label="26." text="26."}}  (2008). Caussinus E, Colombelli J, Affolter M. 
2008. 
Tip-cell migration controls stalk-cell intercalation during Drosophila tracheal tube elongation. Curr. Biol.
18, 1727–1734. ( 10.1016/j.cub.2008.10.062)
- {{cite key="RSTB20190387C27" doi="10.1038/ncb2917" pmid="24561621" label="27." text="27."}}  (2014). Reffay M, Parrini MC, Cochet-Escartin O, Ladoux B, Buguin A, Coscoy S, Amblard F, Camonis J, Silberzan P. 
2014. 
Interplay of RhoA and mechanical forces in collective cell migration driven by leader cells. Nat. Cell Biol.
16, 217 ( 10.1038
- {{cite key="RSTB20190387C28" doi="10.1073/pnas.1510973112" pmid="26627719" label="28." text="28."}}  (2015). Garcia S, Hannezo E, Elgeti J, Joanny JF, Silberzan P, Gov NS. 
2015. 
Physics of active jamming during collective cellular motion in a monolayer. Proc. Natl Acad. Sci. USA
112, 15 314–15 319. ( 10.1073/pnas.1510973112)
- {{cite key="RSTB20190387C29" doi="10.1016/j.bpj.2012.11.834" pmid="23251032" label="29." text="29."}}  (2013). Vedel S, Tay S, Johnston DM, Bruus H, Quake SR. 
2013. 
Migration of cells in a social context. Biophys. J.
104, 147A ( 10.1016/j.bpj.2012.11.834)
- {{cite key="RSTB20190387C30" doi="10.1038/nature07441" pmid="19078960" label="30." text="30."}}  (2008). Carmona-Fontaine C, Matthews HK, Kuriyama S, Moreno M, Dunn GA, Parsons M, Stern CD, Mayor R. 
2008. 
Contact inhibition of locomotion in vivo controls neural crest directional migration. Nature
456, 957–961. ( 10.1038/nature07441)
- {{cite key="RSTB20190387C31" doi="10.1038/s41467-018-05924-9" pmid="30154457" label="31." text="31."}}  (2018). Yoon J, Hwang YS, Lee M, Sun J, Cho HJ, Knapik L, Daar IO. 
2018. 
TBC1d24-ephrinB2 interaction regulates contact inhibition of locomotion in neural crest cell migration. Nat. Commun.
9, 3491 ( 10.1038/s41467-018-05924-9)
- {{cite key="RSTB20190387C32" doi="10.1016/j.celrep.2019.01.039" pmid="30726733" label="32." text="32."}}  (2019). Li YW, Vieceli FM, Gonzalez WG, Li A, Tang WY, Lois C, Bronner ME. 
2019. 
In vivo quantitative imaging provides insights into trunk neural crest migration. Cell Rep.
26, 1489 ( 10.1016/j.celrep.2019.01.039)
- {{cite key="RSTB20190387C33" doi="10.1073/pnas.1205870109" pmid="23027928" label="33." text="33."}}  (2012). Dumortier JG, Martin S, Meyer D, Rosa FM, David NB. 
2012. 
Collective mesendoderm migration relies on an intrinsic directionality signal transmitted through cell contacts. Proc. Natl Acad. Sci. USA
109, 16 945–16 950. ( 10.1073/pnas.120587
- {{cite key="RSTB20190387C34" doi="10.1016/j.devcel.2011.10.013" pmid="22169071" label="34." text="34."}}  (2012). Weber GF, Bjerke MA, DeSimone DW. 
2012. 
A mechanoresponsive cadherin-keratin complex directs polarized protrusive behavior and collective cell migration. Dev. Cell
22, 104–115. ( 10.1016/j.devcel.2011.10.013)
- {{cite key="RSTB20190387C35" doi="10.1038/ncb2122" pmid="21076414" label="35." text="35."}}  (2010). Astin JW, Batson J, Kadir S, Charlet J, Persad RA, Gillatt D, Oxley JD, Nobes CD. 
2010. 
Competition amongst Eph receptors regulates contact inhibition of locomotion and invasiveness in prostate cancer cells. Nat. Cell Biol.
12, 1194 ( 10.
- {{cite key="RSTB20190387C36" doi="10.1242/bio.20146601" pmid="24795148" label="36." text="36."}}  (2014). Batson J, MacCarthy-Morrogh L, Archer A, Tanton H, Nobes CD. 
2014. 
EphA receptors regulate prostate cancer cell dissemination through Vav2-RhoA mediated cell–cell repulsion. Biol. Open
3, 453–462. ( 10.1242/bio.20146601)
- {{cite key="RSTB20190387C37" pmid="13858936" label="37." text="37."}}  (1962). Abercrombie M, Ambrose EJ. 
1962. 
Surface properties of cancer cells - a review. Cancer Res.
22, 525.
- {{cite key="RSTB20190387C38" doi="10.1016/j.devcel.2011.10.012" pmid="22118769" label="38." text="38."}}  (2011). Carmona-Fontaine C, Theveneau E, Tzekou A, Tada M, Woods M, Page KM, Parsons M, Lambris JD, Mayor R. 
2011. 
Complement fragment C3a controls mutual cell attraction during collective cell migration. Dev. Cell
21, 1026–1037. ( 10.1016/j.devc
- {{cite key="RSTB20190387C39" doi="10.1073/pnas.1815063116" pmid="30782791" label="39." text="39."}}  (2019). Fujimori T, Nakajima A, Shimada N, Sawai S. 
2019. 
Tissue self-organization based on collective cell migration by contact activation of locomotion and chemotaxis. Proc. Natl Acad. Sci. USA
116, 4291–4296. ( 10.1073/pnas.1815063116)
- {{cite key="RSTB20190387C40" doi="10.1073/pnas.58.3.1152" pmid="4861307" label="40." text="40."}}  (1967). Konijn TM, Vandemee JG, Bonner JT, Barkley DS. 
1967. 
Acrasin activity of adenosine-3′, 5′-cyclic phosphate. Proc. Natl Acad. Sci. USA
58, 1152 ( 10.1073/pnas.58.3.1152)
- {{cite key="RSTB20190387C41" doi="10.1016/j.celrep.2016.04.067" pmid="27210753" label="41." text="41."}}  (2016). Richardson J, et al. 
2016. 
Leader cells define directionality of trunk, but not cranial, neural crest cell migration. Cell Rep.
15, 2076–2088. ( 10.1016/j.celrep.2016.04.067)
- {{cite key="RSTB20190387C42" doi="10.1126/science.aau3301" pmid="30337409" label="42." text="42."}}  (2018). Shellard A, Szabo A, Trepat X, Mayor R. 
2018. 
Supracellular contraction at the rear of neural crest cell groups drives collective chemotaxis. Science
362, 339 ( 10.1126/science.aau3301)
- {{cite key="RSTB20190387C43" doi="10.1016/j.ydbio.2013.07.023" pmid="23933171" label="43." text="43."}}  (2013). Hara Y, Nagayama K, Yamamoto TS, Matsumoto T, Suzuki M, Ueno N. 
2013. 
Directional migration of leading-edge mesoderm generates physical forces: implication in Xenopus notochord formation during gastrulation. Dev. Biol.
382, 482–495. ( 10.
- {{cite key="RSTB20190387C44" doi="10.1038/s41467-018-05578-7" pmid="30202009" label="44." text="44."}}  (2018). Lang E, et al. 
2018. 
Coordinated collective migration and asymmetric cell division in confluent human keratinocytes without wounding. Nat. Commun.
9, 3665 ( 10.1038/s41467-018-05578-7)
- {{cite key="RSTB20190387C45" doi="10.1039/c3sm52323c" pmid="24623001" label="45." text="45."}}  (2014). Duclos G, Garcia S, Yevick HG, Silberzan P. 
2014. 
Perfect nematic order in confined monolayers of spindle-shaped cells. Soft Matter
10, 2346–2353. ( 10.1039/c3sm52323c)
- {{cite key="RSTB20190387C46" doi="10.1103/PhysRevLett.104.184502" pmid="20482178" label="46." text="46."}}  (2010). Ginelli F, Peruani F, Bar M, Chate H. 
2010. 
Large-scale collective properties of self-propelled rods. Phys. Rev. Lett.
104, 184502 ( 10.1103/PhysRevLett.104.184502)
- {{cite key="RSTB20190387C47" doi="10.1103/PhysRevE.74.030904" pmid="17025586" label="47." text="47."}}  (2006). Peruani F, Deutsch A, Bar M. 
2006. 
Nonequilibrium clustering of self-propelled rods. Phys. Rev. E
74, 030904 ( 10.1103/PhysRevE.74.030904)
- {{cite key="RSTB20190387C48" doi="10.1103/PhysRevE.94.050602" pmid="27967147" label="48." text="48."}}  (2016). Grossmann R, Peruani F, Bar M. 
2016. 
Mesoscale pattern formation of self-propelled rods with velocity reversal. Phys. Rev. E
94, 050602 ( 10.1103/PhysRevE.94.050602)
- {{cite key="RSTB20190387C49" doi="10.1088/1367-2630/10/2/023036" label="49." text="49."}}  (2008). Grossman D, Aranson IS, Ben Jacob E. 
2008. 
Emergence of agent swarm migration and vortex formation through inelastic collisions. New J. Phys.
10, 023036 ( 10.1088/1367-2630/10/2/023036)
- {{cite key="RSTB20190387C50" doi="10.1126/sciadv.aar8483" pmid="30214934" label="50." text="50."}}  (2018). Copenhagen K, Malet-Engra G, Yu WM, Scita G, Gov N, Gopinathan A. 
2018. 
Frustration-induced phases in migrating cell clusters. Sci. Adv.
4, aar8483 ( 10.1126/sciadv.aar8483)
- {{cite key="RSTB20190387C51" doi="10.1038/s41563-019-0504-3" pmid="31659294" label="51." text="51."}}  (2019). Park D, Wershof E, Boeing S, Labernadie A, Jenkins RP, George S, Trepat X, Bates PA, Sahai E. 
2019. 
Extracellular matrix anisotropy is determined by TFAP2C-dependent regulation of cell collisions. Nat. Mater.
19, 227–238. ( 10.1038/s41563
- {{cite key="RSTB20190387C52" doi="10.1529/biophysj.108.133116" pmid="18775961" label="52." text="52."}}  (2008). Provenzano PP, Inman DR, Eliceiri KW, Trier SM, Keely PJ. 
2008. 
Contact guidance mediated three-dimensional cell migration is regulated by Rho/ROCK-dependent matrix reorganization. Biophys. J.
95, 5374–5384. ( 10.1529/biophysj.108.133116)
- {{cite key="RSTB20190387C53" doi="10.1242/jcs.00383" pmid="12692189" label="53." text="53."}}  (2003). Teixeira AI, Abrams GA, Bertics PJ, Murphy CJ, Nealey PF. 
2003. 
Epithelial contact guidance on well-defined micro- and nanostructured substrates. J. Cell Sci.
116, 1881–1892. ( 10.1242/jcs.00383)
- {{cite key="RSTB20190387C54" doi="10.1073/pnas.1707210114" pmid="28784754" label="54." text="54."}}  (2017). Li XF, Balagam R, He TF, Lee PP, Igoshin OA, Levine H. 
2017. 
On the mechanism of long-range orientational order of fibroblasts. Proc. Natl Acad. Sci. USA
114, 8974–8979. ( 10.1073/pnas.1707210114)
- {{cite key="RSTB20190387C55" doi="10.1016/j.ceb.2016.03.023" pmid="27085004" label="55." text="55."}}  (2016). Szabo A, Mayor R. 
2016. 
Modelling collective cell migration of neural crest. Curr. Opin Cell Biol.
42, 22–28. ( 10.1016/j.ceb.2016.03.023)
- {{cite key="RSTB20190387C56" doi="10.1073/pnas.1420068112" pmid="25825752" label="56." text="56."}}  (2015). Rosenthal SB, Twomey CR, Hartnett AT, Wu HS, Couzin ID. 
2015. 
Revealing the hidden networks of interaction in mobile animal groups allows prediction of complex behavioral contagion. Proc. Natl Acad. Sci. USA
112, 4690–4695. ( 10.1073/pnas
- {{cite key="RSTB20190387C57" doi="10.1038/embor.2012.149" pmid="23059978" label="57." text="57."}}  (2012). Rorth P.
2012. 
Fellow travellers: emergent properties of collective cell migration. EMBO Rep.
13, 984–991. ( 10.1038/embor.2012.149)
- {{cite key="RSTB20190387C58" doi="10.1073/pnas.1414498111" pmid="25258412" label="58." text="58."}}  (2014). Camley BA, Zhang YS, Zhao YX, Li B, Ben-Jacob E, Levine H, Rappel WJ. 
2014. 
Polarity mechanisms such as contact inhibition of locomotion regulate persistent rotational motion of mammalian cells on micropatterns. Proc. Natl Acad. Sci. USA
- {{cite key="RSTB20190387C59" doi="10.1098/rsif.2013.0717" pmid="24047876" label="59." text="59."}}  (2013). Desai RA, Gopal SB, Chen S, Chen CS. 
2013. 
Contact inhibition of locomotion probabilities drive solitary versus collective cell migration. J. R. Soc. Interface
10, 20130717 ( 10.1098/rsif.2013.0717)
- {{cite key="RSTB20190387C60" doi="10.1088/1478-3975/10/4/046002" pmid="23752100" label="60." text="60."}}  (2013). Coburn L, Cerone L, Torney C, Couzin ID, Neufeld Z. 
2013. 
Tactile interactions lead to coherent motion and enhanced chemotaxis of migrating cells. Phys. Biol.
10, 046002 ( 10.1088/1478-3975/10/4/046002)
- {{cite key="RSTB20190387C61" doi="10.1016/j.jtbi.2011.01.043" pmid="21296089" label="61." text="61."}}  (2011). Landman KA, Fernando AE, Zhang DC, Newgreen DF. 
2011. 
Building stable chains with motile agents: insights into the morphology of enteric neural crest cell migration. J. Theor. Biol.
276, 250–268. ( 10.1016/j.jtbi.2011.01.043)
- {{cite key="RSTB20190387C62" doi="10.1038/srep09172" pmid="25779619" label="62." text="62."}}  (2015). Lober J, Ziebert F, Aranson IS. 
2015. 
Collisions of deformable cells lead to collective migration. Sci. Rep.
5, 9172 ( 10.1038/srep09172)
- {{cite key="RSTB20190387C63" doi="10.3791/59226" pmid="31180367" label="63." text="63."}}  (2019). Kang TY, Ellison D, Lee SH, Ewald AJ, Levchenko A. 
2019. 
3D Analysis of multi-cellular responses to chemoattractant gradients. Jove-J. Vis. Exp.
24, e59226 ( 10.3791/59226)
- {{cite key="RSTB20190387C64" doi="10.1016/j.devcel.2010.06.012" pmid="20643349" label="64." text="64."}}  (2010). Theveneau E, Marchant L, Kuriyama S, Gull M, Moepps B, Parsons M, Mayor R. 
2010. 
Collective chemotaxis requires contact-dependent cell polarity. Dev. Cell
19, 39–53. ( 10.1016/j.devcel.2010.06.012)
- {{cite key="RSTB20190387C65" doi="10.1016/j.cub.2014.11.030" pmid="25578904" label="65." text="65."}}  (2015). Malet-Engra G, Yu WM, Oldani A, Rey-Barroso J, Gov NS, Scita G, Dupre L. 
2015. 
Collective cell motility promotes chemotactic prowess and resistance to chemorepulsion. Curr. Biol.
25, 242–250. ( 10.1016/j.cub.2014.11.030)
- {{cite key="RSTB20190387C66" doi="10.1103/PhysRevLett.116.098101" pmid="26991203" label="66." text="66."}}  (2016). Camley BA, Zimmermann J, Levine H, Rappel WJ. 
2016. 
Emergent collective chemotaxis without single-cell gradient sensing. Phys. Rev. Lett.
116, 098101 ( 10.1103/PhysRevLett.116.098101)
- {{cite key="RSTB20190387C67" doi="10.1039/c4ib00115j" pmid="25056221" label="67." text="67."}}  (2014). Mehes E, Vicsek T. 
2014. 
Collective motion of cells: from experiments to models. Integr. Biol.
6, 831–854. ( 10.1039/c4ib00115j)
- {{cite key="RSTB20190387C68" doi="10.4161/cam.5.6.18623" pmid="22274714" label="68." text="68."}}  (2011). Theveneau E, Mayor R. 
2011. 
Can mesenchymal cells undergo collective cell migration? The case of the neural crest. Cell Adhes. Migr.
5, 490–498. ( 10.4161/cam.5.6.18623)
- {{cite key="RSTB20190387C69" doi="10.1016/j.ydbio2011.12.041" pmid="22261150" label="69." text="69."}}  (2012). Theveneau E, Mayor R. 
2012. 
Neural crest delamination and migration: from epithelium-to-mesenchyme transition to collective cell migration. Dev. Biol.
366, 34–54. ( 10.1016/j.ydbio2011.12.041)
- {{cite key="RSTB20190387C70" doi="10.1016/j.ydbio.2010.04.010" pmid="20399765" label="70." text="70."}}  (2010). Kulesa PM, Bailey CM, Kasemeier-Kulesa JC, McLennan R. 
2010. 
Cranial neural crest migration: new rules for an old road. Dev. Biol.
344, 543–554. ( 10.1016/j.ydbio.2010.04.010)
- {{cite key="RSTB20190387C71" doi="10.1159/000348418" pmid="23774755" label="71." text="71."}}  (2013). Kulesa PM, Morrison JA, Bailey CM. 
2013. 
The neural crest and cancer: a developmental spin on melanoma. Cells Tissues Organs
198, 12–21. ( 10.1159/000348418)
- {{cite key="RSTB20190387C72" doi="10.1016/j.semcdb.2012.03.010" pmid="22430756" label="72." text="72."}}  (2012). Kerosuo L, Bronner-Fraser M. 
2012. 
What is bad in cancer is good in the embryo: importance of EMT in neural crest development. Semin. Cell Dev. Biol.
23, 320–332. ( 10.1016/j.semcdb.2012.03.010)
- {{cite key="RSTB20190387C73" doi="10.1006/dbio.1998.9082" pmid="9882474" label="73." text="73."}}  (1998). Kulesa PM, Fraser SE. 
1998. 
Neural crest cell dynamics revealed by time-lapse video microscopy of whole embryo chick explant cultures. Dev. Biol.
204, 327–344. ( 10.1006/dbio.1998.9082)
- {{cite key="RSTB20190387C74" doi="10.1016/j.bpj.2010.01.053" pmid="20483315" label="74." text="74."}}  (2010). Darnton NC, Turner L, Rojevsky S, Berg HC. 
2010. 
Dynamics of bacterial swarming. Biophys. J.
98, 2082–2090. ( 10.1016/j.bpj.2010.01.053)
- {{cite key="RSTB20190387C75" doi="10.1016/j.anbehav.2014.04.031" label="75." text="75."}}  (2014). Nesterova AP, Flack A, van Loon EE, Marescot Y, Bonadonna F, Biro D.. 
2014. 
Resolution of navigational conflict in king penguin chicks. Anim. Behav.
93, 221–228. ( 10.1016/j.anbehav.2014.04.031)
- {{cite key="RSTB20190387C76" doi="10.1371/journal.pone.0144060" pmid="26625164" label="76." text="76."}}  (2015). Irisson JO, Paris CB, Leis JM, Yerman MN. 
2015. 
With a little help from my friends: group orientation by larvae of a coral reef fish. PLoS ONE
10, e0144060 ( 10.1371/journal.pone.0144060)
- {{cite key="RSTB20190387C77" doi="10.1016/j.cub.2006.08.087" pmid="17084696" label="77." text="77."}}  (2006). Biro D, Sumpter DJT, Meade J, Guilford T. 
2006. 
From compromise to leadership in pigeon homing. Curr. Biol.
16, 2123–2128. ( 10.1016/j.cub.2006.08.087)
- {{cite key="RSTB20190387C78" doi="10.1016/j.anbehav.2008.05.022" label="78." text="78."}}  (2008). Dell'Ariccia G, Dell'Omo G, Wolfer DP, Lipp HP. 
2008. 
Flock flying improves pigeons' homing: GPS track analysis of individual flyers versus small groups. Anim. Behav.
76, 1165–1172. ( 10.1016/j.anbehav.2008.05.022)
- {{cite key="RSTB20190387C79" doi="10.1007/s00018-015-2090-0" pmid="26585026" label="79." text="79."}}  (2016). Roycroft A, Mayor R. 
2016. 
Molecular basis of contact inhibition of locomotion. Cell. Mol. Life Sci.
73, 1119–1130. ( 10.1007/s00018-015-2090-0)
- {{cite key="RSTB20190387C80" doi="10.1038/nrm.2016.118" pmid="27677859" label="80." text="80."}}  (2017). Stramer B, Mayor R. 
2017. 
Mechanisms and in vivo functions of contact inhibition of locomotion. Nat. Rev. Mol. Cell Biol.
18, 43–55. ( 10.1038/nrm.2016.118)
- {{cite key="RSTB20190387C81" doi="10.1016/j.cub.2019.01.049" pmid="30827914" label="81." text="81."}}  (2019). Stedden CG, Menegas W, Zajac AL, Williams AM, Cheng SQ, Ozkan E, Horne-Badovinac S. 
2019. 
Planar-polarized semaphorin-5c and plexin A promote the collective migration of epithelial cells in Drosophila. Curr. Biol.
29, 908 ( 10.1016/j.cub.
- {{cite key="RSTB20190387C82" doi="10.1016/j.cell.2014.03.045" pmid="24855950" label="82." text="82."}}  (2014). Cai D, Chen S-C, Prasad M, He L, Wang X, Choesmel-Cadamuro V, Sawyer JK, Danuser G, Montell DJ. 
2014. 
Mechanical feedback through E-cadherin promotes direction sensing during collective cell migration. Cell
157, 1146–1159. ( 10.1016/j.cel
- {{cite key="RSTB20190387C83" doi="10.1016/j.devcel.2015.06.012" pmid="26235046" label="83." text="83."}}  (2015). Scarpa E, Szabo A, Bibonne A, Theveneau E, Parsons M, Mayor R. 
2015. 
Cadherin switch during EMT in neural crest cells leads to contact inhibition of locomotion via repolarization of forces. Dev. Cell
34, 421–434. ( 10.1016/j.devcel.2015.0
- {{cite key="RSTB20190387C84" doi="10.1016/j.devcel.2018.05.003" pmid="29870718" label="84." text="84."}}  (2018). Roycroft A, Szabo A, Bahm I, Daly L, Charras G, Parsons M, Mayor R. 
2018. 
Redistribution of adhesive forces through Src/FAK drives contact inhibition of locomotion in neural crest. Dev. Cell
45, 565 ( 10.1016/j.devcel.2018.05.003)
- {{cite key="RSTB20190387C85" doi="10.1083/jcb.201402093" pmid="25002680" label="85." text="85."}}  (2014). Kuriyama S, Theveneau E, Benedetto A, Parsons M, Tanaka M, Charras G, Kabla A, Mayor R. 
2014. 
In vivo collective cell migration requires an LPAR2-dependent increase in tissue fluidity. J. Cell Biol.
206, 113–127. ( 10.1083/jcb.201402093)
- {{cite key="RSTB20190387C86" doi="10.1083/jcb.201602083" pmid="27241911" label="86." text="86."}}  (2016). Szabo A, Melchionda M, Nastasi G, Woods ML, Campo S, Perris R, Mayor R. 
2016. 
In vivo confinement promotes collective migration of neural crest cells. J. Cell Biol.
213, 543–555. ( 10.1083/jcb.201602083)
- {{cite key="RSTB20190387C87" doi="10.1073/pnas.1807543115" pmid="30275335" label="87." text="87."}}  (2018). Li D, Wang YL. 
2018. 
Coordination of cell migration mediated by site-dependent cell–cell contact. Proc. Natl Acad. Sci. USA
115, 10 678–10 683. ( 10.1073/pnas.1807543115)
- {{cite key="RSTB20190387C88" doi="10.1016/j.semcdb.2016.01.031" pmid="26820523" label="88." text="88."}}  (2016). Shellard A, Mayor R. 
2016. 
Chemotaxis during neural crest migration. Semin. Cell Dev. Biol.
55, 111–118. ( 10.1016/j.semcdb.2016.01.031)
- {{cite key="RSTB20190387C89" doi="10.1038/ncb2772" pmid="23770678" label="89." text="89."}}  (2013). Theveneau E, Steventon B, Scarpa E, Garcia S, Trepat X, Streit A, Mayor R. 
2013. 
Chase-and-run between adjacent cell populations promotes directional collective migration. Nat. Cell Biol.
15, 763 ( 10.1038/ncb2772)
- {{cite key="RSTB20190387C90" doi="10.1371/journal.pcbi.1007002" pmid="31009457" label="90." text="90."}}  (2019). Szabo A, Theveneau E, Turan M, Mayor R. 
2019. 
Neural crest streaming as an emergent property of tissue interactions during morphogenesis. PLoS Comput. Biol.
15, e1007002 ( 10.1371/journal.pcbi.1007002)
- {{cite key="RSTB20190387C91" doi="10.1016/s0092-8674(01)00502-5" pmid="11595182" label="91." text="91."}}  (2001). Duchek P, Somogyi K, Jekely G, Beccari S, Rorth P. 
2001. 
Guidance of cell migration by the Drosophila PDGF/VEGF receptor. Cell
107, 17–26. ( 10.1016/s0092-8674(01)00502-5)
- {{cite key="RSTB20190387C92" doi="10.1073/pnas.252339399" pmid="12444253" label="92." text="92."}}  (2002). David NB, Sapede D, Saint-Etienne L, Thisse C, Thisse B, Dambly-Chaudiere C, Rosa FM, Ghysen A. 
2002. 
Molecular basis of cell migration in the fish lateral line: role of the chemokine receptor CXCR4 and of its ligand, SDF1. Proc. Natl Aca
- {{cite key="RSTB20190387C93" doi="10.1101/gad.6.9.1668" pmid="1325393" label="93." text="93."}}  (1992). Klambt C, Glazer L, Shilo BZ. 
1992. 
Breathless, a Drosophila FGF receptor homolog, is essential for migration of tracheal and specific midline glial-cells. Genes Dev.
6, 1668–1678. ( 10.1101/gad.6.9.1668)
- {{cite key="RSTB20190387C94" doi="10.1016/s0092-8674(00)81803-6" pmid="8978613" label="94." text="94."}}  (1996). Sutherland D, Samakovlis C, Krasnow MA. 
1996. 
branchless encodes a Drosophila FGF homolog that controls tracheal cell migration and the pattern of branching. Cell
87, 1091–1101. ( 10.1016/s0092-8674(00)81803-6)
- {{cite key="RSTB20190387C95" doi="10.1083/jcb.200302047" pmid="12810700" label="95." text="95."}}  (2003). Gerhardt H, et al. 
2003. 
VEGF guides angiogenic sprouting utilizing endothelial tip cell filopodia. J. Cell Biol.
161, 1163–1177. ( 10.1083/jcb.200302047)
- {{cite key="RSTB20190387C96" doi="10.1086/668600" pmid="23234849" label="96." text="96."}}  (2013). Shaw AK, Couzin ID. 
2013. 
Migration or residency? The evolution of movement behavior and information usage in seasonal environments. Am. Nat.
181, 114–124. ( 10.1086/668600)
- {{cite key="RSTB20190387C97" doi="10.1126/science.153.3737.708" pmid="4957395" label="97." text="97."}}  (1966). Adler J.
1966. 
Chemotaxis in bacteria. Science
153, 708 ( 10.1126/science.153.3737.708)
- {{cite key="RSTB20190387C98" doi="10.1146/annurev-genet-120417-031559" pmid="30476447" label="98." text="98."}}  (2018). Szabo A, Mayor R. 
2018. 
Mechanisms of neural crest migration. Annu. Rev. Genet.
52, 43–63. ( 10.1146/annurev-genet-120417-031559)
- {{cite key="RSTB20190387C99" doi="10.1083/jcb.201612169" pmid="28811280" label="99." text="99."}}  (2017). McLennan R, et al. 
2017. 
DAN (NBL1) promotes collective neural crest migration by restraining uncontrolled invasion. J. Cell Biol.
216, 3339–3354. ( 10.1083/jcb.201612169)
- {{cite key="RSTB20190387C100" doi="10.1242/dev.129.15.3621" pmid="12117812" label="100." text="100."}}  (2002). Santiago A, Erickson CA. 
2002. 
Ephrin-B ligands play a dual role in the control of neural crest cell migration. Development
129, 3621–3632.
- {{cite key="RSTB20190387C101" doi="10.1002/neu.20326" pmid="17443771" label="101." text="101."}}  (2007). Gammill LS, Gonzalez C, Bronner-Fraser M. 
2007. 
Neuropilin 2/semaphorin 3F signaling is essential for cranial neural crest migration and trigeminal ganglion condensation. Dev. Neurobiol.
67, 47–56. ( 10.1002/neu.20326)
- {{cite key="RSTB20190387C102" doi="10.1038/nature25742" pmid="29443958" label="102." text="102."}}  (2018). Barriga EH, Franze K, Charras G, Mayor R. 
2018. 
Tissue stiffening coordinates morphogenesis by triggering collective cell migration in vivo. Nature
554, 523 ( 10.1038/nature25742)
- {{cite key="RSTB20190387C103" doi="10.1016/j.gde.2019.06.004" pmid="31306988" label="103." text="103."}}  (2019). Shellard A, Mayor R. 
2019. 
Integrating chemical and mechanical signals in neural crest cell migration. Curr. Opin Genet. Dev.
57, 16–24. ( 10.1016/j.gde.2019.06.004)
- {{cite key="RSTB20190387C104" doi="10.4161/cib.23197" pmid="23750300" label="104." text="104."}}  (2013). Leong M, Vedula S, Lim C, Ladoux B. 
2013. 
Geometrical constraints and physical crowding direct collective migration of fibroblasts. Commun. Integr. Biol.
6, e23197.
- {{cite key="RSTB20190387C105" doi="10.1073/pnas.1119313109" pmid="22814373" label="105." text="105."}}  (2012). Vedula SRK, Leong MC, Lai TL, Hersen P, Kabla AJ, Lim CT, Ladoux B. 
2012. 
Emerging modes of collective cell migration induced by geometrical constraints. Proc. Natl Acad. Sci. USA
109, 12 974–12 979. ( 10.1073/pnas.1119313109)
- {{cite key="RSTB20190387C106" doi="10.1091/mbc.E17-03-0134" pmid="28684609" label="106." text="106."}}  (2017). De Pascalis C, Etienne-Manneville S.. 
2017. 
Single and collective cell migration: the mechanics of adhesions. Mol. Biol. Cell
28, 1833–1846. ( 10.1091/mbc.E17-03-0134)
- {{cite key="RSTB20190387C107" doi="10.1038/s41556-017-0012-0" pmid="29269951" label="107." text="107."}}  (2018). van Helvert S, Storm C, Friedl P.. 
2018. 
Mechanoreciprocity in cell migration. Nat. Cell Biol.
20, 8–20. ( 10.1038/s41556-017-0012-0)
- {{cite key="RSTB20190387C108" doi="10.1242/jcs.226142" pmid="30988138" label="108." text="108."}}  (2019). Shellard A, Mayor R. 
2019. 
Supracellular migration—beyond collective cell migration. J. Cell Sci.
132, jcs226142 ( 10.1242/jcs.226142)
- {{cite key="RSTB20190387C109" doi="10.1126/science.1092053" pmid="14657486" label="109." text="109."}}  (2003). Ridley AJ, Schwartz MA, Burridge K, Firtel RA, Ginsberg MH, Borisy G, Parsons JT, Horwitz AR. 
2003. 
Cell migration: integrating signals from front to back. Science
302, 1704–1709. ( 10.1126/science.1092053)
- {{cite key="RSTB20190387C110" doi="10.1038/ncb3421" pmid="27749820" label="110." text="110."}}  (2016). Ducuing A, Vincent S. 
2016. 
The actin cable is dispensable in directing dorsal closure dynamics but neutralizes mechanical stress to prevent scarring in the Drosophila embryo. Nat. Cell Biol.
18, 1149 ( 10.1038/ncb3421)
- {{cite key="RSTB20190387C111" doi="10.1038/s41567-018-0111-2" label="111." text="111."}}  (2018). Zulueta-Coarasa T, Fernandez-Gonzalez R. 
2018. 
Dynamic force patterns promote collective cell movements during embryonic wound repair. Nat. Phys.
14, 750 ( 10.1038/s41567-018-0111-2)
- {{cite key="RSTB20190387C112" doi="10.1016/j.cub.2018.04.044" pmid="30205074" label="112." text="112."}}  (2018). Couzin ID.
2018. 
Collective animal migration. Curr. Biol.
28, R976–R980. ( 10.1016/j.cub.2018.04.044)
