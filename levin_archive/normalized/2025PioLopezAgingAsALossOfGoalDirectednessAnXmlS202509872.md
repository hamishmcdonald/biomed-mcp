---
title: "Aging as a Loss of Goal‐Directedness: An Evolutionary Simulation and Analysis Unifying Regeneration with Anatomical Rejuvenation"
year: "2025"
doi: "10.1002/advs.202509872"
source_format: "xml"
source_path: "levin_archive\papers\2025PioLopezAgingAsALossOfGoalDirectednessAn.xml"
quality: "ok"
quality_reasons: ""
---

# Aging as a Loss of Goal‐Directedness: An Evolutionary Simulation and Analysis Unifying Regeneration with Anatomical Rejuvenation

## Abstract

Although substantial advancements are made in manipulating lifespan in model organisms, the fundamental mechanisms driving aging remain elusive. No comprehensive computational platform is capable of making predictions on aging in multicellular systems. Focus is placed on the processes that build and maintain complex target morphologies, and develop an insilico model of multiscale homeostatic morphogenesis using Neural Cellular Automata (NCAs) trained by neuroevolution. In the context of this model: 1) Aging emerges after developmental goals are completed, even without noise or programmed degeneration; 2) Cellular misdifferentiation, reduced competency, communication failures, and genetic damage all accelerate aging but are not its primary cause; 3) Aging correlates with increased active information storage and transfer entropy, while spatial entropy distinguishes two dynamics, structural loss and morphological noise accumulation; 4) Despite organ loss, spatial information persists in tissue, implementing a memory of lost structures, which can be reactivated for organ restoration through targeted regenerative information; and 5) rejuvenation is found to be most efficient when regenerative information includes differential patterns of affected cells and their neighboring tissue, highlighting strategies for rejuvenation. This model suggests a novel perspective on aging as loss of goal‐directedness, with potentially significant implications for longevity research and regenerative medicine.

## Introduction

## Theories of Aging

Aging is a system‐level, near‐ubiquitous biological process characterized by morphological and functional alterations in cellular and extracellular components, resulting in a systematic decline in biological functions.[
{{cite key="advs71983-bib-0001" label="1." text="1."}}
] This degenerative process is modulated by genetics, lifestyle, and environmental factors.[
{{cite key="advs71983-bib-0002" doi="10.1038/s41586-018-0457-8" pmid="30185958" label="2." text="2."}}
] As cellular functionality diminishes with age, there is a corresponding decrease in physiological capacities and an enhanced vulnerability to a spectrum of diseases, including cardiovascular disorders, cancer, neurodegenerative diseases, type II diabetes, and various infections. These conditions collectively compromise the quality of human life.[
{{cite key="advs71983-bib-0002" doi="10.1038/s41586-018-0457-8" pmid="30185958" label="2." text="2."}}, {{cite key="advs71983-bib-0003" doi="10.1196/annals.1395.001" pmid="17460161" label="3." text="3."}}
]
**Figure** **1** A schematically illustrates the typical life cycle of a complex organism comprising various stages from embryogenesis through maturity, decline, aging, and eventual death.

Several theories have been proposed to explain the aging process, which we can classify into damage‐based and programmatic theories,[
{{cite key="advs71983-bib-0001" label="1." text="1."}}, {{cite key="advs71983-bib-0004" doi="10.1016/j.cub.2011.07.020" pmid="21959160" label="4." text="4."}}, {{cite key="advs71983-bib-0005" label="5." text="5."}}
] with the former being more extensively studied.[
{{cite key="advs71983-bib-0001" label="1." text="1."}}, {{cite key="advs71983-bib-0003" doi="10.1196/annals.1395.001" pmid="17460161" label="3." text="3."}}, {{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}, {{cite key="advs71983-bib-0007" doi="10.1038/s43587-021-00150-3" pmid="36846190" label="7." text="7."}}
] Damage‐based theories assert that aging results from the accumulation of molecular damage, impacting crucial cellular components like the genome, telomeres, mitochondria, and proteins, driven by imperfect repair mechanisms.[
{{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}, {{cite key="advs71983-bib-0007" doi="10.1038/s43587-021-00150-3" pmid="36846190" label="7." text="7."}}, {{cite key="advs71983-bib-0008" doi="10.1016/j.cell.2014.10.039" pmid="25417146" label="8." text="8."}}, {{cite key="advs71983-bib-0009" doi="10.3389/fcell.2021.671208" pmid="35047490" label="9." text="9."}}
] Conversely, programmatic theories suggest that aging is genetically predetermined, or quasi‐programmed and encoded within the genome, not merely due to stochastic accumulation of damage.[
{{cite key="advs71983-bib-0010" label="10." text="10."}}, {{cite key="advs71983-bib-0011" doi="10.1016/j.arr.2021.101557" pmid="34990845" label="11." text="11."}}, {{cite key="advs71983-bib-0012" doi="10.1134/S0006297914100010" pmid="25519058" label="12." text="12."}}, {{cite key="advs71983-bib-0013" doi="10.1016/j.arr.2024.102527" pmid="39374830" label="13." text="13."}}
] Here, we formulate and computationally simulate a fundamentally different hypothesis based on the nature of morphogenesis as a homeodynamic system working toward anatomical setpoints: that aging is the result of a proto‐cognitive dysfunction among the cellular collective, and does not require damage or evolved antagonistic mechanisms in order to occur. Instead, we propose that, as observed in animal behavior,[
{{cite key="advs71983-bib-0014" doi="10.1007/s00221-017-4922-7" pmid="28352947" label="14." text="14."}}
] cellular living systems without goals to pursue tend to degrade. Our hypothesis is that aging is the result of intrinsic dynamics of complex cybernetic (goal‐directed) systems, and is not caused by external noise or damage. Nevertheless, it is consistent with other theories of aging[
{{cite key="advs71983-bib-0015" doi="10.18632/aging.100525" pmid="23425777" label="15." text="15."}}, {{cite key="advs71983-bib-0016" doi="10.18632/oncoscience.545" pmid="34549076" label="16." text="16."}}
] which propose additional dynamics that can lead to loss of setpoints of anatomical homeostasis, and can be accelerated by various kinds of damage.

Antagonistic pleiotropy posits that certain genes have beneficial effects in early life but detrimental effects in later life. These genes confer advantages such as increased fertility and resilience in youth, which are critical for survival and reproduction. However, as an individual ages, the same genes contribute to aging and decline because their negative effects accumulate. The theory suggests that natural selection favors these genes because of their early‐life benefits, despite their harmful subsequent impacts. This results in a trade‐off between early benefits and later costs.[
{{cite key="advs71983-bib-0017" doi="10.1093/emph/eoy033" pmid="30524730" label="17." text="17."}}
] Another related idea is the hyperfunction theory, which suggests that aging is not primarily a result of accumulating molecular damage or genetic programming, but rather is due to a continuous and excessive operation of cellular growth processes that were beneficial during the earlier stages of life.[
{{cite key="advs71983-bib-0015" doi="10.18632/aging.100525" pmid="23425777" label="15." text="15."}}, {{cite key="advs71983-bib-0016" doi="10.18632/oncoscience.545" pmid="34549076" label="16." text="16."}}
] Central to this theory is the role of the Target of Rapamycin (TOR) pathway, which is a major regulator of growth and metabolism in cells. During the growth phase of an organisms life, the TOR pathway promotes cellular and organismal growth by driving processes like protein synthesis, nutrient uptake, and cell division. These functions are vital for development and reproductive success. However, aging arises when these growth‐promoting activities are not appropriately down‐regulated after the organism has passed its reproductive prime. Instead of adjusting to a maintenance mode that would be more suitable for the non‐reproductive phase of life, the TOR pathway continues to stimulate cellular processes actively. This ongoing activity can lead to “hyperfunction”, where cellular components and systems are overstimulated.[
{{cite key="advs71983-bib-0015" doi="10.18632/aging.100525" pmid="23425777" label="15." text="15."}}, {{cite key="advs71983-bib-0016" doi="10.18632/oncoscience.545" pmid="34549076" label="16." text="16."}}
] It is not clear, in that scenario, why the efficient processes of morphological homeostasis[
{{cite key="advs71983-bib-0018" label="18." text="18."}}, {{cite key="advs71983-bib-0019" doi="10.1098/rsif.2016.0555" pmid="27807271" label="19." text="19."}}
] do not orchestrate these active processes toward upkeep of functional anatomy (c.f., Figure 1B,C).

Our approach is consistent with the antagonistic pleiotropy and hyperfunction models in that we also propose that fundamental morphogenetic processes are involved in aging. However, we do not focus on specific genes with early versus late roles, but on the role that large‐scale morphogenetic plasticity plays in establishing and maintaining bodies and the possible disorders of such cybernetic (goal‐driven) processes. We and others have emphasized the indirect link[
{{cite key="advs71983-bib-0021" doi="10.1016/j.tig.2025.04.002" pmid="40500652" label="21." text="21."}}, {{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}, {{cite key="advs71983-bib-0024" doi="10.1098/rsif.2013.0918" pmid="24402915" label="24." text="24."}}, {{cite key="advs71983-bib-0025" doi="10.1016/j.tig.2025.01.008" pmid="39934051" label="25." text="25."}}
] between genotype and phenotype: not just complexity and pleiotropy, but the fact that the morphogenetic layer has active homeodynamic capabilities that enable collections of cells to be aligned with respect to setpoints in the space of anatomical possibilities[
{{cite key="advs71983-bib-0018" label="18." text="18."}}, {{cite key="advs71983-bib-0026" doi="10.3390/e24060819" pmid="35741540" label="26." text="26."}}, {{cite key="advs71983-bib-0027" label="27." text="27."}}
] (c.f., Figure 1B,C). Living materials must navigate the space of possible organ and tissue arrangements as needed, starting from diverse initial states single cells (egg‐based development), a different body (in the case of metamorphosis), or a damaged body (in the case of regeneration). In all of these cases, drastic growth and remodeling must occur while failing or no longer needed sub‐components must be replaced on‐the‐fly. This process has been described as a collective intelligence,[
{{cite key="advs71983-bib-0028" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="28." text="28."}}, {{cite key="advs71983-bib-0029" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="29." text="29."}}
] because of its problem‐solving capacities; like other advanced intelligences, it will be subject to specific failure modes whose origin is not organic disease or damage, but the informational dead end of completing ones mission and not having a new setpoint toward which to strive.

We formulate, and simulate the consequences of, the hypothesis that the aging phenotype results from morphogenetic processes ceasing their targeted navigation of anatomical morphospace, after development is completed. But adulthood, and the rigors of daily life, are precisely when these processes are needed, in the context of stress, degeneration, and cell replacement, to maintain the Ship of Theseus that is the body. What will bind the cellular components of a body toward common paths in anatomical space after their goals have been reached and the body built? Tissue renewal will continue locally, for a time, but the thing that bound individual cells into a coherent embryo a commitment to a specific navigation path in anatomical space disappears at the global scale. Damage‐based theories of aging are thus hypothesized to be secondary: they induce aging to the extent that they rob cells of clear and consistent anatomical and histological setpoints for which to aim. But the primary new proposal here is that complex goal‐driven systems can experience a kind of intrinsic disorganization after they have met their goal. In the absence of strong effort toward targets in morphospace, the cellular collective begins to disband, giving way to systemic disease states such as degeneration and cancer the inevitable outcome of a body that increasingly becomes a group of individual cells, not a unified higher‐order morphogenetic agent.[
{{cite key="advs71983-bib-0030" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="30." text="30."}}
]

## Knowledge Gaps

Recent research suggests a shift in our understanding of aging, proposing that it results from changes in biological information processing rather than solely from cellular and molecular damage. This concept, linked to a malfunction in the “software of life”, focuses on how aging processes are governed by the epigenetic changes, either bioelectrical or chromatin modifications.[
{{cite key="advs71983-bib-0005" label="5." text="5."}}, {{cite key="advs71983-bib-0031" doi="10.1016/j.arr.2024.102310" pmid="38636560" label="31." text="31."}}, {{cite key="advs71983-bib-0032" doi="10.1016/j.cell.2022.12.027" pmid="36638792" label="32." text="32."}}
] The differing dynamics, capabilities, and failure modes of the molecular layer and the physiological computational layers have long been studied in neuroscience, but are only now beginning to be related to areas such as developmental biology and cancer.[
{{cite key="advs71983-bib-0033" doi="10.3389/fncom.2022.988977" pmid="36507307" label="33." text="33."}}, {{cite key="advs71983-bib-0034" doi="10.1016/j.tics.2011.11.018" pmid="22177032" label="34." text="34."}}, {{cite key="advs71983-bib-0035" doi="10.1039/c5ib00221d" pmid="26571046" label="35." text="35."}}
] Novel computational frameworks are needed to begin to integrate these ideas in aging and longevity research. Although substantial advancements have been made in extending lifespan in simple model organisms through genetic, dietary, and pharmacological means,[
{{cite key="advs71983-bib-0002" doi="10.1038/s41586-018-0457-8" pmid="30185958" label="2." text="2."}}, {{cite key="advs71983-bib-0036" doi="10.1016/j.tem.2022.01.007" pmid="35183431" label="36." text="36."}}, {{cite key="advs71983-bib-0037" doi="10.1038/nature08980" pmid="20336132" label="37." text="37."}}
] the fundamental mechanisms driving aging in humans remain elusive and widely debated. Current life extension strategies show limited effectiveness.[
{{cite key="advs71983-bib-0038" doi="10.1038/s41556-018-0206-0" pmid="30602763" label="38." text="38."}}
] Much of the research has adopted a bottom‐up approach, focusing on the biological hardware, the cellular components such as genes, molecular pathways, and, more recently, the epigenome. However, managing aging at such a micro‐level may not be practical for complex structures like human anatomy.[
{{cite key="advs71983-bib-0019" doi="10.1098/rsif.2016.0555" pmid="27807271" label="19." text="19."}}, {{cite key="advs71983-bib-0039" doi="10.1016/j.drudis.2023.103585" pmid="37059328" label="39." text="39."}}, {{cite key="advs71983-bib-0040" doi="10.2217/rme.11.69" pmid="22050517" label="40." text="40."}}
] This suggests that a broader, possibly more integrated approach may be necessary in order to fully understand and effectively intervene in the aging process.

Computational modeling has proven useful in the past to help characterize dynamics guiding complex morphogenesis.[
{{cite key="advs71983-bib-0041" doi="10.1242/dev.151274" pmid="29183935" label="41." text="41."}}, {{cite key="advs71983-bib-0042" label="42." text="42."}}, {{cite key="advs71983-bib-0043" doi="10.1016/j.semcdb.2023.02.001" pmid="36754751" label="43." text="43."}}, {{cite key="advs71983-bib-0044" label="44." text="44."}}, {{cite key="advs71983-bib-0045" doi="10.1098/rsfs.2022.0072" pmid="37065270" label="45." text="45."}}, {{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}, {{cite key="advs71983-bib-0047" label="47." text="47."}}, {{cite key="advs71983-bib-0048" label="48." text="48."}}, {{cite key="advs71983-bib-0049" label="49." text="49."}}
] However, to the best of our knowledge, there is currently no computational model in the literature explicating the aging process as a loss of goal‐directedness or directionality within the morphogenetic control system. The field is mostly dominated by experimental approaches and focused on the mathematical and computational modelling of a specific hallmark of aging,[
{{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}
] network approaches to aging, or the impact of the environment on aging.[
{{cite key="advs71983-bib-0050" doi="10.1186/1471-2202-10-26" pmid="19320982" label="50." text="50."}}, {{cite key="advs71983-bib-0051" pmid="24003728" label="51." text="51."}}, {{cite key="advs71983-bib-0052" doi="10.1038/msb4100189" pmid="18059442" label="52." text="52."}}, {{cite key="advs71983-bib-0053" doi="10.1159/000364928" pmid="25341511" label="53." text="53."}}
] One prior study utilized (similar to our model) an NCA to perform morphogenesis (see next section): with gradient‐based deep learning, the self‐regulatory interaction dynamics of distributed cellular agents have been optimized to grow a target morphology in a fully self‐orchestrated way. However, without explicitly stabilizing morphogenesis by additionally training the cellular agents on regenerative tasks, anatomies kept growing uncontrollably after development. Thus, the study focused on an adversarial approach to stabilize self‐orchestrated morphogenesis rather than studying aging and its causes in such a multi‐cellular tissue per se.[
{{cite key="advs71983-bib-0054" label="54." text="54."}}, {{cite key="advs71983-bib-0055" label="55." text="55."}}
]

A key knowledge gap lies in the absence of models that explicitly simulate the evolutionary pressures shaping developmental processes while accounting for the lack of anatomical morphostasis post‐development. Existing frameworks often overlook how multi‐scale competencies – spanning molecular, cellular, and tissue levels – transition from goal‐directed morphogenesis to maintenance, leading to intrinsic disorganization and degradation without clear setpoints. This oversight limits our ability to predict aging trajectories in complex multicellular systems and to explore interventions that reactivate latent regenerative potentials.

Existing mathematical models have not yet captured the biological signaling dynamics in aging tissue or revealed the underlying information dynamics that drive aging and the progressive degradation of anatomy over time. Unlike previous approaches, we uniquely address this gap by developing an evolutionary framework that integrates both molecular and systemic aspects of aging within a multi‐competency architecture. Our model demonstrates how cells, trained solely through evolution to execute developmental tasks, inherently lack a regenerative goal post‐development. By simulating this dynamic, we reveal that aging arises from the absence of targeted navigation in anatomical morphospace after development, offering a novel perspective on the root cause of aging. Moreover, our approach uncovers the potential for dormant regenerative programs to be reactivated, enabling targeted restoration of anatomical structures (c.f., Figure 1).

## Biological Architecture of the Model

Morphogenesis is the result of multicellular collectives acting together to achieve a specific endpoint within the space of anatomical possibilities[
{{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}
] (see Figure 1). This process is driven by intercellular communication and information processing, where cells use different communication channels (biochemical, biomechanical or bioelectrical) to exchange information with their neighbors in a tissue[
{{cite key="advs71983-bib-0022" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="22." text="22."}}, {{cite key="advs71983-bib-0026" doi="10.3390/e24060819" pmid="35741540" label="26." text="26."}}
] and implement a process of anatomical homeostasis where deviations from the species‐specific target morphology are progressively minimized by active changes in growth and form. This enables cells to adaptively respond in a context‐sensitive manner and regulate their behavior through local signaling protocols while collectively following a system‐level agenda to grow and maintain an organism's species‐specific anatomical form in a self‐orchestrated way. Thus, the development of embryonic tissues, the growth and remodeling of adult organs, and even the suppression of cancer and aging can be understood as morphological computation.[
{{cite key="advs71983-bib-0022" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="22." text="22."}}
] In this sense, morphogenesis can be seen as an intermediate layer of physiological computation between genetic variation and a mature anatomical phenotype (see Figure 1C, significantly effecting the process of evolution.[
{{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}, {{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
]

Another important aspect of biology, so far neglected in the models of aging is multiscale competency[
{{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}, {{cite key="advs71983-bib-0028" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="28." text="28."}}, {{cite key="advs71983-bib-0056" label="56." text="56."}}
] (see Figure 1B,C). Biological systems implement an architecture in which context‐sensitive problem‐solving operates across various levels, from molecular networks to individual cells, tissues, organs, organisms, and even collective groups such as swarms. This structure allows biological entities to solve problems within specific domains and problem spaces relevant to each scale (metabolic, physiological, anatomical, and behavioral state spaces), contributing to the overall adaptability and resilience of life.[
{{cite key="advs71983-bib-0022" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="22." text="22."}}, {{cite key="advs71983-bib-0026" doi="10.3390/e24060819" pmid="35741540" label="26." text="26."}}, {{cite key="advs71983-bib-0057" doi="10.1002/bies.201900245" pmid="32608061" label="57." text="57."}}
] At the molecular and cellular level, biological units navigate metabolic spaces to remain within adaptive regions despite changing circumstances. At higher organizational levels, these units form tissues and organs, which tackle more complex and larger‐scale physiological and morphological problems. For instance, cells can make autonomous decisions to maintain local balance while contributing to larger‐scale biological processes like tissue repair or development, and to how higher levels of organization constrain and facilitate the behavior of their parts.[
{{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}, {{cite key="advs71983-bib-0058" doi="10.1098/rsta.2008.0086" pmid="18559318" label="58." text="58."}}, {{cite key="advs71983-bib-0059" label="59." text="59."}}, {{cite key="advs71983-bib-0060" doi="10.1098/rsif.2008.0018" pmid="18319208" label="60." text="60."}}, {{cite key="advs71983-bib-0061" label="61." text="61."}}, {{cite key="advs71983-bib-0062" doi="10.1098/rsfs.2011.0061" pmid="23386957" label="62." text="62."}}, {{cite key="advs71983-bib-0063" doi="10.1098/rsfs.2011.0046" pmid="23386959" label="63." text="63."}}
] This enables organisms to adapt to changing conditions and maintain functionality even when faced with disruptions, as observed in regulative development and regeneration where cellular activity is managed toward specific anatomical outcomes despite injury, changes of cell number and size, etc.[
{{cite key="advs71983-bib-0027" label="27." text="27."}}
] This is critical because resistance to both cancer and aging must involve both the upkeep of complex structures and a resistance to their progressive decline within the body.[
{{cite key="advs71983-bib-0064" label="64." text="64."}}
]

A key advantage of this multiscale architecture is that each level is capable of addressing its own problem‐spaces without needing constant guidance from higher organizational structures (local homeodynamic competency, see Figure 1C). This decentralized problem‐solving approach ensures that different biological processes, from cell division to behavioral adaptation, occur simultaneously and efficiently. Furthermore, this structure allows biological systems to be both robust and flexible, as failures at one level can often be compensated for by others. Additionally, the interplay between levels within this architecture enables the emergence of complex properties that cannot be explained by examining components in isolation. For example, the collective behavior of cells during processes like regeneration or morphogenesis illustrates how local interactions scale up to contribute to the organism's overall form and function.[
{{cite key="advs71983-bib-0028" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="28." text="28."}}
] Similarly, defects of collective behavior can lead to developmental defects or aging. These interactions are not merely a sum of their parts; rather, they represent emergent capabilities that arise from the coordinated effort of biological subunits. The relative autonomy of layers in biology must surely impact on evolutionary and physiological constraints and drivers of aging, making it essential to study their properties with respect to the lifespan of individuals and evolutionary lineages.

This hierarchical but integrated organization is essential for the evolution of complex life forms. It promotes adaptability, allowing organisms to respond to environmental changes, evolve new features, and develop intricate systems that support survival and reproduction. Moreover, this multiscale competency architecture provides a framework for innovation in fields such as synthetic biology and regenerative medicine,[
{{cite key="advs71983-bib-0029" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="29." text="29."}}, {{cite key="advs71983-bib-0039" doi="10.1016/j.drudis.2023.103585" pmid="37059328" label="39." text="39."}}, {{cite key="advs71983-bib-0065" doi="10.1016/j.patter.2023.100737" pmid="37223267" label="65." text="65."}}
] where understanding and harnessing these principles could lead to breakthroughs in tissue engineering, organismal repair and aging.[
{{cite key="advs71983-bib-0029" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="29." text="29."}}, {{cite key="advs71983-bib-0031" doi="10.1016/j.arr.2024.102310" pmid="38636560" label="31." text="31."}}
] This aspect of living forms – the critical layer of computational, problem‐solving competency that lies between the genotype and the phenotype – is an essential component of any theory of aging that integrates evolutionary and physiological dynamics to understand this complex phenomenon. Thus, we focused our computational model on the role of multiscale morphogenetic competency in the aging process.

## Our Computational Model

Recently,[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] we quantitatively investigated in silico the influence of varying levels of cellular competency of a multi‐scale competency architecture[
{{cite key="advs71983-bib-0022" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="22." text="22."}}, {{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}
] on the evolutionary process. We utilized tools from Artificial Life,[
{{cite key="advs71983-bib-0066" label="66." text="66."}}
] a field of research focused on developing computational and cybernetic models that exhibit life‐like behavior based on ideas derived from biology; one prominent example is Cellular Automata[
{{cite key="advs71983-bib-0067" label="67." text="67."}}, {{cite key="advs71983-bib-0068" label="68." text="68."}}, {{cite key="advs71983-bib-0069" label="69." text="69."}}, {{cite key="advs71983-bib-0070" label="70." text="70."}}
] (CAs) such as Conway's Game of Life.[
{{cite key="advs71983-bib-0071" label="71." text="71."}}
] Specifically, we deployed NCAs[
{{cite key="advs71983-bib-0072" label="72." text="72."}}
] as a model for evolving morphogenesis (see **Figure** **2** A–C): NCAs comprise a regular spatial grid of locally interacting cellular agents which maintain a numerical state vector that is regulated by an internal, cell‐specific Artificial Neural Network (ANN). In that way, the cells of an NCA can be trained to perform a collective self‐orchestrated system‐level task, such as morphogenesis[
{{cite key="advs71983-bib-0044" label="44." text="44."}}, {{cite key="advs71983-bib-0045" doi="10.1098/rsfs.2022.0072" pmid="37065270" label="45." text="45."}}, {{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] or even collective navigation behavior,[
{{cite key="advs71983-bib-0056" label="56." text="56."}}, {{cite key="advs71983-bib-0073" label="73." text="73."}}
] solely via successive perceptions of their local environment, i.e., by reading neighboring cell state information and computing corresponding actions to regulate their own states in accordance with a system‐level agenda.

Thus, NCAs exhibit striking similarities with the genome‐ and collective intelligence‐based multi‐scale competency architectures of biological life :[
{{cite key="advs71983-bib-0021" doi="10.1016/j.tig.2025.04.002" pmid="40500652" label="21." text="21."}}, {{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}, {{cite key="advs71983-bib-0025" doi="10.1016/j.tig.2025.01.008" pmid="39934051" label="25." text="25."}}, {{cite key="advs71983-bib-0056" label="56." text="56."}}, {{cite key="advs71983-bib-0074" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="74." text="74."}}
] the instructions for how to grow an organism from the bottom up are encoded in its genome, corresponding to the NCA's (functional) ANN parameters (c.f., Figure 2A). Moreover, through subsequent localized perception‐action cycles of their ANN‐based unicellular agents (c.f., Figure 2B), NCAs model the intercellular communication pathways, intracellular memory, and integrated information processing of the adaptive and flexible internal decision‐making mechanisms of biological cells:[
{{cite key="advs71983-bib-0075" doi="10.3390/e24050629" pmid="35626513" label="75." text="75."}}, {{cite key="advs71983-bib-0076" doi="10.1016/j.semcancer.2013.06.005" pmid="23796463" label="76." text="76."}}, {{cite key="advs71983-bib-0077" doi="10.1016/j.tibs.2019.12.005" pmid="32008897" label="77." text="77."}}, {{cite key="advs71983-bib-0078" doi="10.1371/journal.pcbi.1006003" pmid="29470492" label="78." text="78."}}, {{cite key="advs71983-bib-0079" doi="10.1063/1.5039861" pmid="30384649" label="79." text="79."}}
] while biological cells regulate their gene expressions via gene regulatory networks, the cells of an NCA regulate their cell types via their internal ANN, and while biological cells utilize bioelectrical and molecular cues for intercellular signaling, cells in an NCA exchange numerical state information in a similar manner. In both cases, such communication pathways are localized between neighboring cells while the collective of cells may still follow a global agenda to self‐orchestrate the process of morphogenesis and thereby give rise to the anatomical form of a system‐level organism.

Building on our previous work,[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] we utilize evolutionary algorithms (EAs)[
{{cite key="advs71983-bib-0080" doi="10.1162/106365601750190398" pmid="11382355" label="80." text="80."}}
] to optimize the parameters of an NCA so that its cellular agents can reliably self‐assemble a particular spatial target pattern of predefined cell states within a fixed number of developmental steps (c.f., Figure 2C). Inspired by the ability of biological organisms to sustain their physiological integrity for much longer than is necessary for reproduction, we study the long‐term behavior of NCAs by deploying the evolved virtual system for an extended period far beyond the developmental stage at which evolutionary selection occurred. In turn, this may lead to an accumulation of morphological changes that, while not necessarily lethal, can make a multiscale collective increasingly dysfunctional by altering its homeostatic setpoint (c.f., Figure 2D).

Based on such virtual organisms, we here investigate in silico the information‐dynamic implications – using Active Information Storage (AIS),[
{{cite key="advs71983-bib-0081" label="81." text="81."}}
] Transfer Entropy (TE),[
{{cite key="advs71983-bib-0082" doi="10.1103/PhysRevLett.85.461" pmid="10991308" label="82." text="82."}}
] and Spatial Entropy (SE) – of temporally affected competencies or information loss at the cellular level of a multi‐cellular collective whose parts pursue a system‐level agenda. To systematically interfere with the cellular competencies in our NCA model over time, we deploy four different strategies: We a) increase the misdifferentiation rate of cell‐state expressions; b) reduce the cellular agents' ability to self‐regulate their respective states by corrupting the reliability at which cellular actions are actually considered in the NCA's cell state updates; c) reduce the connectivity between neighboring cells, reminiscent of closing an increasing number of gap junctions (GJs) to neighbors; and d) accumulate genetic damage to the NCA's functional parameters by randomly modifying the corresponding ANN parameters with Gaussian noise successively throughout the lifetime of our virtual organisms.

Thus, we relate degrading competencies and temporal information loss at the cellular level to aging at the system level. Finally, based on the hypothesis of the information‐dynamical implications of aging caused by decaying cellular competencies, we demonstrate – in a minimal in silico model – a reliable method of rejuvenation of facial features, based on targeted interventions at the cellular or organ level.

We suggest that even in the absence of accumulated cellular defects that affect information processing, communication, or genetic material, a biological system that lacks any new goal in the morphospace will begin to degrade anatomically. This is permitted by evolution, as development is typically prioritized over long‐term morphostasis, potentially leaving organisms without a clear anatomical goal after development. Using an NCA‐based in silico model of morphogenesis, we find: 1) Aging arises naturally after development due to the absence of evolved regenerative goals, rather than being caused by specific detrimental properties of developmental programs (e.g., antagonistic pleiotropy or hyperfunction); 2) While cellular misdifferenciation, affected competency and communication pathways, and genetic damage all accelerate aging, they are not its primary causes; 3) Aging correlates with increased active information storage and transfer entropy, while spatial entropy reflects structural loss and accumulated morphological noise; 4) Despite organ loss, corresponding spatial information persists in our cybernetic tissue, indicating that a pattern‐memory of lost structures can be reactivated for organ restoration through targeted regenerative information; 5) Efficient restoration and rejuvenation protocols include regenerative information of differential patterns of affected cells and their neighboring tissue. These findings provide a novel perspective on aging dynamics with significant implications for longevity research and regenerative medicine.

## Experimental Section

## Neural Cellular Automaton: A Multi‐Agent Model for Morphogenesis and Aging

CAs were initially introduced by von Neumann to study self‐replicating machines.[
{{cite key="advs71983-bib-0067" label="67." text="67."}}
] Since then, they had become widely used as simple models for Artificial Life.[
{{cite key="advs71983-bib-0066" label="66." text="66."}}
] The core concept behind CAs revolved around maintaining a discrete spatial grid of cells, with each individual cell *i* being assigned a binary, numerical, or even vector‐valued state **c**
*i*(*t*
*k*) at every time step *t*
*k*.

The evolution of these cell states over time follows local update rules. Specifically, it was considered that ci(tk+1)=u(Ni(tk)), where *u*(·) is a function of the current state of cell *i*, i.e., ci(tk)≡ci0(tk), and of the states ciν(tk) of its *i*
ν = *i*
1, …, *i*
*N* neighboring cells, which were collected in the matrix Ni(tk)=ci0(tk),…,ciN(tk).

Despite their typically simple and predefined update rules, CAs often exhibit complex dynamics (c.f., Conway's Game of Life[
{{cite key="advs71983-bib-0071" label="71." text="71."}}
]) and had even been employed for universal computation tasks, as in Wolfram's rule 110.[
{{cite key="advs71983-bib-0068" label="68." text="68."}}, {{cite key="advs71983-bib-0069" label="69." text="69."}}
]

NCAs[
{{cite key="advs71983-bib-0072" label="72." text="72."}}
] could be seen as extensions to “traditional” CAs. In this context, the local update rule was replaced with a more flexible ANN, *u*(·) → *f*
θ(·), where θ denotes the set of trainable parameters of the ANN, *f*
θ(·) (see, e.g., Appendix A in[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
]). By employing Machine Learning (ML) techniques, NCAs had been utilized to perform tasks such as self‐orchestrated pattern formation[
{{cite key="advs71983-bib-0044" label="44." text="44."}}
] and the simultaneous co‐evolution of a rigid robot's morphology and controller;[
{{cite key="advs71983-bib-0056" label="56." text="56."}}
] and they have been proposed as a promising candidate for robust, decentralized controllers of autonomous drug delivery systems.[
{{cite key="advs71983-bib-0073" label="73." text="73."}}
]

An NCA was essentially a grid of interconnected cells, each equipped with an identical ANN that was capable of perceiving the numerical states of its immediate cellular neighbors, Ni(tk), and proposing actions, ai(tk)=fθ(Ni(tk)), to regulate its own cell state, following the equation

(1)ci(tk+1)=ci(tk)+ai(tk)+ξcwhere possible imperfections in the cell‐specific state updates were also accounted for via a Gaussian noise term of amplitude **ξ**
**c**.

Thus, the cellular agents of an NCA perceive the numerical states of their immediate respective neighborhoods, Ni(tk), at any given time step, *t*
*k*, to update their own states (c.f., Figure 2A,B). Importantly, no explicit signature of aging was included in the model, i.e., there was no cell‐internal marker or explicit input to the cellular agents that contains temporal information, other than the self‐regulated cellular states of those agents.

However, being immersed in a dynamical multi‐cellular environment where every part had its own agenda, the cellular agents' state updates could also be utilized for active communicating with their neighbors, following a policy π(Ni(tk))≈fθ(Ni(tk)). From the perspective of Reinforcement Learning,[
{{cite key="advs71983-bib-0084" label="84." text="84."}}
] an NCA could thus be considered a trainable multi‐agent system that needs to utilize local communication rules to achieve a target system‐level outcome.

So far, the approach was agnostic to the particular ANN architecture of the update function, *f*
θ(·). Closely following,[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] here, the genuine ANN architecture deployed in our cellular agents was briefly described, which was schematically depicted in Figure 2B: Inspired by,[
{{cite key="advs71983-bib-0085" label="85." text="85."}}
] the NCA's cells' ANN was partitioned into i) a sensory part, εiν=fθ(s)(ciν(tk))∈Rs, preprocessing each neighborhood cell state separately into a respective sensor embedding, which were collected in the matrix E(Ni(tk))=εi0(tk),…,εiN(tk). These sensor embeddings are then ii) averaged across all neighbor embeddings into a single context vector si(tk)=1N+1∑ν=0Nεiν(tk)∈Rs. A subsequent iii) controller ANN, fθ(c)(·), potentially with recurrent feedback connections, eventually outputs the cell's action, ai(tk)=fθ(Ni(tk))=fθ(c)(si(tk)) based on the cell‐specific context vector **s**
*i*(*t*
*k*). Notably, for the controller module, so‐called RGRN architectures were utilized[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] that were inspired by a combination of *Recurrent* ANNs (RNNs)[
{{cite key="advs71983-bib-0086" label="86." text="86."}}
] and *Gene Regulatory Networks*
[
{{cite key="advs71983-bib-0087" doi="10.1186/s12859-019-2788-3" pmid="31029103" label="87." text="87."}}
] (see Appendix A in[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] for details).

Analogous to,[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] morphogenesis was modeled by employing NCAs on a 2D *N*
*x* × *N*
*y* square grid with the objective that all cells of the grid assume a cell‐specific predefined target cell type, g^i, after a fixed number of *t*
D developmental time steps, starting from an initial cell state configuration **c**
*i*(0), The first *N*
G elements, gi(tk)=ci1(tk),…,ciNG(tk), of an NCA's NC‐dimensional cell state ci(tk)=ci1(tk),…,ciNC(tk) were assigned as indicators for expressing one of 1,…,NG discrete cell types, while the remaining NH=(NC−NG) elements of the cell state represent its hidden states, hi(tk)=ci(NC−NH)(tk),…,ciNC(tk). While the full NC‐dimensional cell state vectors **c**
*i*(*t*
*k*) could be utilized for intercellular communication by the NCA, a cell's “type”, *g*
*i*(*t*
*k*), is now defined as the index, 1,…,NG, of the maximum element of its indicator vector **g**
*i*(*t*
*k*):

(2)gi(tk)=argmaxg∈RNGgi(tk)For an NCA to assemble a predefined target pattern of *N*
j = *N*
*x* × *N*
*y* target cell types g^={g^1,…,g^Nj}, a suitable set of NCA parameters must thus be found that minimizes the deviation of all actual cell types gi(tD) and the desired ones g^i after tD developmental time steps. Below, an evolutionary algorithm was introduced to evolve suitable sets of NCA parameters that maximize a fitness score based on comparing the “final” cell types of the NCA, gi(tD), after the developmental stage to the predefined target cell types g^i. In this context, the NCA parameters thus correspond to the virtual organism's genotype, while the grid of final cell types represent the system‐level phenotype that was seen by the selection mechanism of the evolutionary process (c.f., Figure 2C).

## Neuroevolution of NCAs: An Evolutionary Algorithm Approach to Morphogenesis

Evolutionary Algorithms (EAs) were heuristic optimization techniques designed to maintain and optimize a set, or population, X={x1,…,xNP}, comprising parameters or individuals, xj∈RX, over successive generations in order to maximize an objective function or fitness score, r(xj):RX→R. Drawing inspiration from the principles of natural selection and biological life's DNA‐based reproduction mechanisms, EAs predominantly select high‐fitness individuals for reproduction, and utilize crossover and mutation operations to generate new offspring by merging the genomic material of two high‐quality individuals from the current population, xo=xj⨁xk, and occasionally mutating offspring genomes, **x**
*o* → **x**
*o* + ξ**x**, by adding typically Gaussian noise to the parameters; the ⨁ symbol signifies a genuine merging operation of two genomes, which may vary according to the specific EA implementation. Thus, populations of individuals were directed toward high‐fitness regions within the parameter space RX, typically across numerous generations of successive selection and reproduction cycles.[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
]

Closely following the previous work[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] and in contrast to many “traditional” EA use‐cases, a distinguish was explicitly made between the genotypic parameters, **x**
*j*, and the corresponding phenotypic realizations, **p**
*j*. More specifically, we utilize NCAs (c.f., Section 2.1) to model the biologically inspired developmental layer[
{{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}
] in between genotypes and phenotypes, **x**
*j* → **p**
*j*, akin to the process of morphogenesis: Here, a genotype, **x**
*j*, corresponds to a particular realization *j* of an NCA's parameters, comprising the set of initial cell states xj(S)={ci=(1,…,Nj)(0)}j and the corresponding ANN parameters xj(F)=θj, such that

(3)xj=xj(S)∪xj(F)={ci(0)}j,θj,where a distinguish was explicitly made between structural (S) and functional (F) genes. Equation (1) was then employed for *t*
D developmental steps to successively transform the NCA's cell states from an initial state into a “final” set of cell types {*g*
*i*(*t*
D)}*j* on the NCA's grid. This mature phenotype,

(4)pj={gi(tD)}jrepresents a 2D tissue of cells, and is the input to the fitness score based on which the EA selects: As illustrated in Figure 2C, optimization was performed for a fitness score in the phenotype space rather than the genotype space, *r*(**x**
*j*) → *r*(**p**
*j*), while still performing genetic recombination and mutation in the genotype space.

Let's recall: the goal was to achieve morphogenesis of a 2D spatial tissue of cell types, **p**
*j*, that optimally resembles a predefined target pattern, {g^1,…,g^Nj}, of a total of *N*
*j* cells on an *N*
*x* × *N*
*y* square grid of an NCA. Moreover, the aim was to derive a virtual organism with this capability by modeling a biologically inspired evolutionary process with EAs to evolve a suitable set of NCA parameters (c.f., Figure 2 (C)). Thus, the phenotype‐based fitness score was introduced, *r*(**p**
*j*), as[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
]

(5)r(pj)=(2nj(G)−Nj)+rTnj(T)−rSnj(S)where nj(G) counts the number of correctly assumed cell types after *t*
D developmental steps (where gi(tD)=g^i), nj(T) counts the number of developmental steps at which the target pattern is realized entirely (whenever gi(tk≤tD)=g^i for all *i*), and nj(S) counts pairs of successive time steps, (*t*
*s*, *t*
*s* + 1) ⩽ *t*
D, without cell type updates in the entire tissue (where *g*
*i*(*t*
*s* + 1) = *g*
*i*(*t*
*s*) for all *i*).

Thus, an evolutionary process was designed that primarily selects for NCAs that assume the correct cell type pattern after (precisely) *t*
*D* developmental steps and reinforces NCAs (by a factor of *r*
*T* in the fitness score) that prematurely achieve and maintain the target pattern. To avoid developmental stagnation and increase the EA's performance, the fitness score of NCAs was specifically discounted with static behavior by *r*
*S*. A fitness score of *N*
*j* = *N*
*x* × *N*
*y* indicated that the problem is solved.

Although the above framework[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] could be utilized in conjunction with any black‐box evolutionary or genetic algorithm, the well‐established Covariance Matrix Adaptation Evolutionary Strategy (CMA‐ES)[
{{cite key="advs71983-bib-0080" doi="10.1162/106365601750190398" pmid="11382355" label="80." text="80."}}
] to be a viable choice for our purposes.

## Information‐Theoretic Analysis: Active Information Storage, Transfer Entropy, and Spatial Entropy on the NCA

Information theory[
{{cite key="advs71983-bib-0088" label="88." text="88."}}
] offers valuable insights into the dynamics of complex systems. In order to understand the NCA's information dynamics during aging, three key information‐theoretic metrics were used to examine the information dynamics: active information storage,[
{{cite key="advs71983-bib-0081" label="81." text="81."}}
] transfer entropy,[
{{cite key="advs71983-bib-0082" doi="10.1103/PhysRevLett.85.461" pmid="10991308" label="82." text="82."}}
] and the spatial entropy.

Active Information Storage (AIS) quantified the amount of information from an agent's past that was pertinent to predicting its future state. Specifically, AIS refers to the portion of stored information currently utilized for determining the agent's next state.[
{{cite key="advs71983-bib-0081" label="81." text="81."}}
] Mathematically, the AIS of an agent *Q* was expressed as the local mutual information between its semi‐infinite past qn(k) as *k* → ∞ and its next state *q*
*n* + 1 at time step *n* + 1:

(6)aQ(n+1)=limk→∞log2p(qn(k),qn+1)p(qn(k))p(qn+1)Here, *a*
*Q*(*n*, *k*) is an approximation with history length *k*. The time‐averaged value, weighted by the distribution of (qn(k),qn+1), is denoted as *A*
*Q*(*k*) = 〈*a*
*Q*(*n*, *k*)〉. In this study, the local was calculated AIS across the states of the cells.

Transfer Entropy (TE) measures the information transferred from a source agent to a destination agent that was not contained in the past of the destination agent. The local TE concept introduced by Lizier was employed.[
{{cite key="advs71983-bib-0081" label="81." text="81."}}
] The local TE from a source agent *Z* to a destination agent *Q* was defined as the local mutual information between the previous state of the source *z*
*n* and the next state of the destination agent *q*
*n* + 1, conditioned on the semi‐infinite past of the destination qn(k) (as *k* → ∞):

(7)tZ→Q(n+1)=limk→∞log2p(qn+1|qn(k),zn)p(qn+1|qn(k)).The transfer entropy *T*
*Q*(*n*, *k*) was the local TE averaged over time, denoted as *T*
*Q*(*k*) = 〈*t*
*Q*(*n*, *k*)〉, where *t*
*Q*(*n*, *k*) was an approximation with history length *k*. Unlike mutual information, which measures static correlation, transfer entropy captures the dynamic, directional flow of information within the agent network.

Spatial Entropy (SE) measured the randomness or disorder within a spatial distribution of states. It provided insight into the complexity of spatial patterns in a system, such as an NCA with multiple states. In this study, SE was computed by evaluating the entropy of the distribution of cell states across the grid at each time step. Formally, the spatial entropy *H* at time step *n* is defined as:

(8)H(n)=−∑s∈Sp(s)log2p(s)where *S* is the set of possible states, and *p*(*s*) is the probability of state *s* occurring in the grid at time step *n*. This measure provided an indication of the level of unpredictability or complexity in the spatial arrangement of cell states. In this article, the spatial entropy for the states of the NCA was calculated across different time steps.

## System

Following our previous study,[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] we utilize EAs to evolve NCAs to perform morphogenesis tasks. Each cell in our NCA implementation is equipped with a gene regulatory network‐inspired recurrent ANN, conceptually substituting the intricate internal decision‐making competencies of biological cells (see Figure 2B for a visualization and Appendix A in[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] for numerical details). In other words, each cell in the NCA is equipped with an information processing pipeline that transforms sensory input of its local environment in the NCA's grid into control instructions to regularize its own cell type. If done in a coordinated way, these local individual cell‐state updates guide the formation of a mature system‐level phenotype ‐ in our case of a target tissue ‐ over successive developmental steps.

More specifically, we utilize *N*
*x* × *N*
*y* = 16 × 16 cells on an NCA with fixed boundary conditions (see Section 2.1 and Appendix C in[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
]) and train it analogously to[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] via evolutionary algorithms (see Section 2.2) to perform morphogenesis ‐ i.e., self‐orchestrated tissue growth ‐ of a 16 × 16 smiley‐face pattern in a predefined number of *t*
D = 35 developmental steps (see Figure 2C for an illustration of the evolutionary process); the smiley‐face‐pattern is reminiscent of the bioelectric craniofacial prepattern that establishes the rough outlines of the amphibian face during early development.[
{{cite key="advs71983-bib-0089" doi="10.1002/dvdy.22685" pmid="21761475" label="89." text="89."}}
]

The target tissue consists of *N*
G = 3 distinct cell types: one cell type for the background cells, one for the face cells, and a single cell type for the facial organs, i.e., for the eyes and the mouth (c.f., blue‐, magenta‐, and white‐colored cells in Figure 2A). Moreover, we allow the NCA to utilize *N*
H = 1 hidden channel of its *N*
C = 4 cell state channels for unconstrained intercellular communication. In cell‐state updates, given by Equation (1), we utilize a noise level of ξ**c** = 0.125, limit the numerical value of the proposed action **a**
*i*(*t*
*k*) to *l*
**a** = [− 1, 1], and clip the cell‐states post‐update **c**
*i*(*t*
*k* + 1) to *l*
c = [− 3, 3] (see Appendix C and[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] for more details on our NCA implementation).

Our NCAs transform an embryonic genotype, **x**
*j*, into a mature phenotype, **p**
*j*, and we here quantify an NCA's performance by evaluating the corresponding fitness score, *r*(**p**
*j*), defined by Equation (5) with respect to the 16 × 16 smiley‐face pattern over the NCA's entire life‐span of *t*
D developmental steps. As illustrated in **Figure** **3**, a successfully evolved NCA maximizes the fitness score to *r*
max = 256, exhibiting 16 × 16 correctly expressed cell types after *t*
*k*⪆20 time steps, and then maintaining the target pattern until *t*
*k* = *t*
D (see Section 2.2 for details on the evolutionary process).

Notably, the cellular agents do not perceive any information about the current nor the final fitness score of their corresponding NCA. The fitness score is only utilized by the EA to optimize the NCA's parameters over evolutionary time‐scales. Moreover, there is no contribution either to the fitness score or to the NCA's ANN sensory inputs that would provide the system with explicit temporal information indicating the “age” of any part of the virtual organism, or even a notion of “time” in general. Thus, the self‐orchestrated pattern formation of the here ‐ and previously[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] ‐ investigated NCAs is fully driven via emergent (i.e., evolved) intercellular communication rules and intracellular decision‐making.

## Computational Results

## Aging as a Loss of Goal‐Directedness: Organism Learned Development During Evolution, not to Maintain Anatomical Homeostasis After Development

We aimed to assess whether the self‐regulatory behavior of biological systems that drive morphogenesis induces aging‐like phenomena at long time‐frames. To this end, we use NCAs evolved in silico to model the process of morphogenesis and then deploy their self‐regulatory dynamics for much longer times compared to the reproduction stage during evolution (i.e., when selected for reproduction). We monitor and analyze the NCAs morphological integrity throughout their lifetimes and compare such long‐term morphological trajectories with biological aging. The evolutionary process described in Sections 2.2, 3 explicitly selects for optimal fitness scores after *t*
D developmental steps, which corresponds to the fertility age of real‐world organisms. However, this implies that the behavior of an NCA with a potentially much longer lifetime of *t*
A > *t*
D, and particularly *t*
A ≫ *t*
D, is not subject to selection and may fundamentally be considered ill‐defined or ambiguous.

To demonstrate this, we deploy the NCA solution that has been evolved to self‐assemble a 16 × 16 smiley‐face pattern during a morphogenesis phase of *t*
D = 35 developmental steps (c.f., Figure 3) for a much longer lifetime of up to *t*
A = 1500 time steps, notably without any further optimization considering the extended lifetime. From the results presented in **Figure** **4**, we learn that after an initial rapid rise in the fitness score during the developmental phase, the NCA's long‐term fitness score gradually declines, primarily due to the loss of different internal organs such as one or both eyes and, occasionally, the mouth. Moreover, this is not only a feature of the particular NCA demonstrated here, but is a systematic phenomenon of the presented framework.

Thus, we argue that the biologically‐ubiquitous self‐regulatory behavior of a substrates agential parts may induce system‐level dynamics that resemble the process of biological aging if applied on timescales that exceed development. The organisms learned during evolution with development as the primary goal; once they reached that goal, we observed that they don't regenerate by themselves and slowly show signs of morphological deterioration, e.g., aging. In this sense, aging can be seen primarily as a loss of goal‐directedness, the goal of development being different from the goal of maintenance of the anatomy over timescales exceeding development. This view on aging is related to programmatic theories of aging like antagonistic pleiotropy or hyperfunction theory[
{{cite key="advs71983-bib-0011" doi="10.1016/j.arr.2021.101557" pmid="34990845" label="11." text="11."}}, {{cite key="advs71983-bib-0016" doi="10.18632/oncoscience.545" pmid="34549076" label="16." text="16."}}, {{cite key="advs71983-bib-0017" doi="10.1093/emph/eoy033" pmid="30524730" label="17." text="17."}}
] that state that what is good for development could ultimately cause aging. In our framework, the lack of goal‐directedness after development may give rise to informational antagonistic pleiotropy (or hyperfunction) as cells may lose some developmental policies after reaching the target morphology. However, our framework goes beyond antagonistic pleiotropy by enabling the deliberate re‐targeting of the morphogenetic setpoint in an aging tissue toward new anatomical goals. In turn, a continually regenerative setpoint – e.g., by reactivating developmental pathways – may reverse aging, as we demonstrate in silico in Section 4.4.

## Impact of Defects of Cellular Information Processing at Different Levels on the Rate of Aging in a Multi‐Scale Competency Architecture

To determine how the perception‐action cycles of the unicellular agents of a collective multi‐cellular organism influence, at least in part, the rate of morphological decline, we here investigate the effects of an NCA's system parameters on its long‐term morphological integrity. Based on the NCA system defined in Section 3, we identify four key mechanisms involved in the corresponding uni‐cellular perception‐action cycles affecting morphological integrity: a) cell‐specific differentiation reliablility, b) reliable state updates, c) reliable communication between neighbors, and d) persistent genetic encoding. Our framework allows us to selectively control these corresponding processes (a–d) and explicitly corrupt them independently over the lifetime of the virtual organism. Thereby we demonstrate the severe effects of these processes on the rate of morphological aging.

In the following sections, we therefore study the factors accelerating aging, not the cause of aging per se that we see primarily as a loss of goal‐directedness. We introduce these known aging mechanisms (a–d), respectively, based on and deployed to the biologically motivated unicellular competencies in our NCA system. We then demonstrate and discuss the corresponding implications on enhanced rates of morphological aging in long‐term simulations of such virtual organisms. We illustrate the respective results in a compact form in **Figure** **5**A–D, and continue below with an information‐theoretic analysis of these processes.

## Cellular Differentiation

One critical parameter in our system is the noise level ξ**c** utilized to corrupt the NCA's update step given by Equation (1). While a moderate noise level can help an evolutionary process to identify robust NCA parameters that solve a specific morphogenesis task; but if the selective noise level is too low, the evolutionary process will in our case most likely identify a direct encoding of the target pattern, largely neglecting cellular competencies in the pattern formation task.[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] In turn, a too‐large noise level will not only prevent the evolutionary process from finding a good solution to the morphogenesis task but, in general, will drastically limit the cell specification capacities of the NCAs cell states. Therefore, noisy cell state updates in our system could be seen as the accumulation of misdifferentiated cells, ultimately corrupting the state perceptions of neighboring cells on the NCA and thereby creating a default of cellular communication (a hallmark of aging) similarly to.[
{{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}, {{cite key="advs71983-bib-0090" doi="10.1002/bies.201600090" pmid="27461864" label="90." text="90."}}
] This mechanism accelerates aging but is not a cause per se.

We argue that an increasing noise level ξ**c** → ξ**c**(*t*
*k*) over the lifetime of such an NCA‐akin organism successively affects its morphological integrity. To demonstrate this, we thus utilize the pre‐evolved NCA from above (c.f., Figures 3, 4) and deploy it for an extended lifetime of *t*
A = 1000 timesteps while successively increasing the noise level linearly from ξ**c**(*t*
*k* = 0) to ξ**c**(*t*
*A*) = 1. The results depicted in Figure 5A show that while the correspondingly affected virtual organisms initially follow their unaffected cousins (c.f., Figures 3, 4 and black‐dashed line in Figure 5A), after a particular duration (specific to the particular NCA solution and noise schedule ξ**c**(*t*
*k*)) the fitness score rapidly drops at *t*
*k* ≈ 380 − 400, emphasizing an enhanced rate of degradation of the target tissue compared to the baseline with constant noise ξ**c** = 0.125.

Noise influences the dynamical cell states in our NCA experiments. These states are the inputs and outputs of the virtual tissues' ANN augmented cells, and represent dynamic variables of the self‐regulatory NCA dynamics, with attractor states or instabilities. We thus interpret the effect discussed here as cellular misdifferentation‐enhanced morphological aging. Understanding such “run‐away” arguments in the “biological software” of cell state expressions, or instabilities in the context of competent tissues, seems central to understanding aging.

## Cellular Competency

Next, we directly manipulate the cellular decision‐making competency ‐ the reliability with which uni‐cellular agents can regulate their own cell states within a tissue (e.g., regulative development and regenerative tissue allostasis). Here, we investigate whether degrading unicellular competencies throughout the lifetime of an organism enhances morphological aging: while young, healthy cells are highly reliable in their (re)actions to external perturbations, especially during development, the reliability of such cell decisions might be strongly affected over the lifetime of an organism, inducing morphological decline. To this end, and following,[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] we define the decision‐making as a probability *P*
D at which proposed actions of unicellular agents are actually forwarded to the environment at a given time step. More specifically, at every instance in time *t*
*k* we draw a uniform random number *r*
*i* ≈ rand ∈ [0, 1] for every cell *i* = 1, … , *N* in the tissue. Only if *r* ⩽ *P*
D do we consider the cell's action *a*
*i*(*t*
*k*) in the NCA's update step, described by Equation (1); otherwise we omit it by setting *a*
*i*(*t*
*k*) = 0. In that way, we can scale the average reliability of decision‐making of all cells in the tissue, i.e., while *P*
D = 1 corresponds to fully reliable decision‐making of every cell at every time step, *P*
D = 0 parameterizes fully passive cells which can't make decisions at all.

Here, we utilize *P*
D → *P*
D(*t*
*k*) as decreasing cellular competency by transforming *P*
D(*t*
*k* = 0) = 1 to *P*
D(*t*
A) = 0 in *t*
A = 1000 time steps following the functional form PD(tk)=sin4π2(1−tktA) (see Figure 5 B). This increasingly corrupts cellular competencies by successively decreasing the reliability at which every unicellular agent in the grid can regularize, and thus “correct” their states against noise or faulty cell state configurations.

The results of Figure 5B reveal that the fitness score of NCAs whose cellular competencies are gradually affected remains similar to the baseline fitness scores of the unperturbed case (c.f., Figures 3, 4). But eventually, at *t*
*k* ≈ 800, the small but finite noise of ξ**c** = 0.125 used in our simulations leads to accumulated damage in the NCA's states that is catastrophic for its morphological integrity, thus destroying the target morphology via diffusive processes.

Thus, decreasing cellular decision‐making competencies in a noisy collective organism necessarily lead to morphological aging effects, caused by unreliability in the “biological cell‐state reconfiguration software”. However, the rate at which these decreasing cellular competencies lead to significant aging effects is the result of an intricate interplay between the actual noise in the system and the robustness of the unicellular agents to persist against accumulating noise in their respective state configurations.

## Cell–Cell Communication

Another necessary feature of systems with decentralized collective decision‐making is reliable communication between agents. Similar to biological tissue, the cells of an NCA are integrated into a lattice of functionally homogeneous cells that only diverge in their respective cell state history. However, their neighbor coordination typically remains fixed.[
{{cite key="advs71983-bib-0044" label="44." text="44."}}, {{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}, {{cite key="advs71983-bib-0072" label="72." text="72."}}
] Here, we specifically manipulate the connectivity between the unicellular agents in the NCA's grid by blocking an increasing number of communication channels between neighboring cells as time proceeds. This approach is biologically inspired by cells closing their gap junctions (GJs) to their neighbors, which is known in vivo to shift cells from cooperatively working on large morphogenetic setpoints (organ maintenance) toward individual goals appropriate to unicellular organisms such as proliferation and migration.[
{{cite key="advs71983-bib-0022" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="22." text="22."}}, {{cite key="advs71983-bib-0091" doi="10.1038/sj.onc.1206709" pmid="12970745" label="91." text="91."}}, {{cite key="advs71983-bib-0092" doi="10.1615/critrevoncog.v12.i3-4.30" pmid="17425504" label="92." text="92."}}, {{cite key="advs71983-bib-0093" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="93." text="93."}}
] It is also related to altered cell–cell communication found during aging.[
{{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}
] Indeed, aging involves deficiencies in neural, neuroendocrine, and hormonal signaling pathways[
{{cite key="advs71983-bib-0094" doi="10.7554/eLife.62659" pmid="33300870" label="94." text="94."}}
] as well as alterations in the bidirectional communication between human genome and microbiome. Chronic inflammation is also part of this altered cellular communication.[
{{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}
]

We achieve this technically by omitting the corresponding input state **c**
*ij* = **0** of a blocked connection, or GJ from cell *j* to cell *i* (see Figure 2B). More specifically, we utilize a probability *P*
GJ(*t*
*k*) which defines the fraction of GJs that should remain open for each cell in the tissue at a given time *t*
*k*. In turn, if for a particular cell *i*, the fraction of connections to its neighbors exceeds *P*
GJ(*t*
*k*) at time *t*
*k*, we henceforth randomly block another one of its *i*
ν = *i*
1, … , *i*
*N* still‐connected GJs (once closed, GJs remain closed in our case); see Section 2.1 and[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] for more details on our definition of cellular neighborhoods.

By linearly transforming *P*
GJ(*t*
*k* = 0) = 1 to *P*
GJ(*t*
A) = 0, we successively isolate the unicellular agents from their host tissue by blocking an increasing number of their GJs until, eventually at time *t*
A = 1000, all cells are effectively isolated from their surroundings. In Figure 5C, we demonstrate the effects of this approach: Again, the self‐orchestrated morphogenetic program can withstand the effects of increasingly corrupted competencies for a surprisingly long time. However, at *t*
*k* ≈ 500, corresponding to *P*
GJ = 0.5 (half the GJs of every cell being closed), the effects of the removed communication channels can be observed as a resulting rapid drop in the phenotypical fitness scores caused by a rapid degradation of the target pattern.

Thus, decreasing the ability of cells to communicate with their neighbors leads to enhanced effects of morphological aging if a threshold of GJs is closed.

## Accumulation of Genetic Damage

Another potential source for self‐induced aging is accumulating damage to the cells' genetic material via successive mutations of the functional genome **x**
(F) → **x**
(F)(*t*
*k*) over the lifetime of the virtual organism: To this end, we utilize the pre‐evolved NCA solution discussed above (c.f., Figures 3, 4), but at every time step *t*
*k* > 0, we successively manipulate the cells' ANN parameters throughout their lifetime. This directly introduces accumulating genetic mutations to the self‐regulatory mechanisms of the NCA, causing potential dysfunctional decision‐making behavior at the uni‐cellular level, and correspondingly leading to enhanced morphological decline. More specifically, we add zero‐centered normal distributed noise N(0,σx) of standard deviation σ*x* = 0.01 to the functional genes of the NCA, **x**
(F)(*t*
*k* + 1) = **x**
(F)(*t*
*k*) + δ**x**, where δx≈N(0,σx). The mutated functional genes **x**
(F)(*t*
*k*) are then mapped to the ANN parameters θ → θ(*t*
*k*) of the unicellular agents' controllers at every time step *t*
*k*, thus directly affecting the intracellular decision‐making machinery of the NCA.

From the results depicted in Figure 5D we can learn several things: First, the evolved NCA solutions seem incredibly resistant to accumulating genetic damage in the ANN parameters, which is reflected by the fact that most of the deployed simulations (with statistically independent mutations) retain high‐fitness target patterns for the entire simulated lifetime of the NCA of *t*
A = 1000 timesteps. Second, and in contrast to Sections 4.2.1, 4.2.2, 4.2.3, this leads to large qualitative deviations in individual behavior of an ensemble of statistical independently mutated NCA solutions: some solutions die off early and obtain vanishing fitness scores, others degrade rather continuously with a spread‐out fitness score of ≈100, and many solutions still maintain their integrity although accumulating significant genetic damage of σmax2=tAσx2=0.1 in total.

Thus third, while many mutations appear neutral in our framework, critical mutations to specific genes might induce detrimental modifications to the behavior of the unicellular agents (if they occur at the “correct” moment), typically causing a rapid degradation of the target pattern of the affected NCA as reflected by significant drops in the fitness scores of the corresponding virtual tissue. Notably, due to technical reasons, we mutate the functional genome of every agent homogeneously, thus retaining a functionally homogeneous distributed decision‐making in the NCA, which nevertheless deviates functionally from the baseline at *t*
*k* = 0. Potentially intriguing effects based on heterogeneous mutations (and thus heterogeneous agents in the NCA) are out of the scope of this work, and we leave a more thorough investigation to a future contribution.

## The Acceleration of Aging is Linked to Increase in AIS and TE, While Spatial Entropy Revealed Two Different Kind of Aging: Loss of Structure and Proliferation, and Accumulation of Morphological Noise

In order to understand the information dynamics of aging and the cellular information processing in a competent tissue, we applied information‐theoretic measures such as Active Information Storage (AIS), Transfer Entropy (TE), and Spatial Entropy (SE), to the states of the organism (see **Figure** **6**).

In the default behavior case, without any addition of noise or induced loss of competency, we observed that both the mean AIS and TE are decreasing during development and aging. For some organisms, we can see that TE can increase during aging, indicating episodes of regeneration in the sense that the morphology is impaired and the organisms try to recover. As we can observe it, the spatial entropy is slowly decreasing during aging, and the anatomy is slowly impaired, with the loss of organs such as eyes (see Figure 6).

Interestingly, we observe that in the cases where we increase noise, see Section 4.2.1, there is a threshold value for increasing the noise level after which a rapid decline in fitness occurs ‐ which we interpret as rapid aging/dying. Indeed, at the same moment, the SE is decreasing, showing a complete disappearance of the anatomy towards a quasi‐random distribution of the states. In this case, the AIS and TE increase around 600 steps, which is a bit past the half‐life mark. A high TE can be interpreted as a high entropy of actions, with the cells trying to act after the decline and disappearance of the anatomy.

However, the loss of cell competency does not impact the AIS and TE immediately as in the noise case. Instead, the effect on AIS and TE is delayed; we observe the onset of a lot of random states in the anatomy, with an increase in AIS and TE at the end of the organism's lifespan. And when both increases in noise and loss of cell competency are present, the increases in AIS and TE are higher than when noise alone is present. Maybe the loss of competency alters the capacity of the cells to understand the decline of the anatomy and their potentials to counteract it. On the other hand, noise clearly creates a lot of cellular actions during the organism's lifespan.

When the connectivity of the cells is altered, after 500 steps we can observe an increase in AIS and more variability in TE (decrease and increase during aging). With the closing of the gap junctions, the cells are not able to receive a steady flow of information; this increases the uncertainty about their actions. We can see with the SE that the cells can counteract the loss of connectivity up to about 500 steps, after which they experience a significant decrease in spatial entropy and a complete inversion of the states of the anatomy.

The case that is creating the highest variability in anatomical outcome is the one where we altered the ANN parameters. AIS decreases and then increases slightly over time, TE is close to zero after development, and SE shows three different types of aging: a loss of structure (organs), proliferation of a specific states in the tissue (cancer), and random activation of cell states.

We can conclude that if the states of the organisms do not change over time – if the anatomy reached a steady state – the AIS and TE are low. AIS is low because there is no new information to be gained from observing past states – future states are always the same and known, independent of the past. Essentially, the predictability is absolute, but since the system does not utilize past information to determine this (because the state is intrinsically static), the AIS has low values. This indicates that in a non‐changing system there is no information flow necessary between past and future states. The future state is always known (its the same as the current state), and thus the storage of information from past states is irrelevant for future predictions. However, when AIS increases, it is also associated with an increase in TE. It happens in the cases of catastrophic changes in the morphology, as related to changes in spatial entropy. Important morphological change implies an important information flow between cells, possibly representing the cellular attempts to recover from the high morphological changes. The absence of information flow in the default behavior can indicate that the system considers its goal as reached, i.e., since neither development nor morphostasis are among the goals of the organism at this point, we see a steady degradation of the anatomy, which we can equate to aging. SE measures the entropy of the grid states. When SE is very high it corresponds to a random distribution of the states over the tissue. This random distribution can be found mainly in the cases with competency loss alone, noise alone, or both noise and competency loss. SE reveals also a different kind of aging corresponding to a loss of structure, with the loss of specific organs or the proliferation of a specific states in the tissue, as in the loss of connectivity and ANN parameters cases, meaning that the different perturbations lead to different kind of morphological degradation.

## Regeneration as the Cure for Aging

## Loss of Organs Does Not Imply the Loss of Information About the Organ

In biological systems, certain cells or tissues retain “memories” of past states, influencing future behaviors. For instance, epigenetic memory in cells allows them to “remember” previous environmental exposures or developmental cues. Even if the external trigger is removed, cells can maintain certain gene expression patterns or epigenetic marks.[
{{cite key="advs71983-bib-0095" doi="10.1098/rstb.2009.0125" pmid="19833651" label="95." text="95."}}
] Similarly, tissues may retain information about past structural organization. For example, some amphibians can regenerate limbs or eyes after they are entirely removed.[
{{cite key="advs71983-bib-0096" doi="10.1126/science.276.5309.81" pmid="9082990" label="96." text="96."}}, {{cite key="advs71983-bib-0097" doi="10.1016/j.preteyeres.2010.07.002" pmid="20638484" label="97." text="97."}}, {{cite key="advs71983-bib-0098" doi="10.1385/1-59259-270-8:415" pmid="10443382" label="98." text="98."}}
] Planarian flatworms exhibit a kind of holographic memory where, upon being cut into many pieces, each fragment of the animal regenerates everything that is missing to create a perfect and complete copy.[
{{cite key="advs71983-bib-0099" doi="10.1146/annurev.cellbio.20.010403.095114" pmid="15473858" label="99." text="99."}}, {{cite key="advs71983-bib-0100" doi="10.1002/reg2.56" pmid="27606065" label="100." text="100."}}
] This persistence of information about the systems target morphology, which serves as the setpoint for the process of anatomical homeostasis, can be implemented in a variety of biochemical, bioelectrical, and biomechanical information; thus it is important to study this important question.

In order to analyze the information dynamics during loss of organs, we computed the spatial AIS and TE (see **Figure** **7**). We observed that the loss of the eyes during aging does not imply the loss of the AIS at the location of the eye, as we can see at step 800 of Figure 7. The AIS is high and located at the position of the eyes in 100% of the cases. This suggests a memory retention in the system. For example, high AIS values at the “eye” locations in our system parallels the prepattern of the developing amphibian face consisting of regions of specialized cellular resting potential that determine the organs.[
{{cite key="advs71983-bib-0101" doi="10.1002/wsbm.1236" pmid="23897652" label="101." text="101."}}
] Even after visible features are lost, underlying patterns (like bioelectric signals or AIS) can persist, reflecting the system's inherent memory of structure. AIS measures how much information about the past states is retained in a system over time. This retention can create a lingering effect, wherein regions that previously had distinct structures (like the eyes) continue to show high AIS values. Even if the explicit structure is no longer present (e.g., the “eyes” disappear in the smiley face), the underlying system dynamics may still carry information related to those past configurations. This residual AIS indicates that the system “remembers” these regions as important parts of its past structure, maintaining high information storage due to the prior role they played.

We conclude that the loss of organs does not imply the loss of information about the organ (see example Figure 7). Following this result we decided to explore the implications for rejuvenation by inducing the regeneration of the organs in the system in the next section.

## Implication for Rejuvenation: A Simulated Experiment of Organ Restoration

The main reason for the long‐term fitness degradation in our experiments ‐ as discussed in Section 4.1 (i.e., even without artificially affected cellular competencies), is the loss of specific internal organs, such as the eyes or the mouth. Thus, we here aim to correspondingly counteract the loss of detrimentally affected organs by replacing either the entire organ or specifically reconfiguring the affected cells of the NCA with “regenerative” state information (also erasing their internal working memory by resetting their RNN state information; see Appendix A in[
{{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}
] for details).

To achieve this, we define an organ‐specific score function, ro(tk)=Ng^(tk)/N^o, that quantifies for every time‐step *t*
*k* the fraction of correctly expressed target cells Ng^(tk) out of the total number of target cells N^o of a specific organ, o∈{LeftEye,RightEye,Mouth} (c.f., blue, green, and red cells in the snapshot of the 16 × 16 smiley‐face pattern NCA in Figure 8, respectively). Whenever an organ's score falls below a predefined threshold value of *r*
o(*t*
*k*) < *r*
th, we perform an intervention to the affected organ, aiming at restoring its morphology locally. To interfere as little as possible with the NCA's inherent developmental program, we propose utilizing the initial cell states as the regenerative state information of affected cells, ci∗(tk)→ci(0) (c.f., Section 2.1). This corresponds to reconfiguring the affected cells to their initial (primordial) state at the onset of the developmental program of the NCA.

## Less is More: Organ Restoration Induction by Injecting the Regenerative Information only to Incorrectly‐Positioned Cells

We thus deploy the NCA solution discussed in Section 4.1 (c.f., Figure 4) for an extended life‐span of *t*
*A* = 1000 time steps and apply the here discussed rejuvenation interventions whenever an organ's score *r*
o(*t*
*k*) falls below a threshold value of *r*
th = 0.6. In Figure 8A,B, we respectively present the results of this procedure by either (A) resetting all cells of an affected organ with their initial configuration or (B) only resetting the particular cells of an affected organ that express different cell states than their target types. We present for both (A) and (B) the long‐term fitness scores of 10 statistically independent simulations, contrast their mean behavior with the baseline case without interventions (see Figure 4), and visualize the organ‐specific scores and the corresponding intervention events for selected individuals.

We see that method (A) is not very sustainable: Although we generally measure significant short‐term improvements in a respective organs' scores after such intervention events, the intervened organs dissolve again quickly so that after ≈25 time steps (which we set as the lower limit of two consecutive interventions, allowing for unperturbed development during this period) the organ needs to be reset again, and again. This periodic need for interventions ‐ also reflected in correspondingly oscillating fitness scores of the entire organism ‐ seems fundamental in our system and is not significantly affected by the delay between two interventions. The resulting fitness scores of the intervened individuals are only slightly improved compared to the baseline case.

Strikingly, if only the wrongly expressed cells of an affected organ are reconfigured to their initial state, as in case (B), very few of such targeted interventions (on the order of ≈5 − 15, c.f., bar plots in Figure 8B) are sufficient to sustainably restore degrading organs and allow the corresponding virtual organism to maintain its morphological integrity over an extended lifespan. The corresponding long‐term fitness scores of the rejuvenated individuals show significant improvement compared to the baseline case and can even be stabilized into a steady state of a constant value of, here, *r*
A ≈ 200; notably, the difference to the maximum fitness score of *r*
max = 256 right after the developmental stage at *t*
D = 35 arises due to the accumulative stagnation loss term *r*
S in Equation (5).

## Boundaries Matter: Organ Restoration is More Efficient with the Injection of a Differential Pattern Including the Organ Cell States and Neighboring Cell States

Although the above approach is already promising, we further investigate how including the cells at the boundary to adjacent tissue surrounding the respective organs affects regeneration in our procedure. Thus, we additionally consider the respective boundary cells for the left and right eyes in the evaluation of the respective organs' scores, but we intentionally omit the boundaries of the mouth (c.f., emphasized color‐coded cells in **Figure** **9**, similar to Figure 8); notably, the mouth is much more stable than the eyes, and its cells already occupy a substantial fraction of the face.

Deploying the same experiments as above in Section 4.4.3, we see in Figure 9 that (A) interventions reconfiguring all the cells of affected organs (now also including their respective surrounding tissue) show similar performance to the corresponding case shown in Figure 9A. However, the more targeted cell‐specific interventions depicted in Figure 9B – manipulating not only the wrongly expressed cells of an affected organ, but also the wrongly expressed cells of their respective boundaries – greatly improve the performance of restoration interventions as compared to the cases shown in Figures 8, 9 and Figure 9B. Here, an average number of as few as 5 − 6 interventions (in some cases even 1 or 2) suffice to stabilize the morphology of the here investigated 16 × 16 smiley‐face pattern organism in long lifespan experiments.

We conclude that boundaries (and more generally, relations) between organs matter in our regeneration experiments: including surrounding tissue in detecting affected organs and in subsequent regeneration experiments that specifically target the wrongly expressed cells of the affected organs can be an efficient approach for regeneration and rejuvenation applications in our system.

A different but likewise promising approach is replacing the affected organs or cells directly with their target states (rather than their respective initial states as here). However, while “transplanting” entire organs can be effective, there is little quantitative difference in rejuvenation performance between replacing cells with their target states and reconfiguring cells into their initial states. From a biological perspective, the latter approach of resetting cells to their primordial states strikes us as conceptually and technologically more feasible, as the number of specialized target states might greatly exceed the number of necessary primordial initial states: resetting cells to their initial cell state, or at least to a particular primordial cell state suitable for starting a specific morphogenetic task, could serve as a general fallback mechanism to induce regeneration of the respective (here virtual) organism by restarting the developmental program locally.

At this point, we would like to stress that the developmental program of our NCA has not been optimized either for such long lifespans or for the here‐proposed intervention experiments. The latter can thus be seen as minimally invasive ad‐hoc cellular reconfiguration interventions, i.e. a dynamic and targeted “hacking” of the organism's developmental plan by an external agent,[
{{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}
] with the external agent in this case being the researchers (us).

Overall, we conclude that such a procedure of targeted cellular interventions is a reliable approach for rejuvenation in our system.

## Discussion and Conclusion

In this paper, we aim to address a significant gap in the aging literature which, to the best of our knowledge, so far lacks computational models of aging considering cellular information processing and multi‐scale competency. We seek to address this knowledge gap by developing an evolutionary framework integrating the multi‐scale competency architecture of multicellular tissue.

Specifically, we here utilize numerical tools from Artificial Life,[
{{cite key="advs71983-bib-0066" label="66." text="66."}}
] so‐called Neural Cellular Automata (NCAs)[
{{cite key="advs71983-bib-0044" label="44." text="44."}}, {{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}, {{cite key="advs71983-bib-0072" label="72." text="72."}}
] which we trained with an evolutionary algorithm to perform self‐orchestrated targeted pattern formation, i.e., morphogenesis of a 16 × 16 smiley‐face pattern. The localized unicellular decision‐making centers in our NCA implementation are modeled by Artificial Neural Networks (ANNs), which perceive the numerical states of their direct cellular neighbors on the grid of the NCA to regulate their own cell state individually. In that way, NCAs substitute homeostatic and morphogenetic pathways of “real” multicellular biological tissue, with the NCA‐specific ANNs and numerical states respectively corresponding to cell‐internal decision‐making machinery (such as gene regulatory networks) and cell‐type expressions.

Analogously to their biological counterparts, the NCA's cells form their decisions following a global agenda, allowing the collective of cells to assume a predefined target pattern over a predefined developmental time, thus simulating the process of embryogenesis. The evolutionary algorithm selects mature phenotypes directly after the predefined developmental stage (i.e., fully grown tissue), specifically quantifying how well the cells of the corresponding NCAs can grow the facial features and organs of the 16 × 16 smiley‐face pattern in a fully self‐orchestrated and decentralized way. Notably, the NCA's cells do not in any way explicitly perceive time or their own age (in terms of simulation time steps), but their dynamics are fully governed by regulating and exchanging noisy state information on the NCA's grid. Yet, when deploying a successfully trained NCA for much longer times than necessary for development (at which stage evolutionary selection would have occurred), the tissue of the NCA expresses signs of aging, such as successively blurring boundaries between organs, or entirely losing one or more organs. We emphasize that this behavior is emergent and happens without any further intervention.

We propose that, even in the absence of accumulated cellular or genetic damage, a biological system left without any goal in the morphospace will start degrading anatomically. Using an in silico model of homeostatic morphogenesis with a multi‐scale competency architecture and information dynamics analysis, which provide a novel perspective on aging dynamics with significant implications for longevity research and regenerative medicine, we found the following: 1) Absence of long‐term morphostasis goal: aging emerges naturally after development due to the lack of an evolved regenerative goal, rather than being caused by specific detrimental properties of developmental programs (e.g., antagonistic pleiotropy or hyperfunction); 2) Acceleration factors versus root cause: cellular misdifferentiation, reduced competency, communication failures, and genetic damage all accelerate aging but are not its primary cause; 3) Information dynamics in aging: aging correlates with increased active information storage and transfer entropy, while spatial entropy measures distinguish two dynamics, i) the loss of structure and ii) morphological noise accumulation; 4) Dormant regenerative potential: despite organ loss, spatial information persists in our cybernetic tissue, indicating a memory of lost structures, which can be reactivated for organ restoration through targeted regenerative information; and 5) Optimized regeneration strategies: restoration is most efficient when regenerative information includes differential patterns of affected cells and their neighboring tissue, highlighting strategies and protocols for rejuvenation.

While the cells in our system learn to perform morphogenesis, i.e., how to grow an adult morphology successfully, we still observe aging effects in long‐term simulations even without artificially perturbing the NCAs parameters. These results suggest that development and morphostasis, while close in terms of morphological trajectories and tasks, still significantly diverge. To counteract aging, it is therefore necessary to (re)activate a developmental/regenerative goal. We explicitly demonstrated this by providing our cybernetic tissue with the necessary information for regeneration, thereby inducing rejuvenation through self‐organization at the anatomical level. Our results suggest a roadmap for rejuvenation therapies, particularly that reversing aging may imply providing a new goal to the tissue, e.g., regeneration. In other words, this suggests that activating regeneration may stop or reverse aging. As currently debated, regenerative species such as salamanders or planaria might not age at all. While already known for planaria, this is the subject of current research on salamanders. The latter not only lack senescent phenotypes, but it is indeed impossible to define an epigenetic clock for a specimen older than four years.[
{{cite key="advs71983-bib-0102" label="102." text="102."}}
] One extension to the present work will therefore involve comparing an aging system that has only been trained on morphogenesis tasks to a system that has learned to regenerate and then actively maintain morphostasis after development. Understanding their differences in terms of information dynamics will allow us to form a thorough understanding of the homeostatic loops that allow differently expressed cells in a self‐assembling tissue to maintain their integrity against adversarial attacks or thermodynamic noise.

This work also emphasized how to optimize regenerative strategies. Our results show the importance of the information at the level of the borders of integrated tissue or organs for regeneration. This importance can be found in the field of bioelectricity. Indeed, research indicates that mutations in critical neurogenesis genes, such as Notch, can lead to developmental defects.[
{{cite key="advs71983-bib-0103" doi="10.1242/dev.148007" pmid="28512196" label="103." text="103."}}
] These organ defects can be cured through the overexpression or activation of native HCN2 (hyperpolarization‐activated cyclic nucleotide‐gated) channels.[
{{cite key="advs71983-bib-0104" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" label="104." text="104."}}, {{cite key="advs71983-bib-0105" doi="10.3389/fncel.2020.00136" pmid="32528251" label="105." text="105."}}, {{cite key="advs71983-bib-0106" doi="10.1111/wrr.13032" pmid="35662339" label="106." text="106."}}
] As voltage‐sensitive ion channels, HCN2 channels respond to their cellular environment by enhancing hyperpolarization in cells that are slightly polarized, while remaining inactive in depolarized cells. This mechanism functions analogously to “contrast enhancers,” which sharpen weak differences in membrane potential (Vmem) across compartment boundaries, much as a sharpening filter brings clarity to a blurred image. In other words, HCN2 enhances and sharpens the borders in the bioelectrical pattern.

Moreover, our results suggest that a multicellular collective is capable of maintaining the memory about fully degraded features of an organism, as explicitly demonstrated here via organ regeneration experiment and information dynamics analysis. This suggests that this information is dormant and can be “retrieved” by injecting the appropriate signals that trigger regeneration in our system. This finding opens up exciting possibilities for future research, particularly in the realm of regenerative medicine and bioengineering. By understanding how cells store and retrieve hierarchical anatomical information, we could potentially develop new methods to promote regeneration in damaged tissues or organs. Additionally, exploring the mechanisms by which cells communicate and coordinate to maintain this memory could lead to breakthroughs in preventing age‐related degeneration. For example, targeting specific bioelectrical patterns or enhancing the function of key ion channels like HCN2 could help maintain tissue integrity and function over time. Furthermore, the here‐discussed principles targeting the software of life could be applied to synthetic biology and rejuvenation, where designing artificial systems with similar regenerative capabilities[
{{cite key="advs71983-bib-0107" doi="10.1016/j.isci.2019.11.023" pmid="31837520" label="107." text="107."}}, {{cite key="advs71983-bib-0108" doi="10.1016/j.gde.2019.06.014" pmid="31442749" label="108." text="108."}}
] as well as new aging treatments might become feasible.[
{{cite key="advs71983-bib-0031" doi="10.1016/j.arr.2024.102310" pmid="38636560" label="31." text="31."}}, {{cite key="advs71983-bib-0039" doi="10.1016/j.drudis.2023.103585" pmid="37059328" label="39." text="39."}}
]

While our current framework is capable of self‐assembling target patterns of heterogeneously distributed cell types, the ANN‐based decision‐making centers of our NCA's cells are implemented homogeneously: all cells of an NCA typically share the same ANN structure and parameters, and thus the same basic functionality. Yet, the cells might be configured differently and thus effectively behave heterogeneously due to cell‐specific state expressions and input relations, in short, due to their morphogenetic history. In that way, these artificial cells' functionality mirrors gene regulatory networks. Thus, further in silico studies could investigate minimally complex high‐level interventions necessary to induce robust regenerative effects in affected tissue simply by reconfiguring the cellular collective locally. Furthermore, allowing cell‐specific functional mutations during the lifetime of such virtual organisms might be an intriguing way to study morphogenetic and aging‐related implications of heterogeneity.

Our results validate aspects of both damage‐based and programmatic theories of aging[
{{cite key="advs71983-bib-0001" label="1." text="1."}}, {{cite key="advs71983-bib-0004" doi="10.1016/j.cub.2011.07.020" pmid="21959160" label="4." text="4."}}, {{cite key="advs71983-bib-0005" label="5." text="5."}}
] but in very different ways. On the one hand, accelerated morphological decline (or an increased rate of aging) in our system mainly originates from: increasing cellular misdiffentiation, decreasing cellular competency, defective cell–cell communication, and accumulation of genetic damage. While these four characteristics align with damage‐based theories of aging,[
{{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}
] they are not really causal, as our system also undergoes aging in their absence. Therefore, our model tends toward programmatic theories of aging, antagonistic pleiotropy or hyperfunction,[
{{cite key="advs71983-bib-0016" doi="10.18632/oncoscience.545" pmid="34549076" label="16." text="16."}}, {{cite key="advs71983-bib-0017" doi="10.1093/emph/eoy033" pmid="30524730" label="17." text="17."}}
] or the theories of the software design flaw,[
{{cite key="advs71983-bib-0005" label="5." text="5."}}, {{cite key="advs71983-bib-0031" doi="10.1016/j.arr.2024.102310" pmid="38636560" label="31." text="31."}}
] in which the causes of aging have to be found in development. Similarly, but not analogously, we here relate aging to the absence of a developmental/regenerative or morphostatic goal, which nonetheless may imply an abnormal continuation of specific developmental pathways that are not beneficial for anatomical homeostasis. However, our results suggest that developmental programs (learned during evolution) can also qualify as regenerative pathways when “reactivated” in aging individuals, thus representing a potential protocol for a cure for aging (similarly to[
{{cite key="advs71983-bib-0109" doi="10.1038/s41586-020-2975-4" pmid="33268865" label="109." text="109."}}
]). In a sense, regeneration is learned for free and is merely dormant after development. This is an important result and indicates that we should focus our research efforts for curing aging on the reactivation of the regenerative capabilities. Additionally, our results suggest an experimental research program for regenerative medicine wherein we create an embryo‐like environment allowing the tissue to regenerate. In turn, when interpreting the NCAs' numerical states as bioelectric degrees of freedom, instead of transcriptomic cell‐state expressions, a promising approach toward innovative no‐aging or rejuvenation treatments might be to focus on high‐level control layers such as bioelectricity that encode collective anatomical goals.[
{{cite key="advs71983-bib-0031" doi="10.1016/j.arr.2024.102310" pmid="38636560" label="31." text="31."}}, {{cite key="advs71983-bib-0107" doi="10.1016/j.isci.2019.11.023" pmid="31837520" label="107." text="107."}}
]

The observation that spatial information about lost organs persists in the cybernetic tissue suggests a form of morphological memory that could be harnessed for regeneration. This resonates with the findings of Deng and Terunuma (2024), who review the potential of adoptive natural killer (NK) cell therapy in clearing senescent cells (SNCs) and alleviating senescence‐associated secretory phenotypes (SASPs) to promote longevity.[
{{cite key="advs71983-bib-0110" doi="10.1186/s12979-024-00451-2" pmid="38926847" label="110." text="110."}}
] In both frameworks, aging involves the obstruction of inherent restorative capabilities – morphological setpoints in our cybernetic tissue or latent regenerative programs in biological systems, which can be reactivated: our model does so by leveraging retained information for anatomical restoration, while NK therapy removes dysfunctional cells to allow the body's natural repair processes to re‐emerge, ultimately promoting tissue homeostasis and longevity.

Our study showed fundamental computational principles in multicellular aging systems, bridging developmental biology and aging research. We explicitly demonstrate that developmental pathways, initially used for morphogenesis, may be dormant and can be reactivated for regeneration and tissue maintenance later in life. Moreover, we observe that cells collectively retain and manipulate morphological information, indicating that targeted interventions could potentially rejuvenate or maintain tissue integrity as organisms age.

While our model offers conceptual insights into aging as a loss of goal‐directedness in morphospace, several limitations must be highlighted. The individual cells in our NCA framework are highly simplified, lacking the molecular, genetic, and signaling complexities of real biological cells, although the present NCA approach is flexible enough to provide a simulation component to a wide variety of known biological mechanisms that might be found to be involved in future work. The simulated multicellular systems are small‐scale, as are organoids currently used to screen various interventions, rather than capturing the vast complexity of full organs or entire organisms like humans. Additionally, we did not include genetic control after development and selection shadow. Although the simulations illustrate the plausibility of developmental systems evolving for maturation but not long‐term maintenance, this does not empirically prove that such mechanisms drive biological aging. These constraints highlight the need for future empirical validation and more biologically detailed models to bridge the gap between model predictions and real‐world applicability. This experimental work is however ongoing; indeed, senescent cells show a particular voltage membrane depolarization[
{{cite key="advs71983-bib-0111" doi="10.1016/j.isci.2025.113275" pmid="41054538" label="111." text="111."}}
] and their accumulation may corrupt the bioloelectrical pattern in charge of the anatomical goal.[
{{cite key="advs71983-bib-0039" doi="10.1016/j.drudis.2023.103585" pmid="37059328" label="39." text="39."}}
] It also remains critical to understand and model the dynamics of pattern memory in organisms that do not age (e.g., asexual planaria), which is an on‐going research direction in our lab.

Our loss of goal‐directedness paradigm of aging may also lead to testable predictions with existing data and raises fundamental questions about the relationship between growth patterns, goal‐directedness, and aging across biological systems. Our model predicts that indeterminate growth patterns (or regeneration) should correlate with minimal aging phenotypes, as persistent morphogenetic goals would prevent the loss of anatomical homeostasis goal that characterizes aging. This aligns with observations of negligible senescence and extreme longevity in species like lobsters, certain sharks, planaria for continuous regeneration, and some trees and fungi that maintain continuous growth throughout their lifespans.[
{{cite key="advs71983-bib-0112" doi="10.1016/j.tplants.2018.08.001" pmid="30166058" label="112." text="112."}}, {{cite key="advs71983-bib-0113" label="113." text="113."}}, {{cite key="advs71983-bib-0114" doi="10.1016/j.semcdb.2017.08.028" pmid="28818620" label="114." text="114."}}, {{cite key="advs71983-bib-0115" label="115." text="115."}}, {{cite key="advs71983-bib-0116" doi="10.1016/s1568-1637(02)00010-7" pmid="12067596" label="116." text="116."}}
] However, this raises the paradoxical question of why natural selection hasn't universally favored slow, continuous growth as an anti‐aging strategy. The answer may lie in energetic trade‐offs and ecological constraints: maintaining active morphogenetic programs requires substantial metabolic investment that may compromise reproductive success or survival under resource limitation.[
{{cite key="advs71983-bib-0117" doi="10.1038/270301a0" pmid="593350" label="117." text="117."}}, {{cite key="advs71983-bib-0118" label="118." text="118."}}
] Our model also predicts that organisms with indeterminate growth should exhibit reduced cancer incidence, as continuous morphogenetic goal‐directedness would maintain cellular coordination toward system‐level objectives rather than allowing cells to pursue lower cellular goals like cancer,[
{{cite key="advs71983-bib-0093" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="93." text="93."}}
] something we can also observe in the species mentioned above showing continuous growth.[
{{cite key="advs71983-bib-0115" label="115." text="115."}}, {{cite key="advs71983-bib-0119" doi="10.7554/eLife.11994" pmid="27642012" label="119." text="119."}}, {{cite key="advs71983-bib-0120" doi="10.1016/j.semcdb.2009.04.005" pmid="19427247" label="120." text="120."}}
] On the other hand, evolving ecosystems can be seen as learning systems.[
{{cite key="advs71983-bib-0121" doi="10.1186/s13062-015-0094-1" pmid="26643685" label="121." text="121."}}
] Populations of ever‐expanding, undying individuals with limited variability would dominate the gene pool, limiting generational turnover.[
{{cite key="advs71983-bib-0122" label="122." text="122."}}
] In contrast, organisms with finite lifespans ensure continual renewal, effectively enhancing adaptability at the system level,[
{{cite key="advs71983-bib-0123" doi="10.1016/j.jtbi.2008.02.035" pmid="18396295" label="123." text="123."}}
] positioning aging as a potential mechanism for promoting evolvability at the population level.[
{{cite key="advs71983-bib-0124" doi="10.1186/s12915-023-01716-w" pmid="37867189" label="124." text="124."}}, {{cite key="advs71983-bib-0125" doi="10.7554/eLife.92914" pmid="39485277" label="125." text="125."}}, {{cite key="advs71983-bib-0126" doi="10.1007/s10522-025-10224-z" pmid="40186042" label="126." text="126."}}
]

Overall, we focused on the loss of goal‐directedness in morphospace as the cause of the degradation within the system described in this article. However, it is also conceivable that loss of goal‐directedness could cause degradation not only within morphospace, but also at other levels within both biological and artificial systems. For example, it may be possible to counteract psychological decline during aging by providing new life goals to the organism, which is in line with resistance to cognitive decline that has been found in elderly having high engagement in social and/or physical activities.[
{{cite key="advs71983-bib-0127" doi="10.4103/1673-5374.243698" pmid="30531067" label="127." text="127."}}, {{cite key="advs71983-bib-0128" doi="10.1016/j.neubiorev.2017.04.030" pmid="28476525" label="128." text="128."}}, {{cite key="advs71983-bib-0129" doi="10.1016/S1474-4422(04)00767-7" pmid="15157849" label="129." text="129."}}
] At another level, developing new goals can also be accomplished by providing new patterns within a body (as occurs in metamorphosis[
{{cite key="advs71983-bib-0130" doi="10.1016/j.cub.2019.10.009" pmid="31794762" label="130." text="130."}}, {{cite key="advs71983-bib-0131" doi="10.1016/j.ydbio.2007.03.021" pmid="17449026" label="131." text="131."}}
]), or via communication of signals between bodies, as recently observed in cross‐embryo morphogenetic error correction effects.[
{{cite key="advs71983-bib-0132" doi="10.1038/s41467-023-44522-2" pmid="38233424" label="132." text="132."}}
] In terms of learning theory, we could ask: what is the objective of a goal‐directed system once it reached its goal? Our results may point towards the idea that a goal‐directed system that has achieved its goal becomes an aging system in a broad sense: a system slowly deviating from its goal. For a morphogenetic system, this might be reflected by a slowly degrading anatomy, a slight shift in morphospace[
{{cite key="advs71983-bib-0026" doi="10.3390/e24060819" pmid="35741540" label="26." text="26."}}
] ultimately leading to death: an anatomical configuration incompatible with life. For AI systems, a decline in performance, similarly to what has been seen with ChatGPT or other LLMs,[
{{cite key="advs71983-bib-0133" label="133." text="133."}}
] could be interpreted as aging or developmental defects after the target morphology has been reached.[
{{cite key="advs71983-bib-0044" label="44." text="44."}}
] Our results suggest that reaching a goal by generative means is completely different from maintaining it. Thus, to engineer robust and autonomous AI and intelligent robotic systems or synthetic morphology we should integrate the learning of these two different tasks.

Exploring these principles further could lead to significant advancements in delaying or reversing age‐related decline or diseases. Indeed, the loss of goal‐directedness at the morphogenetic level allows the cells to pursue their own goals; cancer (an aging‐related disease) may be seen as one such new cellular goal.[
{{cite key="advs71983-bib-0093" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="93." text="93."}}
] Integrating computational models with experimental biology might pave the way to uncover new strategies to enhance regeneration through manipulating cellular behavior, potentially extending the healthy lifespan of tissues.

Future research will focus on applying these computational insights to real‐world biological systems, aiming to develop therapies that modulate aging processes and improve recovery from injuries, thus optimizing the health span of multicellular organisms. These findings not only deepen our understanding of the aging process but also highlight the potential of using computational approaches to predict and control the dynamics of cellular systems in aging. The insights gained from this study open new avenues for research in aging and regenerative medicine, paving the way for novel interventions that could one day transform our approach to aging and chronic disease treatment.

## Conflict of Interest

The Levin lab has a sponsored research agreement with Astonishing Labs, a company seeking to impact the longevity and biomedicine of aging field.

## Acknowledgements

L.‐P.‐L, and B.‐H., contributed equally to this work. The authors thank the members of the Levin lab for helpful discussions. and Axel de Baat for helpful comments on an earlier version of the paper. B.H. acknowledged an APART‐MINT stipend by the Austrian Academy of Sciences. M.L. gratefully acknowledged the support of Grant 62212 from the John Templeton Foundation (the opinions expressed in this publication are those of the author(s) and do not necessarily reflect the views of the John Templeton Foundation) and of Astonishing Labs via a sponsored research agreement. The authors thank Julia Poirier for assistance with the manuscript.

Pio‐Lopez L., Hartl B., and Levin M., “Aging as a Loss of Goal‐Directedness: An Evolutionary Simulation and Analysis Unifying Regeneration with Anatomical Rejuvenation.” Adv. Sci.
12, no. 46 (2025): e09872. 10.1002/advs.202509872

## Data Availability Statement

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## References

de Magalhães J. P., in An Introduction to Gerontology, (Ed.: Stuart‐Hamilton I.), Cambridge University Press, Cambridge: 
2011, p. 2147.2.Partridge L., Deelen J., Slagboom P. E., Nature
2018, 561, 45.3.Hayflick L., Ann. N. Y. Acad. Sci.
2007, 1100, 1.4.Kirkwood T. B., Melov S., Curr. Biol.
2011, 21, R701.5.de Magalh aes J. P., Genome Biol.
2023, 24, 1.366095156.López‐Otín C., Blasco M. A., Partridge L., Serrano M., Kroemer G., Cell
2023, 186, 243.7.Gladyshev V. N., Kritchevsky S. B., Clarke S. G., Cuervo A. M., Fiehn O., de Magalh aes J. P., Mau T., Maes M., Moritz R. L., Niedernhofer L. J., Van Schaftingen E., Tranah G. J., Walsh K., Yura Y., Zhang B., Cummings S. R., Nat. Aging
2021, 1, 1096.8.Kennedy B. K., Berger S. L., Brunet A., Campisi J., Cuervo A. M., Epel E. S., Franceschi C., Lithgow G. J., Morimoto R. I., Pessin J. E., Rando T. A., Richardson A., Schadt E. E., Wyss‐Coray T., Sierra F., Cell
2014, 159, 709.9.Wensink M. J., Cohen A. A., Front. Cell Dev. Biol.
2022, 9, 671208.10.de Magalh aes J. P., Church G. M., Physiology
2005, 20, 252.1602451311.Gems D., Ageing Res. Rev.
2022, 74, 101557.12.Skulachev M., Skulachev V., Biochemistry (Moscow)
2014, 79, 977.13.Gems D., Kern C. C., Ageing Res. Rev.
2024, 101, 102527.14.Raffaelli Q., Mills C., Christoff K., Exp. Brain Res.
2018, 236, 2451.15.Blagosklonny M. V., Aging (Albany NY)
2012, 4, 861.16.Blagosklonny M. V., Oncoscience
2021, 8, 103.17.Austad S. N., Hoffman J. M., Evol Med Public Health
2018, 2018, 287.18.Harris A. K., Biosystems
2018, 173, 65.3026892519.Pezzulo G., Levin M., J. R. Soc., Interface
2016, 13, 20160555.20.Levin M., Biochem. Biophys. Res. Commun.
2021, 564, 114.21.Hartl B., Levin M., Trends Genet.
2025, 41, 480.22.Levin M., Front. Syst. Neurosci.
2022, 16, 768201.23.Levin M., Cell. Mol. Life Sci.
2023, 80, 142.24.Lobo D., Solano M., Bubenik G. A., Levin M., J. R. Soc., Interface
2014, 11, 20130918.25.Mitchell K. J., Cheney N., Trends Genet.
2025, 41, 462.26.Fields C., Levin M., Entropy
2022, 24, 819.27.Levin M., in Evolution “On Purpose”: Teleonomy in Living Systems, The MIT Press, Cambridge: 
McMillen P., Levin M., Commun. Biol.
2024, 7, 378.29.Lagasse E., Levin M., Trends Mol. Med.
2023, 29, 687.30.Levin M., Front. Psychol.
2019, 10, 2688.31.Pio‐Lopez L., Levin M., Ageing Res. Rev.
2024, 97, 102310.32.Yang J.‐H., Hayano M., Griffin P. T., Amorim J. A., Bonkowski M. S., Apostolides J. K., Salfati E. L., Blanchette M., Munding E. M., Bhakta M., Chew Y. C., Guo W., Yang X., Maybury‐Lewis S., Tian X., Ross J. M., Coppotelli G., Meer M. V., Rogers‐Hammond R., Vera D. L., Lu Y. R., Pippin J. W., Creswell M. L., Dou Z., Xu C., Mitchell S. J., Das A., O'Connell B. L., Thakur S., Kane A. E., et al., Cell
2023, 186, 305.33.Pio‐Lopez L., Kuchling F., Tung A., Pezzulo G., Levin M., Front. Comput. Neurosci.
2022, 16, 988977.34.Montague P. R., Dolan R. J., Friston K. J., Dayan P., Trends Cogn. Sci.
2012, 16, 72.35.Pezzulo G., Levin M., Integr. Biol.
2015, 7, 1487.36.Moskalev A., Guvatova Z., Lopes I. D. A., Beckett C. W., Kennedy B. K., De Magalhaes J. P., Makarov A. A., Trends Endocrinol. Metab.
2022, 33, 266.37.Kenyon C. J., Nature
2010, 464, 504.38.Mahmoudi S., Xu L., Brunet A., Nat. Cell Biol.
2019, 21, 32.39.Pio‐Lopez L., Levin M., Drug Discovery Today
2023, 28, 103585.40.Levin M., Regener. Med.
2011, 6, 667.41.Sharpe J., Development
2017, 144, 4214.42.Pastor‐Escuredo D., del Álamo J. C., Front. Phys.
2020, 8, 31.43.Stillman N. R., Mayor R., in Seminars in Cell & Developmental Biology, vol. 147, Elsevier, Amsterdam: 
2023, pp. 83–90.44.Mordvintsev A., Randazzo E., Niklasson E., Levin M., Distill
2020, 5, 2.45.Pio‐Lopez L., Bischof J., LaPalme J. V., Levin M., Interface Focus
2023, 13, 20220072.46.Hartl B., Risi S., Levin M., Entropy
2024, 26, 7.47.Grasso C., Bongard J. C., in GECCO '22: Genetic and Evolutionary Computation Conference, Companion Volume, Boston, Massachusetts, USA, July 9‐13, 2022, (Eds: Fieldsend J. E., Wagner M.), ACM, New York: 
2022, pp. 108–111.48.From Cells to Societies: Collective Learning across Scales49.Mordvintsev A., Randazzo E., Fouts C., in Artificial Life Conference Proceedings 34, vol. 2022, MIT Press One Rogers Street, Cambridge, MA, 2022, p. 65.50.McAuley M. T., Kenny R. A., Kirkwood T. B., Wilkinson D. J., Jones J. J., Miller V. M., BMC Neurosci
2009, 10, 1.51.Viktorov A., Kholodnov V., Gladkikh V., Alekhnovich A., Adv Gerontol
2013, 3, 255.52.Xue H., Xian B., Dong D., Xia K., Zhu S., Zhang Z., Hou L., Zhang Q., Zhang Y., Han J.‐D. J., Mol. Syst. Biol.
2007, 3, 147.53.Mc Auley M. T., Mooney K. M., Interdiscip Top Gerontol
2015, 40, 35.54.Cavuoti L., Sacco F., Randazzo E., Levin M., in ALIFE 2022: The 2022 Conference on Artificial Life, Artificial Life Conference Proceedings, MIT Press, Cambridge: 
2022, p. 38.55.Randazzo E., Mordvintsev A., Niklasson E., Levin M., Distill
2021, 6, e00027.56.From Cells to Societies: Collective Learning across Scales57.Gawne R., McKenna K. Z., Levin M., BioEssays
2020, 42, 1900245.58.Noble D., Philos. Trans. R. Soc., A
2008, 366, 3001.59.Ellis G. F., Trans. Royal Soc. South Africa
2008, 63, 69.60.Auletta G., Ellis G. F., Jaeger L., J. R. Soc., Interface
2008, 5, 1159.61.Walker S. I., Cisneros L., Davies P. C., in ALIFE 2012: The Thirteenth International Conference on the Synthesis and Simulation of Living Systems, Artificial Life Conference Proceedings, MIT Press, East Lansing, MI, USA, 2012, pp. 283–290.62.Scerri E. R., Interface Focus
2012, 2, 20.63.Okasha S., Interface focus
2012, 2, 49.64.Hall D. G., Cognit. Psychol.
1998, 37, 28.978706165.Mathews J., Chang A. J., Devlin L., Levin M., Patterns
2023, 4, 5.66.Langton C. G., Artificial Life: An Overview, Mit Press, Cambridge: 
Von Neumann J., Burks A. W., IEEE Trans. Neural Networks
1966, 5, 3.68.Wolfram S., A New Kind of Science, Wolfram Media, Illinois, USA: 
Cook M., Complex Syst.
2004, 15, 140.70.Chan B. W.‐C., Complex Syst.
2019, 28, 251286.71.Gardner M., Sci. Am.
1970, 223, 120.72.Li X., Yeh A. G.‐O., Int. J. Geogr. Inf. Sci.
2002, 16, 323.73.Hartl B., Levin M., Zöttl A., Commun. Phys.
2025, 8, 1.74.McMillen P., Levin M., Commun. Biol.
2024, 7, 378.75.Katz Y., Fontana W., Entropy
2022, 24, 629.76.Gyurkó D. M., Veres D. V., Módos D., Lenti K., Korcsmáros T., Csermely P., in Seminars in Cancer Biology, vol. 23, Elsevier, Amsterdam: 
2013, pp. 262–269.77.Csermely P., Kunsic N., Mendik P., Kerestély M., Faragó T., Veres D. V., Tompa P., Trends Biochem. Sci.
2020, 45, 284.78.Herrera‐Delgado E., Perez‐Carrasco R., Briscoe J., Sollich P., PLoS Comput. Biol.
2018, 14, e1006003.79.Gabalda‐Sagarra M., Carey L. B., Garcia‐Ojalvo J., Chaos: An Interdiscipl. J. Nonlin. Sci.
2018, 28, 106313.80.Hansen N., Ostermeier A., Evol. Comput.
2001, 9, 159.81.Lizier J. T., Prokopenko M., Zomaya A. Y., Inf. Sci.
2012, 208, 39.82.Schreiber T., Phys. Rev. Lett.
2000, 85, 461.83.Vandenberg L. N., Morrie R. D., Adams D. S., Dev. Dyn.
2011, 240, 1889.84.Sutton R. S., Barto A. G., Reinforcement Learning: An Introduction, The MIT Press, Cambridge: 
Tang Y., Ha D., in Advances in Neural Information Processing Systems 34: Annual Conference on Neural Information Processing Systems 2021, NeurIPS 2021, December 6‐14, 2021, virtual (Eds: Ranzato M., Beygelzimer A., Dauphin Y. N., Liang P., Vaughan J. W.), Curran Associates, Inc, Red Hook, NY, USA: 
2021, pp. 22574–22587.86.Rumelhart D. E., Hinton G. E., Williams R. J., Learning internal representations by error propagation, MIT Press, Cambridge, MA, USA, 1986, p. 318362.87.Hiscock T. W., BMC Bioinformatics
2019, 20, 214.88.MacKay D. J., Information theory, inference and learning algorithms, Cambridge university press, Cambridge: 
Vandenberg L. N., Morrie R. D., Adams D. S., Dev. Dyn.
2011, 240, 1889.90.Mitchell A., Lim W., BioEssays
2016, 38, 845.91.Aasen T., Hodgins M. B., Edward M., Graham S. V., Oncogene
2003, 22, 7969.92.Leithe E., Sirnes S., Omori Y., Rivedal E., Crit. Rev. Oncog.
2006, 12, 225.93.Levin M., Prog. Biophys. Mol. Biol.
2021, 165, 102.94.Miller H. A., Dean E. S., Pletcher S. D., Leiser S. F., Elife
2020, 9, e62659.95.Turner B. M., Philos. Trans. Royal Soc. B: Biol. Sci.
2009, 364, 3403.96.Brockes J. P., Science
1997, 276, 81.97.Henry J. J., Tsonis P. A., Prog. Retin. Eye Res.
2010, 29, 543.98.Maden M., Axolotl/newt, Humana Press, Totowa, NJ, 1999, pp. 415–428.99.Reddien P. W., Alvarado A. S., Annu. Rev. Cell Dev. Biol.
2004, 20, 725.100.Owlarn S., Bartscherer K., Regeneration
2016, 3, 139.101.Levin M., Wiley Interdiscip. Rev. Syst. Biol. Med.
2013, 5, 657.102.Haluza Y., Zoller J. A., Lu A. T., Walters H. E., Lachnit M., Lowe R., Haghani A., Brooke R. T., Park N., Yun M. H., Horvath S., 
BioRxiv

2024, 2024–09.103.Mašek J., Andersson E. R., Development
2017, 144, 1743.104.Pai V. P., Lemire J. M., Paré J.‐F., Lin G., Chen Y., Levin M., J. Neurosci.
2015, 35, 4366.105.Pai V. P., Cervera J., Mafe S., Willocq V., Lederer E. K., Levin M., Front. Cell. Neurosci.
2020, 14, 136.106.Pai V. P., Levin M., Wound Repair Regener.
2022, 30, 681.107.Levin M., Selberg J., Rolandi M., Iscience
2019, 22, 519.108.Whited J. L., Levin M., Curr. Opin. Genet. Dev.
2019, 57, 61.109.Lu Y., Brommer B., Tian X., Krishnan A., Meer M., Wang C., Vera D. L., Zeng Q., Yu D., Bonkowski M. S., Yang J.‐H., Zhou S., Hoffmann E. M., Karg M. M., Schultz M. B., Kane A. E., Davidsohn N., Korobkina E., Chwalek K., Rajman L. A., Church G. M., Hochedlinger K., Gladyshev V. N., Horvath S., Levine M. E., Gregory‐Ksander M. S., Ksander B. R., He Z., Sinclair D. A., Nature
2020, 588, 124.110.Deng X., Terunuma H., Immun. Ageing
2024, 21, 43.111.Sediqi H., Levin M., 
iScience

2025, 28.112.Munné‐Bosch S., Trends Plant Sci.
2018, 23, 985.113.Sheehy M., Bannister R., Wickins J., Shelton P., Can. J. Fish. Aquat.Sci.
1999, 56, 1904.114.Sahu S., Dattani A., Aboobaker A. A., In Semin. Cell Dev. Biol, vol. 70, Elsevier, Amsterdam: 
2017, pp. 108–121.115.Edwards J. E., Hiltz E., Broell F., Bushnell P. G., Campana S. E., Christiansen J. S., Devine B. M., Gallant J. J., Hedges K. J., MacNeil M. A., McMeans B. C., Nielsen J., Præbel K., Skomal G. B., Steffensen J. F., Walter R. P., Watanabe Y. Y., VanderZwaag D. L., Husse N. E., Front. Mar. Sci.
2019, 6, 87.116.Osiewacz H. D., Ageing Res. Rev.
2002, 1, 425.117.Kirkwood T. B., Nature
1977, 270, 301.118.Williams G. C., Sci. Aging Knowl. Environ.
2001, 2001, cp13.119.Sulak M., Fong L., Mika K., Chigurupati S., Yon L., Mongan N. P., Emes R. D., Lynch V. J., elife
2016, 5, e11994.120.Oviedo N. J., Beane W. S., in Semin. Cell Dev. Biol, vol. 20, Elsevier, Amsterdam: 
2009, pp. 557–564.121.Power D. A., Watson R. A., Szathmáry E., Mills R., Powers S. T., Doncaster C. P., Czapp B., Biol. Direct
2015, 10, 69.122.Weismann A., Essays upon Heredity and Kindred Biological Problems, Clarendon Press, Oxford, 1891.123.Goldsmith T. C., J. Theor. Biol.
2008, 252, 764.124.Szilágyi A., Czárán T., Santos M., Szathmáry E., BMC Biology
2023, 21, 230.125.Roget T., MacMurray C., Jolivet P., Méléard S., Rera M., eLife
2024, 13, RP92914.126.Fontana A., Kyriazis M., Biogerontology
2025, 26, 87.127.Dause T. J., Kirby E. D., Neural Regener. Res.
2019, 14, 39.128.Bettio L. E., Rajendran L., Gil‐Mohapel J., Neurosci. Biobehav. Rev.
2017, 79, 66.129.Fratiglioni L., Paillard‐Borg S., Winblad B., Lancet Neurol.
2004, 3, 343.130.Truman J. W., Curr. Biol.
2019, 29, R1252.131.Brown D. D., Cai L., Dev. Biol.
2007, 306, 20.132.Tung A., Sperry M. M., Clawson W., Pavuluri A., Bulatao S., Yue M., Flores R. M., Pai V. P., McMillen P., Kuchling F., Levin M., Nat. Commun.
2024, 15, 535.133.Chen L., Zaharia M., Zou J., Harvard Data Sci. Rev.
2024, 6, 2.

## Associated Data

## Data Availability Statement

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## Bibliography

- {{cite key="advs71983-bib-0001" label="1." text="1."}}  (2011). de Magalhães J. P., in An Introduction to Gerontology, (Ed.: Stuart‐Hamilton I.), Cambridge University Press, Cambridge: 
2011, p. 2147.
- {{cite key="advs71983-bib-0002" doi="10.1038/s41586-018-0457-8" pmid="30185958" label="2." text="2."}}  (2018). Partridge L., Deelen J., Slagboom P. E., Nature
2018, 561, 45.
- {{cite key="advs71983-bib-0003" doi="10.1196/annals.1395.001" pmid="17460161" label="3." text="3."}}  (2007). Hayflick L., Ann. N. Y. Acad. Sci.
2007, 1100, 1.
- {{cite key="advs71983-bib-0004" doi="10.1016/j.cub.2011.07.020" pmid="21959160" label="4." text="4."}}  (2011). Kirkwood T. B., Melov S., Curr. Biol.
2011, 21, R701.
- {{cite key="advs71983-bib-0005" label="5." text="5."}}  (2023). de Magalh aes J. P., Genome Biol.
2023, 24, 1.36609515
- {{cite key="advs71983-bib-0006" doi="10.1016/j.cell.2022.11.001" pmid="36599349" label="6." text="6."}}  (2023). López‐Otín C., Blasco M. A., Partridge L., Serrano M., Kroemer G., Cell
2023, 186, 243.
- {{cite key="advs71983-bib-0007" doi="10.1038/s43587-021-00150-3" pmid="36846190" label="7." text="7."}}  (2021). Gladyshev V. N., Kritchevsky S. B., Clarke S. G., Cuervo A. M., Fiehn O., de Magalh aes J. P., Mau T., Maes M., Moritz R. L., Niedernhofer L. J., Van Schaftingen E., Tranah G. J., Walsh K., Yura Y., Zhang B., Cummings S. R., Nat. Aging
2021
- {{cite key="advs71983-bib-0008" doi="10.1016/j.cell.2014.10.039" pmid="25417146" label="8." text="8."}}  (2014). Kennedy B. K., Berger S. L., Brunet A., Campisi J., Cuervo A. M., Epel E. S., Franceschi C., Lithgow G. J., Morimoto R. I., Pessin J. E., Rando T. A., Richardson A., Schadt E. E., Wyss‐Coray T., Sierra F., Cell
2014, 159, 709.
- {{cite key="advs71983-bib-0009" doi="10.3389/fcell.2021.671208" pmid="35047490" label="9." text="9."}}  (2022). Wensink M. J., Cohen A. A., Front. Cell Dev. Biol.
2022, 9, 671208.
- {{cite key="advs71983-bib-0010" label="10." text="10."}}  (2005). de Magalh aes J. P., Church G. M., Physiology
2005, 20, 252.16024513
- {{cite key="advs71983-bib-0011" doi="10.1016/j.arr.2021.101557" pmid="34990845" label="11." text="11."}}  (2022). Gems D., Ageing Res. Rev.
2022, 74, 101557.
- {{cite key="advs71983-bib-0012" doi="10.1134/S0006297914100010" pmid="25519058" label="12." text="12."}}  (2014). Skulachev M., Skulachev V., Biochemistry (Moscow)
2014, 79, 977.
- {{cite key="advs71983-bib-0013" doi="10.1016/j.arr.2024.102527" pmid="39374830" label="13." text="13."}}  (2024). Gems D., Kern C. C., Ageing Res. Rev.
2024, 101, 102527.
- {{cite key="advs71983-bib-0014" doi="10.1007/s00221-017-4922-7" pmid="28352947" label="14." text="14."}}  (2018). Raffaelli Q., Mills C., Christoff K., Exp. Brain Res.
2018, 236, 2451.
- {{cite key="advs71983-bib-0015" doi="10.18632/aging.100525" pmid="23425777" label="15." text="15."}}  (2012). Blagosklonny M. V., Aging (Albany NY)
2012, 4, 861.
- {{cite key="advs71983-bib-0016" doi="10.18632/oncoscience.545" pmid="34549076" label="16." text="16."}}  (2021). Blagosklonny M. V., Oncoscience
2021, 8, 103.
- {{cite key="advs71983-bib-0017" doi="10.1093/emph/eoy033" pmid="30524730" label="17." text="17."}}  (2018). Austad S. N., Hoffman J. M., Evol Med Public Health
2018, 2018, 287.
- {{cite key="advs71983-bib-0018" label="18." text="18."}}  (2018). Harris A. K., Biosystems
2018, 173, 65.30268925
- {{cite key="advs71983-bib-0019" doi="10.1098/rsif.2016.0555" pmid="27807271" label="19." text="19."}}  (2016). Pezzulo G., Levin M., J. R. Soc., Interface
2016, 13, 20160555.
- {{cite key="advs71983-bib-0020" doi="10.1016/j.bbrc.2020.10.077" pmid="33162026" label="20." text="20."}}  (2021). Levin M., Biochem. Biophys. Res. Commun.
2021, 564, 114.
- {{cite key="advs71983-bib-0021" doi="10.1016/j.tig.2025.04.002" pmid="40500652" label="21." text="21."}}  (2025). Hartl B., Levin M., Trends Genet.
2025, 41, 480.
- {{cite key="advs71983-bib-0022" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="22." text="22."}}  (2022). Levin M., Front. Syst. Neurosci.
2022, 16, 768201.
- {{cite key="advs71983-bib-0023" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="23." text="23."}}  (2023). Levin M., Cell. Mol. Life Sci.
2023, 80, 142.
- {{cite key="advs71983-bib-0024" doi="10.1098/rsif.2013.0918" pmid="24402915" label="24." text="24."}}  (2014). Lobo D., Solano M., Bubenik G. A., Levin M., J. R. Soc., Interface
2014, 11, 20130918.
- {{cite key="advs71983-bib-0025" doi="10.1016/j.tig.2025.01.008" pmid="39934051" label="25." text="25."}}  (2025). Mitchell K. J., Cheney N., Trends Genet.
2025, 41, 462.
- {{cite key="advs71983-bib-0026" doi="10.3390/e24060819" pmid="35741540" label="26." text="26."}}  (2022). Fields C., Levin M., Entropy
2022, 24, 819.
- {{cite key="advs71983-bib-0027" label="27." text="27."}}  (2023). Levin M., in Evolution “On Purpose”: Teleonomy in Living Systems, The MIT Press, Cambridge: 
2023.
- {{cite key="advs71983-bib-0028" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="28." text="28."}}  (2024). McMillen P., Levin M., Commun. Biol.
2024, 7, 378.
- {{cite key="advs71983-bib-0029" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="29." text="29."}}  (2023). Lagasse E., Levin M., Trends Mol. Med.
2023, 29, 687.
- {{cite key="advs71983-bib-0030" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="30." text="30."}}  (2019). Levin M., Front. Psychol.
2019, 10, 2688.
- {{cite key="advs71983-bib-0031" doi="10.1016/j.arr.2024.102310" pmid="38636560" label="31." text="31."}}  (2024). Pio‐Lopez L., Levin M., Ageing Res. Rev.
2024, 97, 102310.
- {{cite key="advs71983-bib-0032" doi="10.1016/j.cell.2022.12.027" pmid="36638792" label="32." text="32."}}  (2023). Yang J.‐H., Hayano M., Griffin P. T., Amorim J. A., Bonkowski M. S., Apostolides J. K., Salfati E. L., Blanchette M., Munding E. M., Bhakta M., Chew Y. C., Guo W., Yang X., Maybury‐Lewis S., Tian X., Ross J. M., Coppotelli G., Meer M. V., R
- {{cite key="advs71983-bib-0033" doi="10.3389/fncom.2022.988977" pmid="36507307" label="33." text="33."}}  (2022). Pio‐Lopez L., Kuchling F., Tung A., Pezzulo G., Levin M., Front. Comput. Neurosci.
2022, 16, 988977.
- {{cite key="advs71983-bib-0034" doi="10.1016/j.tics.2011.11.018" pmid="22177032" label="34." text="34."}}  (2012). Montague P. R., Dolan R. J., Friston K. J., Dayan P., Trends Cogn. Sci.
2012, 16, 72.
- {{cite key="advs71983-bib-0035" doi="10.1039/c5ib00221d" pmid="26571046" label="35." text="35."}}  (2015). Pezzulo G., Levin M., Integr. Biol.
2015, 7, 1487.
- {{cite key="advs71983-bib-0036" doi="10.1016/j.tem.2022.01.007" pmid="35183431" label="36." text="36."}}  (2022). Moskalev A., Guvatova Z., Lopes I. D. A., Beckett C. W., Kennedy B. K., De Magalhaes J. P., Makarov A. A., Trends Endocrinol. Metab.
2022, 33, 266.
- {{cite key="advs71983-bib-0037" doi="10.1038/nature08980" pmid="20336132" label="37." text="37."}}  (2010). Kenyon C. J., Nature
2010, 464, 504.
- {{cite key="advs71983-bib-0038" doi="10.1038/s41556-018-0206-0" pmid="30602763" label="38." text="38."}}  (2019). Mahmoudi S., Xu L., Brunet A., Nat. Cell Biol.
2019, 21, 32.
- {{cite key="advs71983-bib-0039" doi="10.1016/j.drudis.2023.103585" pmid="37059328" label="39." text="39."}}  (2023). Pio‐Lopez L., Levin M., Drug Discovery Today
2023, 28, 103585.
- {{cite key="advs71983-bib-0040" doi="10.2217/rme.11.69" pmid="22050517" label="40." text="40."}}  (2011). Levin M., Regener. Med.
2011, 6, 667.
- {{cite key="advs71983-bib-0041" doi="10.1242/dev.151274" pmid="29183935" label="41." text="41."}}  (2017). Sharpe J., Development
2017, 144, 4214.
- {{cite key="advs71983-bib-0042" label="42." text="42."}}  (2020). Pastor‐Escuredo D., del Álamo J. C., Front. Phys.
2020, 8, 31.
- {{cite key="advs71983-bib-0043" doi="10.1016/j.semcdb.2023.02.001" pmid="36754751" label="43." text="43."}}  (2023). Stillman N. R., Mayor R., in Seminars in Cell & Developmental Biology, vol. 147, Elsevier, Amsterdam: 
2023, pp. 83–90.
- {{cite key="advs71983-bib-0044" label="44." text="44."}}  (2020). Mordvintsev A., Randazzo E., Niklasson E., Levin M., Distill
2020, 5, 2.
- {{cite key="advs71983-bib-0045" doi="10.1098/rsfs.2022.0072" pmid="37065270" label="45." text="45."}}  (2023). Pio‐Lopez L., Bischof J., LaPalme J. V., Levin M., Interface Focus
2023, 13, 20220072.
- {{cite key="advs71983-bib-0046" doi="10.3390/e26070532" pmid="39056895" label="46." text="46."}}  (2024). Hartl B., Risi S., Levin M., Entropy
2024, 26, 7.
- {{cite key="advs71983-bib-0047" label="47." text="47."}}  (2022). Grasso C., Bongard J. C., in GECCO '22: Genetic and Evolutionary Computation Conference, Companion Volume, Boston, Massachusetts, USA, July 9‐13, 2022, (Eds: Fieldsend J. E., Wagner M.), ACM, New York: 
2022, pp. 108–111.
- {{cite key="advs71983-bib-0048" label="48." text="48."}}  (2022). Najarro E., Sudhakaran S., Glanois C., Risi S., in 
From Cells to Societies: Collective Learning across Scales, ICLR 2022 Workshop
2022.
- {{cite key="advs71983-bib-0049" label="49." text="49."}}  (2022). Mordvintsev A., Randazzo E., Fouts C., in Artificial Life Conference Proceedings 34, vol. 2022, MIT Press One Rogers Street, Cambridge, MA, 2022, p. 65.
- {{cite key="advs71983-bib-0050" doi="10.1186/1471-2202-10-26" pmid="19320982" label="50." text="50."}}  (2009). McAuley M. T., Kenny R. A., Kirkwood T. B., Wilkinson D. J., Jones J. J., Miller V. M., BMC Neurosci
2009, 10, 1.
- {{cite key="advs71983-bib-0051" pmid="24003728" label="51." text="51."}}  (2013). Viktorov A., Kholodnov V., Gladkikh V., Alekhnovich A., Adv Gerontol
2013, 3, 255.
- {{cite key="advs71983-bib-0052" doi="10.1038/msb4100189" pmid="18059442" label="52." text="52."}}  (2007). Xue H., Xian B., Dong D., Xia K., Zhu S., Zhang Z., Hou L., Zhang Q., Zhang Y., Han J.‐D. J., Mol. Syst. Biol.
2007, 3, 147.
- {{cite key="advs71983-bib-0053" doi="10.1159/000364928" pmid="25341511" label="53." text="53."}}  (2015). Mc Auley M. T., Mooney K. M., Interdiscip Top Gerontol
2015, 40, 35.
- {{cite key="advs71983-bib-0054" label="54." text="54."}}  (2022). Cavuoti L., Sacco F., Randazzo E., Levin M., in ALIFE 2022: The 2022 Conference on Artificial Life, Artificial Life Conference Proceedings, MIT Press, Cambridge: 
2022, p. 38.
- {{cite key="advs71983-bib-0055" label="55." text="55."}}  (2021). Randazzo E., Mordvintsev A., Niklasson E., Levin M., Distill
2021, 6, e00027.
- {{cite key="advs71983-bib-0056" label="56." text="56."}}  (2022). Pontes‐Filho S., Walker K., Najarro E., Nichele S., Risi S., in 
From Cells to Societies: Collective Learning across Scales, ICLR 2022 Workshop
2022.
- {{cite key="advs71983-bib-0057" doi="10.1002/bies.201900245" pmid="32608061" label="57." text="57."}}  (2020). Gawne R., McKenna K. Z., Levin M., BioEssays
2020, 42, 1900245.
- {{cite key="advs71983-bib-0058" doi="10.1098/rsta.2008.0086" pmid="18559318" label="58." text="58."}}  (2008). Noble D., Philos. Trans. R. Soc., A
2008, 366, 3001.
- {{cite key="advs71983-bib-0059" label="59." text="59."}}  (2008). Ellis G. F., Trans. Royal Soc. South Africa
2008, 63, 69.
- {{cite key="advs71983-bib-0060" doi="10.1098/rsif.2008.0018" pmid="18319208" label="60." text="60."}}  (2008). Auletta G., Ellis G. F., Jaeger L., J. R. Soc., Interface
2008, 5, 1159.
- {{cite key="advs71983-bib-0061" label="61." text="61."}}  (2012). Walker S. I., Cisneros L., Davies P. C., in ALIFE 2012: The Thirteenth International Conference on the Synthesis and Simulation of Living Systems, Artificial Life Conference Proceedings, MIT Press, East Lansing, MI, USA, 2012, pp. 283–290.
- {{cite key="advs71983-bib-0062" doi="10.1098/rsfs.2011.0061" pmid="23386957" label="62." text="62."}}  (2012). Scerri E. R., Interface Focus
2012, 2, 20.
- {{cite key="advs71983-bib-0063" doi="10.1098/rsfs.2011.0046" pmid="23386959" label="63." text="63."}}  (2012). Okasha S., Interface focus
2012, 2, 49.
- {{cite key="advs71983-bib-0064" label="64." text="64."}}  (1998). Hall D. G., Cognit. Psychol.
1998, 37, 28.9787061
- {{cite key="advs71983-bib-0065" doi="10.1016/j.patter.2023.100737" pmid="37223267" label="65." text="65."}}  (2023). Mathews J., Chang A. J., Devlin L., Levin M., Patterns
2023, 4, 5.
- {{cite key="advs71983-bib-0066" label="66." text="66."}}  (1997). Langton C. G., Artificial Life: An Overview, Mit Press, Cambridge: 
1997.
- {{cite key="advs71983-bib-0067" label="67." text="67."}}  (1966). Von Neumann J., Burks A. W., IEEE Trans. Neural Networks
1966, 5, 3.
- {{cite key="advs71983-bib-0068" label="68." text="68."}}  (2002). Wolfram S., A New Kind of Science, Wolfram Media, Illinois, USA: 
2002.
- {{cite key="advs71983-bib-0069" label="69." text="69."}}  (2004). Cook M., Complex Syst.
2004, 15, 140.
- {{cite key="advs71983-bib-0070" label="70." text="70."}}  (2019). Chan B. W.‐C., Complex Syst.
2019, 28, 251286.
- {{cite key="advs71983-bib-0071" label="71." text="71."}}  (1970). Gardner M., Sci. Am.
1970, 223, 120.
- {{cite key="advs71983-bib-0072" label="72." text="72."}}  (2002). Li X., Yeh A. G.‐O., Int. J. Geogr. Inf. Sci.
2002, 16, 323.
- {{cite key="advs71983-bib-0073" label="73." text="73."}}  (2025). Hartl B., Levin M., Zöttl A., Commun. Phys.
2025, 8, 1.
- {{cite key="advs71983-bib-0074" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="74." text="74."}}  (2024). McMillen P., Levin M., Commun. Biol.
2024, 7, 378.
- {{cite key="advs71983-bib-0075" doi="10.3390/e24050629" pmid="35626513" label="75." text="75."}}  (2022). Katz Y., Fontana W., Entropy
2022, 24, 629.
- {{cite key="advs71983-bib-0076" doi="10.1016/j.semcancer.2013.06.005" pmid="23796463" label="76." text="76."}}  (2013). Gyurkó D. M., Veres D. V., Módos D., Lenti K., Korcsmáros T., Csermely P., in Seminars in Cancer Biology, vol. 23, Elsevier, Amsterdam: 
2013, pp. 262–269.
- {{cite key="advs71983-bib-0077" doi="10.1016/j.tibs.2019.12.005" pmid="32008897" label="77." text="77."}}  (2020). Csermely P., Kunsic N., Mendik P., Kerestély M., Faragó T., Veres D. V., Tompa P., Trends Biochem. Sci.
2020, 45, 284.
- {{cite key="advs71983-bib-0078" doi="10.1371/journal.pcbi.1006003" pmid="29470492" label="78." text="78."}}  (2018). Herrera‐Delgado E., Perez‐Carrasco R., Briscoe J., Sollich P., PLoS Comput. Biol.
2018, 14, e1006003.
- {{cite key="advs71983-bib-0079" doi="10.1063/1.5039861" pmid="30384649" label="79." text="79."}}  (2018). Gabalda‐Sagarra M., Carey L. B., Garcia‐Ojalvo J., Chaos: An Interdiscipl. J. Nonlin. Sci.
2018, 28, 106313.
- {{cite key="advs71983-bib-0080" doi="10.1162/106365601750190398" pmid="11382355" label="80." text="80."}}  (2001). Hansen N., Ostermeier A., Evol. Comput.
2001, 9, 159.
- {{cite key="advs71983-bib-0081" label="81." text="81."}}  (2012). Lizier J. T., Prokopenko M., Zomaya A. Y., Inf. Sci.
2012, 208, 39.
- {{cite key="advs71983-bib-0082" doi="10.1103/PhysRevLett.85.461" pmid="10991308" label="82." text="82."}}  (2000). Schreiber T., Phys. Rev. Lett.
2000, 85, 461.
- {{cite key="advs71983-bib-0083" doi="10.1002/dvdy.22685" pmid="21761475" label="83." text="83."}}  (2011). Vandenberg L. N., Morrie R. D., Adams D. S., Dev. Dyn.
2011, 240, 1889.
- {{cite key="advs71983-bib-0084" label="84." text="84."}}  (2018). Sutton R. S., Barto A. G., Reinforcement Learning: An Introduction, The MIT Press, Cambridge: 
2018.
- {{cite key="advs71983-bib-0085" label="85." text="85."}}  (2021). Tang Y., Ha D., in Advances in Neural Information Processing Systems 34: Annual Conference on Neural Information Processing Systems 2021, NeurIPS 2021, December 6‐14, 2021, virtual (Eds: Ranzato M., Beygelzimer A., Dauphin Y. N., Liang P.,
- {{cite key="advs71983-bib-0086" label="86." text="86."}}  (1986). Rumelhart D. E., Hinton G. E., Williams R. J., Learning internal representations by error propagation, MIT Press, Cambridge, MA, USA, 1986, p. 318362.
- {{cite key="advs71983-bib-0087" doi="10.1186/s12859-019-2788-3" pmid="31029103" label="87." text="87."}}  (2019). Hiscock T. W., BMC Bioinformatics
2019, 20, 214.
- {{cite key="advs71983-bib-0088" label="88." text="88."}}  (2003). MacKay D. J., Information theory, inference and learning algorithms, Cambridge university press, Cambridge: 
2003.
- {{cite key="advs71983-bib-0089" doi="10.1002/dvdy.22685" pmid="21761475" label="89." text="89."}}  (2011). Vandenberg L. N., Morrie R. D., Adams D. S., Dev. Dyn.
2011, 240, 1889.
- {{cite key="advs71983-bib-0090" doi="10.1002/bies.201600090" pmid="27461864" label="90." text="90."}}  (2016). Mitchell A., Lim W., BioEssays
2016, 38, 845.
- {{cite key="advs71983-bib-0091" doi="10.1038/sj.onc.1206709" pmid="12970745" label="91." text="91."}}  (2003). Aasen T., Hodgins M. B., Edward M., Graham S. V., Oncogene
2003, 22, 7969.
- {{cite key="advs71983-bib-0092" doi="10.1615/critrevoncog.v12.i3-4.30" pmid="17425504" label="92." text="92."}}  (2006). Leithe E., Sirnes S., Omori Y., Rivedal E., Crit. Rev. Oncog.
2006, 12, 225.
- {{cite key="advs71983-bib-0093" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="93." text="93."}}  (2021). Levin M., Prog. Biophys. Mol. Biol.
2021, 165, 102.
- {{cite key="advs71983-bib-0094" doi="10.7554/eLife.62659" pmid="33300870" label="94." text="94."}}  (2020). Miller H. A., Dean E. S., Pletcher S. D., Leiser S. F., Elife
2020, 9, e62659.
- {{cite key="advs71983-bib-0095" doi="10.1098/rstb.2009.0125" pmid="19833651" label="95." text="95."}}  (2009). Turner B. M., Philos. Trans. Royal Soc. B: Biol. Sci.
2009, 364, 3403.
- {{cite key="advs71983-bib-0096" doi="10.1126/science.276.5309.81" pmid="9082990" label="96." text="96."}}  (1997). Brockes J. P., Science
1997, 276, 81.
- {{cite key="advs71983-bib-0097" doi="10.1016/j.preteyeres.2010.07.002" pmid="20638484" label="97." text="97."}}  (2010). Henry J. J., Tsonis P. A., Prog. Retin. Eye Res.
2010, 29, 543.
- {{cite key="advs71983-bib-0098" doi="10.1385/1-59259-270-8:415" pmid="10443382" label="98." text="98."}}  (1999). Maden M., Axolotl/newt, Humana Press, Totowa, NJ, 1999, pp. 415–428.
- {{cite key="advs71983-bib-0099" doi="10.1146/annurev.cellbio.20.010403.095114" pmid="15473858" label="99." text="99."}}  (2004). Reddien P. W., Alvarado A. S., Annu. Rev. Cell Dev. Biol.
2004, 20, 725.
- {{cite key="advs71983-bib-0100" doi="10.1002/reg2.56" pmid="27606065" label="100." text="100."}}  (2016). Owlarn S., Bartscherer K., Regeneration
2016, 3, 139.
- {{cite key="advs71983-bib-0101" doi="10.1002/wsbm.1236" pmid="23897652" label="101." text="101."}}  (2013). Levin M., Wiley Interdiscip. Rev. Syst. Biol. Med.
2013, 5, 657.
- {{cite key="advs71983-bib-0102" label="102." text="102."}}  (2024). Haluza Y., Zoller J. A., Lu A. T., Walters H. E., Lachnit M., Lowe R., Haghani A., Brooke R. T., Park N., Yun M. H., Horvath S., 
BioRxiv

2024, 2024–09.
- {{cite key="advs71983-bib-0103" doi="10.1242/dev.148007" pmid="28512196" label="103." text="103."}}  (2017). Mašek J., Andersson E. R., Development
2017, 144, 1743.
- {{cite key="advs71983-bib-0104" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" label="104." text="104."}}  (2015). Pai V. P., Lemire J. M., Paré J.‐F., Lin G., Chen Y., Levin M., J. Neurosci.
2015, 35, 4366.
- {{cite key="advs71983-bib-0105" doi="10.3389/fncel.2020.00136" pmid="32528251" label="105." text="105."}}  (2020). Pai V. P., Cervera J., Mafe S., Willocq V., Lederer E. K., Levin M., Front. Cell. Neurosci.
2020, 14, 136.
- {{cite key="advs71983-bib-0106" doi="10.1111/wrr.13032" pmid="35662339" label="106." text="106."}}  (2022). Pai V. P., Levin M., Wound Repair Regener.
2022, 30, 681.
- {{cite key="advs71983-bib-0107" doi="10.1016/j.isci.2019.11.023" pmid="31837520" label="107." text="107."}}  (2019). Levin M., Selberg J., Rolandi M., Iscience
2019, 22, 519.
- {{cite key="advs71983-bib-0108" doi="10.1016/j.gde.2019.06.014" pmid="31442749" label="108." text="108."}}  (2019). Whited J. L., Levin M., Curr. Opin. Genet. Dev.
2019, 57, 61.
- {{cite key="advs71983-bib-0109" doi="10.1038/s41586-020-2975-4" pmid="33268865" label="109." text="109."}}  (2020). Lu Y., Brommer B., Tian X., Krishnan A., Meer M., Wang C., Vera D. L., Zeng Q., Yu D., Bonkowski M. S., Yang J.‐H., Zhou S., Hoffmann E. M., Karg M. M., Schultz M. B., Kane A. E., Davidsohn N., Korobkina E., Chwalek K., Rajman L. A., Church
- {{cite key="advs71983-bib-0110" doi="10.1186/s12979-024-00451-2" pmid="38926847" label="110." text="110."}}  (2024). Deng X., Terunuma H., Immun. Ageing
2024, 21, 43.
- {{cite key="advs71983-bib-0111" doi="10.1016/j.isci.2025.113275" pmid="41054538" label="111." text="111."}}  (2025). Sediqi H., Levin M., 
iScience

2025, 28.
- {{cite key="advs71983-bib-0112" doi="10.1016/j.tplants.2018.08.001" pmid="30166058" label="112." text="112."}}  (2018). Munné‐Bosch S., Trends Plant Sci.
2018, 23, 985.
- {{cite key="advs71983-bib-0113" label="113." text="113."}}  (1999). Sheehy M., Bannister R., Wickins J., Shelton P., Can. J. Fish. Aquat.Sci.
1999, 56, 1904.
- {{cite key="advs71983-bib-0114" doi="10.1016/j.semcdb.2017.08.028" pmid="28818620" label="114." text="114."}}  (2017). Sahu S., Dattani A., Aboobaker A. A., In Semin. Cell Dev. Biol, vol. 70, Elsevier, Amsterdam: 
2017, pp. 108–121.
- {{cite key="advs71983-bib-0115" label="115." text="115."}}  (2019). Edwards J. E., Hiltz E., Broell F., Bushnell P. G., Campana S. E., Christiansen J. S., Devine B. M., Gallant J. J., Hedges K. J., MacNeil M. A., McMeans B. C., Nielsen J., Præbel K., Skomal G. B., Steffensen J. F., Walter R. P., Watanabe Y.
- {{cite key="advs71983-bib-0116" doi="10.1016/s1568-1637(02)00010-7" pmid="12067596" label="116." text="116."}}  (2002). Osiewacz H. D., Ageing Res. Rev.
2002, 1, 425.
- {{cite key="advs71983-bib-0117" doi="10.1038/270301a0" pmid="593350" label="117." text="117."}}  (1977). Kirkwood T. B., Nature
1977, 270, 301.
- {{cite key="advs71983-bib-0118" label="118." text="118."}}  (2001). Williams G. C., Sci. Aging Knowl. Environ.
2001, 2001, cp13.
- {{cite key="advs71983-bib-0119" doi="10.7554/eLife.11994" pmid="27642012" label="119." text="119."}}  (2016). Sulak M., Fong L., Mika K., Chigurupati S., Yon L., Mongan N. P., Emes R. D., Lynch V. J., elife
2016, 5, e11994.
- {{cite key="advs71983-bib-0120" doi="10.1016/j.semcdb.2009.04.005" pmid="19427247" label="120." text="120."}}  (2009). Oviedo N. J., Beane W. S., in Semin. Cell Dev. Biol, vol. 20, Elsevier, Amsterdam: 
2009, pp. 557–564.
- {{cite key="advs71983-bib-0121" doi="10.1186/s13062-015-0094-1" pmid="26643685" label="121." text="121."}}  (2015). Power D. A., Watson R. A., Szathmáry E., Mills R., Powers S. T., Doncaster C. P., Czapp B., Biol. Direct
2015, 10, 69.
- {{cite key="advs71983-bib-0122" label="122." text="122."}}  (). Weismann A., Essays upon Heredity and Kindred Biological Problems, Clarendon Press, Oxford, 1891.
- {{cite key="advs71983-bib-0123" doi="10.1016/j.jtbi.2008.02.035" pmid="18396295" label="123." text="123."}}  (2008). Goldsmith T. C., J. Theor. Biol.
2008, 252, 764.
- {{cite key="advs71983-bib-0124" doi="10.1186/s12915-023-01716-w" pmid="37867189" label="124." text="124."}}  (2023). Szilágyi A., Czárán T., Santos M., Szathmáry E., BMC Biology
2023, 21, 230.
- {{cite key="advs71983-bib-0125" doi="10.7554/eLife.92914" pmid="39485277" label="125." text="125."}}  (2024). Roget T., MacMurray C., Jolivet P., Méléard S., Rera M., eLife
2024, 13, RP92914.
- {{cite key="advs71983-bib-0126" doi="10.1007/s10522-025-10224-z" pmid="40186042" label="126." text="126."}}  (2025). Fontana A., Kyriazis M., Biogerontology
2025, 26, 87.
- {{cite key="advs71983-bib-0127" doi="10.4103/1673-5374.243698" pmid="30531067" label="127." text="127."}}  (2019). Dause T. J., Kirby E. D., Neural Regener. Res.
2019, 14, 39.
- {{cite key="advs71983-bib-0128" doi="10.1016/j.neubiorev.2017.04.030" pmid="28476525" label="128." text="128."}}  (2017). Bettio L. E., Rajendran L., Gil‐Mohapel J., Neurosci. Biobehav. Rev.
2017, 79, 66.
- {{cite key="advs71983-bib-0129" doi="10.1016/S1474-4422(04)00767-7" pmid="15157849" label="129." text="129."}}  (2004). Fratiglioni L., Paillard‐Borg S., Winblad B., Lancet Neurol.
2004, 3, 343.
- {{cite key="advs71983-bib-0130" doi="10.1016/j.cub.2019.10.009" pmid="31794762" label="130." text="130."}}  (2019). Truman J. W., Curr. Biol.
2019, 29, R1252.
- {{cite key="advs71983-bib-0131" doi="10.1016/j.ydbio.2007.03.021" pmid="17449026" label="131." text="131."}}  (2007). Brown D. D., Cai L., Dev. Biol.
2007, 306, 20.
- {{cite key="advs71983-bib-0132" doi="10.1038/s41467-023-44522-2" pmid="38233424" label="132." text="132."}}  (2024). Tung A., Sperry M. M., Clawson W., Pavuluri A., Bulatao S., Yue M., Flores R. M., Pai V. P., McMillen P., Kuchling F., Levin M., Nat. Commun.
2024, 15, 535.
- {{cite key="advs71983-bib-0133" label="133." text="133."}}  (2024). Chen L., Zaharia M., Zou J., Harvard Data Sci. Rev.
2024, 6, 2.
