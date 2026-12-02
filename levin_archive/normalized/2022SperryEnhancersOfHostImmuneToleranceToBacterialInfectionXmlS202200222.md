---
title: "Enhancers of Host Immune Tolerance to Bacterial Infection Discovered Using Linked Computational and Experimental Approaches"
year: "2022"
doi: "10.1002/advs.202200222"
source_format: "xml"
source_path: "levin_archive\papers\2022SperryEnhancersOfHostImmuneToleranceToBacterialInfection.xml"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---

# Enhancers of Host Immune Tolerance to Bacterial Infection Discovered Using Linked Computational and Experimental Approaches

## Abstract

Current therapeutic strategies against bacterial infections focus on reduction of pathogen load using antibiotics; however, stimulation of host tolerance to infection in the presence of pathogens might offer an alternative approach. Computational transcriptomics and Xenopus laevis embryos are used to discover infection response pathways, identify potential tolerance inducer drugs, and validate their ability to induce broad tolerance. Xenopus exhibits natural tolerance to Acinetobacter baumanii, Klebsiella pneumoniae, Staphylococcus aureus, and Streptococcus pneumoniae bacteria, whereas Aeromonas hydrophila and Pseudomonas aeruginosa produce lethal infections. Transcriptional profiling leads to definition of a 20‐gene signature that discriminates between tolerant and susceptible states, as well as identification of a more active tolerance response to gram negative compared to gram positive bacteria. Gene pathways associated with active tolerance in Xenopus, including some involved in metal ion binding and hypoxia, are found to be conserved across species, including mammals, and administration of a metal chelator (deferoxamine) or a HIF‐1α agonist (1,4‐DPCA) in embryos infected with lethal A. hydrophila increased survival despite high pathogen load. These data demonstrate the value of combining the Xenopus embryo infection model with computational multiomics analyses for mechanistic discovery and drug repurposing to induce host tolerance to bacterial infections.

## Introduction

1Current therapeutic strategies against bacterial infection focus on direct killing of bacteria with antibiotics or induction of immunological resistance through use of vaccines, each of which works by reducing pathogen load.[
{{cite key="advs3717-bib-0001" doi="10.1038/nri.2016.136" pmid="28044057" label="1" text="Soares et al., 2017"}}, {{cite key="advs3717-bib-0002" doi="10.1146/annurev-immunol-020711-075030" pmid="22224770" label="2" text="Ayres et al., 2012"}}
] These strategies have proven highly effective in the past, but they also have substantial disadvantages and face major challenges as development of bacterial resistance to antibiotics is becoming rampant and people must be willing to be vaccinated prior to infection to confer any defense against disease. An alternative approach is to develop therapeutics that act by augmenting host tolerance to infection in the continued presence of pathogens, rather than killing or inactivating the microbes.[
{{cite key="advs3717-bib-0001" doi="10.1038/nri.2016.136" pmid="28044057" label="1" text="Soares et al., 2017"}}, {{cite key="advs3717-bib-0002" doi="10.1146/annurev-immunol-020711-075030" pmid="22224770" label="2" text="Ayres et al., 2012"}}
] This possibility is supported by the observation that different species exhibit a wide range of tolerance to infection with the same pathogen.[
{{cite key="advs3717-bib-0003" doi="10.1086/649557" pmid="20001600" label="3" text="Warren et al., 2010"}}, {{cite key="advs3717-bib-0004" doi="10.1038/nrd4368" pmid="25190187" label="4" text="Fink et al., 2014"}}, {{cite key="advs3717-bib-0005" label="5" text="Seok et al., 2013"}}
] For example, mice achieve tolerance in their nasopharynx relative to other anatomical sites during pneumococcal infection.[
{{cite key="advs3717-bib-0006" doi="10.1073/pnas.2010428117" pmid="33318198" label="6" text="D'Mello et al., 2020"}}
] Tolerance is also seen in higher order mammals with African and Asian monkeys exhibiting greater natural tolerance compared to humans and baboons when exposed to immune stimulation with bacterial lipopolysaccharide endotoxin (LPS).[
{{cite key="advs3717-bib-0007" doi="10.1073/pnas.2015855118" pmid="33771921" label="7" text="Hawash et al., 2021"}}
] Thus, it may be possible to develop therapeutics that similarly induce a state of host tolerance to minimize infection‐related organ injury and systemic disease, which could be used as a preventative measure when entering a highly infection‐prone environment or even to prolong the survival of the patient until a more specific targeted therapy is available.

The mechanisms underlying disease tolerance seem to revolve around a sophisticated network of evolutionarily conserved stress responses that promote tissue damage control in the infected host.[
{{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
] Initiation of stress responses depends on the activation of sensors that monitor environmental conditions and homeostasis in the host, including oxygen levels, pH, glucose, and ATP.[
{{cite key="advs3717-bib-0001" doi="10.1038/nri.2016.136" pmid="28044057" label="1" text="Soares et al., 2017"}}, {{cite key="advs3717-bib-0009" doi="10.1073/pnas.1814273116" pmid="30808756" label="9" text="Napier et al., 2019"}}
] Experimental models suggest that host tolerance is associated with cellular hypoxia and upregulation of hypoxia inducible factors (HIFs), which reprogram leukocyte metabolism and control the balance of TH17/Treg cells, thereby limiting T cell‐induced pathology.[
{{cite key="advs3717-bib-0010" doi="10.1016/j.cell.2011.07.033" pmid="21871655" label="10" text="Dang et al., 2011"}}
] Oxygen levels also regulate iron uptake and copper efflux,[
{{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
] which in turn control macrophage function.[
{{cite key="advs3717-bib-0011" doi="10.1016/j.immuni.2016.02.016" pmid="26982356" label="11" text="Soares et al., 2016"}}
] In addition, metabolic reprogramming in host cells and tissues deprives infectious pathogens of essential nutrients, such as transition metals required for the function of metalloproteinases and other enzymes. Because tight regulation of iron, zinc, manganese, and copper uptake is required for pathogenic bacteria to thrive, shifts in host metabolism can produce metal starvation by sequestration or induce bacterial toxicity by releasing high concentrations of metals.[
{{cite key="advs3717-bib-0012" pmid="33886183" label="12" text="Rehder et al., 2015"}}
]

Despite increasing knowledge about the complex network of mechanisms driving tolerance in experimental models of infection, the development of therapeutics to target these mechanisms has been limited. We and others have demonstrated the usefulness of drug repurposing approaches using in vitro models, such as human organs‐on‐chips, to rapidly identify drug candidates that can be advanced into further preclinical testing and human clinical trials.[
{{cite key="advs3717-bib-0013" doi="10.1038/s41551-021-00718-9" pmid="33941899" label="13" text="Si et al., 2021"}}, {{cite key="advs3717-bib-0014" doi="10.1016/j.molcel.2019.04.001" pmid="31047795" label="14" text="Campos et al., 2019"}}, {{cite key="advs3717-bib-0015" doi="10.1038/s41467-018-05116-5" pmid="30002366" label="15" text="Cheng et al., 2018"}}
] In this study, we set out to explore if we can use integrated and iterative bioinformatics and experimental approaches to discover immune tolerance induction pathways, repurpose existing FDA approved drugs, and carry out efficacy and toxicity screening assays to identify compounds that induce tolerance to bacterial infection. The study leverages *Xenopus laevis* embryos that have not yet developed an adaptive immune system, enabling focused investigation of innate immunity without an overlapping adaptive response, which cannot be done in mammals. Importantly, we evaluated host tolerance in the context of six clinically relevant bacterial infections to maximize translatability and performed infection and drug screening studies in *Xenopus* frog embryos, which have close homology with the human genome.[
{{cite key="advs3717-bib-0016" doi="10.3389/fphys.2019.00154" pmid="30863320" label="16" text="Nenni et al., 2019"}}
] In infection‐tolerant embryos, we identified the activation of genes involved in metal ion binding, membrane transport, and oxygen transport pathways. Based on these findings, we identified existing metal ion scavengers and a HIF agonist that artificially induce tolerance to infection, prevent transcriptional changes associated with infection, and increase *Xenopus* embryo survival, which may potentially be repurposed as tolerance inducer therapeutics in the future.

## Results

2

## Xenopus Embryos Demonstrate Natural Tolerance to Multiple Bacterial Infections

2.1Similar to humans and other organisms,[
{{cite key="advs3717-bib-0003" doi="10.1086/649557" pmid="20001600" label="3" text="Warren et al., 2010"}}
]
*Xenopus* frog embryos demonstrate natural tolerance to high bacterial loads of some microorganisms.[
{{cite key="advs3717-bib-0017" doi="10.4049/jimmunol.1900459" pmid="31591148" label="17" text="Rhoo et al., 2019"}}
] We confirmed this by testing the *Xenopus* response to infection with six clinically isolated bacterial pathogens, including gram negative (*Acinetobacter baumanii*, *Klebsiella pneumoniae*, *Aeromonas hydrophila*, and *Pseudomonas aeruginosa*) and gram positive (*Staphylococcus aureus* and *Streptococcus pneumoniae*) organisms, using topical application or direct microinjection and found that the embryos tolerate infections caused by *A. baumanii*, *K. pneumoniae*, *S. aureus*, and *S. pneumoniae* bacteria without outward adverse effects (**Figure** **1** and Figure S1, Supporting Information). More than 80% of embryos survived infection with these microorganisms for up to 52 h (Figure 1A), while carrying median bacterial loads of 4.1–8.5 × 104 CFU (Figure 1B). In contrast, infection with *A. hydrophila* and *P. aeruginosa* at a similar pathogen burden led to death of *Xenopus* embryos (Figure 1A), suggesting that embryos exposed to these bacterial species are unable to shift to a tolerant state. The outward appearance of infection‐tolerant embryos was indistinguishable from uninfected embryos, whereas development was arrested in susceptible embryos, which did not survive longer than 52 h postinfection (Figure 1C).

Although the evaluation of morphology and survival metrics suggest that infection‐tolerant embryos are ostensibly similar to their uninfected counterparts, we found that evaluation of both survival and infection burden provided the clearest measurement of an embryo's biological state, as previously observed by others.[
{{cite key="advs3717-bib-0017" doi="10.4049/jimmunol.1900459" pmid="31591148" label="17" text="Rhoo et al., 2019"}}
] To better quantify the host's infection tolerance state, we therefore developed a host‐pathogen response index (HPRI) that captures both the host response and the pathogen load in a single score by normalizing the percent embryo survival by the pathogen burden (Figure 1D). Calculation of the HPRI metric revealed that infection‐tolerant embryos exhibit a host‐pathogen response trajectory distinct from both the uninfected and susceptible groups. Additionally, the differences in HPRI between *S. pneumoniae* (HPRI = 36) and other host‐tolerant infections (HPRI = 17–19) as early as 24 h postinfection suggests that multiple states of host tolerance might exist, similar to the classes of tolerance outlined by Ayres and Schneider.[
{{cite key="advs3717-bib-0002" doi="10.1146/annurev-immunol-020711-075030" pmid="22224770" label="2" text="Ayres et al., 2012"}}
] Since embryos infected with *S. pneumoniae* have a lower pathogen load compared to other host‐tolerant infections, it is also possible that *Xenopus* exhibit some degree of resistance to *S. pneumoniae*.

## Gene Expression Analysis Stratifies Active and Passive Tolerance States

2.2To define the gene circuits and pathways involved in the infection‐tolerant state, we measured the gene expression of embryos infected with each of the six types of bacteria both early after exposure (4 h) and 1 d later (28 h) when the first impacts of infection on embryo health are observed (Figure 1). At 4 h, minimal changes in gene expression were observed compared to the uninfected control state (**Figure** **2**A). As expected from the survival curves, by 28 h postinfection we detected widespread changes in gene expression in embryos exposed to *A. hydrophila* and *P. aeruginosa* that are sensitive to infection. Notably, hierarchical clustering of gene expression stratified the infection‐tolerant groups into an “active” tolerance group that induced a large shift in gene expression in response to the gram negative bacteria (*A. baumanii* and *K. pneumoniae*) and a more “passive” tolerance group that produced more subtle gene changes in embryos infected with the gram positive pathogens (*S. aureus* and *S. pneumoniae*) similar to those observed at the 4‐h time point (Figure 2A).

To understand if and how gene subnetworks and circuits may be reorganized in the tolerant state compared to sensitive, we mapped *Xenopus* genes to their human orthologs and identified interconnected networks of significantly changed genes based on known interactions from the Kyoto Encyclopedia of Genes and Genomes (KEGG) and Transcriptional Regulatory Relationships Unraveled by Sentence‐based Text mining (TRRUST) databases.[
{{cite key="advs3717-bib-0018" doi="10.1093/nar/28.1.27" pmid="10592173" label="18" text="Kanehisa et al., 2000"}}, {{cite key="advs3717-bib-0019" doi="10.1038/srep11432" pmid="26066708" label="19" text="Han et al., 2015"}}, {{cite key="advs3717-bib-0020" doi="10.1093/nar/gkx1013" pmid="29087512" label="20" text="Han et al., 2018"}}
] Inspection of these interconnected networks of differentially expressed genes revealed a shift in gene subnetworks in the sensitive compared to active tolerance state to gram negative bacteria, with the latter being characterized by the upregulation of HNF4A as a major network hub gene in embryos exposed to *A. baumanii* and *K. pneumoniae* (Figure 2B). A common motif comprised of the genes IKBKE, C1QBP, and EHHADH was found to be directly connected to the HNF4A hub in the infection tolerant state associated with *A. baumanii* and *K. pneumoniae* infection. IKBKE and C1QBP are known to regulate inflammatory and infection processes, with hematopoietic IKBKE limiting inflammasome priming and metaflammation.[
{{cite key="advs3717-bib-0021" doi="10.1073/pnas.1414536112" pmid="25540417" label="21" text="Patel et al., 2015"}}
] EHHADH regulates fatty acid oxidation, a metabolic pathway with reduced activity during infection due to remodeling of molecular components, impacting innate immunity and host tolerance.[
{{cite key="advs3717-bib-0022" doi="10.1126/science.aay8085" pmid="33060333" label="22" text="Bosch et al., 2020"}}, {{cite key="advs3717-bib-0023" doi="10.1016/j.cell.2016.07.026" pmid="27610573" label="23" text="Wang et al., 2016"}}
] In addition, the primary hub gene HNF4A represses CLOCK‐ARNTL/BMAL1 transcriptional activity and is essential for circadian rhythm maintenance and period regulation in liver and colon cells,[
{{cite key="advs3717-bib-0024" doi="10.1073/pnas.1816411115" pmid="30530698" label="24" text="Qu et al., 2018"}}
] which is reminiscent of the importance of endogenous rhythms for survival during influenza infection.[
{{cite key="advs3717-bib-0025" doi="10.1038/s41467-019-11400-9" pmid="31511530" label="25" text="Sengupta et al., 2019"}}
]

In contrast, the sensitive state was characterized by much more expansive gene subnetworks, with the transcription factors STAT1, EGR1, and IRF1 being upregulated and acting as highly connected transcriptional network hubs in embryos exposed to *A. hydrophila* and *P. aeruginosa* (Figure 2B). No subnetworks were identified for embryos treated with *S. aureus* and *S. pneumoniae*, suggesting that gram positive tolerance is minimally different from the uninfected state or, in other words, that these bacteria fail to interact biologically with the host in a significant way (Figure 1D), rather than inducing a tolerance gene program.

## The Gram Negative Tolerance Gene Signature Is Associated with Metal Ion Binding and Transport

2.3Our transcriptional analyses allowed us to identify a novel signature for infection tolerance to gram negative bacteria that is comprised of 20 unique genes. Briefly, we compared the expression profiles between controls and the active tolerant or sensitive samples. This allowed us to define an active tolerance signature defined by the set of genes that were differentially expressed in the tolerant cases but did not change in the sensitive cases (**Figure** **3**A). We then mapped the tolerant‐specific *Xenopus* genes to human orthologs and used PANTHER[
{{cite key="advs3717-bib-0026" doi="10.1038/nprot.2013.092" pmid="23868073" label="26" text="Mi et al., 2013"}}
] to perform functional classification analysis of genes using gene ontology (GO) and Reactome pathway databases.[
{{cite key="advs3717-bib-0027" doi="10.1038/75556" pmid="10802651" label="27" text="27"}}, {{cite key="advs3717-bib-0028" doi="10.1093/nar/gkaa1113" pmid="33290552" label="28" text="28"}}, {{cite key="advs3717-bib-0029" doi="10.1186/s12859-017-1559-2" pmid="28249561" label="29" text="Fabregat et al., 2017"}}
] GO analysis showed that these genes are involved in pathways related to ion binding, particularly the binding of cyclic compounds, cations, transition metal ions, and zinc (Figure 3B). Evaluation of Reactome pathways similarly identified pathways involved in small molecule transport, G(q) signaling, and solute carrier (SLC)‐mediated transport. In addition to genes with ion binding and membrane transport functions, the 20‐gene tolerance signature also includes the gene NGB, which is upregulated in infection‐tolerant embryos and is involved in increasing oxygen availability, which provides protection under hypoxic and ischemic conditions.[
{{cite key="advs3717-bib-0030" doi="10.1073/pnas.1015379107" pmid="21115824" label="30" text="Avivi et al., 2010"}}
] The gene HNF4A, which was identified as a major gene network hub in tolerance networks, is also the most upregulated component of the gene signature.

## Gene Network Reorganization Is Detected in Both Xenopus and Mammalian Infection

2.4To assess if our findings in the *Xenopus* infection model are more broadly generalizable to mammals, we compared *Xenopus* gene expression associated with active tolerance to gram negative bacteria during infection to that previously observed in mice and primates infected with gram positive pathogens and exposed to gram negative‐derived LPS. First, we identified genes that are differentially expressed across tolerance states in *Xenopus*, the nasopharynx of mice infected with *S. pneumoniae*,[
{{cite key="advs3717-bib-0006" doi="10.1073/pnas.2010428117" pmid="33318198" label="6" text="D'Mello et al., 2020"}}
] and primates exposed to LPS[
{{cite key="advs3717-bib-0007" doi="10.1073/pnas.2015855118" pmid="33771921" label="7" text="Hawash et al., 2021"}}
] and then we evaluated differentially expressed gene networks to identify global activity patterns and common motifs. Comparison of infection tolerance transcriptomic signatures in mice and primates relative to *Xenopus* reveals overlapping features, as well as unique aspects of tolerance in different species and tissues (**Figure** **4**). We identified 12 genes that are differentially expressed in at least one tolerant condition for each of the species studied (Figure 4A), amongst which there are multiple genes involved in nuclear factor kappa B (NF‐*κ*B) signaling, metal ion transport, and cellular stress responses. Similar to *Xenopus*, tolerance in the mouse nasopharynx and primates exposed to LPS is characterized by upregulation of the genes IKBKE, NFKBIA, and BCL3, which are involved in the NF‐*κ*B signaling pathway. Both IKBKE and NFKBIA encode for inhibitors of NF‐*κ*B and are involved in regulating inflammatory responses to infection. IKBKE specifically plays an important role in energy balance regulation, including limiting chronic inflammation during metabolic disease and atherosclerosis.[
{{cite key="advs3717-bib-0021" doi="10.1073/pnas.1414536112" pmid="25540417" label="21" text="Patel et al., 2015"}}
] BCL3 is a pro‐survival and antiapoptotic gene.[
{{cite key="advs3717-bib-0031" doi="10.1016/0092-8674(90)90347-h" pmid="2180580" label="31" text="Ohno et al., 1990"}}
] LCP2, which encodes for lymphocyte cytosolic protein 2, is also upregulated across *Xenopus* and mammals studied.

Genes involved in metal ion transport, including FLNA, SLC11A1, ATP11A, and CCND1 are also differentially expressed in active tolerance states across species (Figure 4A). FLNA is upregulated in all species assessed, however, SLC11A1 and CCND1 exhibit different expression levels across species. SLC11A1, a divalent transition metal (iron and manganese) transporter, and ATP11A, a membrane ATPase, are upregulated in tolerant *Xenopus* and mice but are downregulated in primate disease tolerance. CCND1, a known core effector gene involved in repressing transcriptional stress and damage responses,[
{{cite key="advs3717-bib-0032" doi="10.1146/annurev-immunol-042718-041739" pmid="30673535" label="32" text="Martins et al., 2019"}}
] is upregulated in mammals and is downregulated in *Xenopus*, possibly due to differences in tissue types and species‐specific responses.

In the mouse nasopharynx, gene networks of differentially expressed genes are less widespread compared to networks observed in blood samples (Figure 4B). Notably, however, the genes IKBKE and CCND1 are involved in mouse as well as *Xenopus* active tolerance gene networks. However, these *Xenopus* and mouse nasopharynx networks exhibit distinct features as well, such as PPARA, which acts as a hub node in tolerance networks of the mouse nasopharynx across pathogen strains and is not implicated in *Xenopus* tolerance networks. Interestingly, PPARA deficiency in mice is lethal in cases of infection with LPS‐producing bacteria.[
{{cite key="advs3717-bib-0023" doi="10.1016/j.cell.2016.07.026" pmid="27610573" label="23" text="Wang et al., 2016"}}
]

In contrast to the smaller gene networks activated in tolerant *Xenopus and* mouse, primates exposed to LPS exhibit much more widespread network activation (Figure 4C). Activation of gene networks occurs rapidly in both tolerant and sensitive primates, following only 4 h of exposure to LPS. At this same time point, infected *Xenopus* exhibited only subtle differences in gene expression and no gene subnetwork activation (Figure 2). Widespread differential gene networks are also present in primates after 24 h of LPS exposure. In tolerant primates, a greater number of strong hub genes are observed in gene networks at 24 h compared to those for sensitive primates, suggesting high interconnectivity in tolerance networks (Figure 4C). Assessment of differentially expressed genes that are shared among tolerant primates but not among sensitive primates revealed network modules comprised of genes involved in interferon alpha (5/198 genes) and gamma (7/198 genes) signaling, matching a past analysis.[
{{cite key="advs3717-bib-0007" doi="10.1073/pnas.2015855118" pmid="33771921" label="7" text="Hawash et al., 2021"}}
] Substantial portions of the gene network are involved in T cell activities, including activation (11/198 genes), migration (6/198 genes), and differentiation (10/198 genes) (Figure S2, Supporting Information), which were not widely identified in *Xenopus* analyses of tolerance likely due to the relative immaturity of their immune system.[
{{cite key="advs3717-bib-0017" doi="10.4049/jimmunol.1900459" pmid="31591148" label="17" text="Rhoo et al., 2019"}}
] However, similar to the *Xenopus* response, a substantial portion of genes in the primate tolerance network are involved in responses to metal ions (12/198 genes), oxygen (8/198 genes), and hypoxia (12/198 genes). Together, the overlaps in active gene subnetworks with mice and primates support the possibility that many of the findings we obtained in the *Xenopus* infection model may translate to mammalian models and humans.

## Metal Ion Scavenging and Hypoxia‐Promoting Drugs Improve Infection Tolerance

2.5Based on our characterization of the active gram negative tolerance state (Figures 3 and 4), we screened drugs that modulate metal ion transport or hypoxia (key compounds outlined in **Table** **1**) in the susceptible *A. hydrophila* infection model that normally induces death in *Xenopus* embryos to explore if they could shift the embryos to a state of infection tolerance (Figure S1, Supporting Information). First, we tested the iron and aluminum ion chelator drug deferoxamine (DFOA), which is approved by the FDA for treatment of hemochromatosis. Importantly, DFOA increased embryo survival over 120 h of infection in a dose‐dependent manner (**Figure** **5**A). While there was a small decrease in pathogen load with the highest concentration of DFOA (2 × 10−3
m), the lower 0.2 × 10−3
m dose was able to significantly increase survival in the presence of a sustained high pathogen load that was similar to that seen in the infected controls. Similar results were achieved with the iron and zinc scavenger, L‐mimosine (Figure S3, Supporting Information), which substantially increased embryo survival, but minimally impacted pathogen load. The vasodilator hydralazine, which also complexes with metal ions, likewise improved embryo survival, but over a smaller range of concentrations (Figure S3, Supporting Information).

We hypothesized that metal ion binding may be inducing a hypoxia response via HIF‐1*α*. When we tested the HIF‐1*α* agonist, 1,4‐DPCA, which inhibits prolyl‐4 hydroxylase by competing with its *α*‐ketoglutarate substrate, we found that at a dose of 10 × 10−6
m it increased embryo survival while maintaining a high pathogen load (Figure 5B). Similar to the effects of the highest dose of DFOA, pathogen load decreased slightly after 1,4‐DPCA treatment relative to the infected control embryos, but not to uninfected levels (Figure 5A,B). To confirm the role of hypoxia pathways in infection tolerance, we explored whether we could shift infected embryos to a susceptible state during 1,4‐DPCA treatment using the research‐grade HIF‐1*α* inhibitor, sc‐205346. Indeed, inhibition of HIF‐1*α* activity reversed the embryo rescue observed during 1,4‐DPCA treatment alone, even when the HIF‐1*α* inhibitors were dosed at low concentrations (Figure 5C). In contrast, HIF‐1*α* inhibitors did not substantially affect survival or development in naïve embryos (Figure S4, Supporting Information). Together, these compound screens suggest that infection tolerance may be achieved by targeting proly‐4 hydroxylase to induce the hypoxia pathway (Figure 5D).[
{{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
]

Based on the upregulation of circadian transcription factor HNF4A and its role as a gene network hub in the tolerance state (Figures 2 and 3) as well as prior work linking hypoxia to circadian rhythm,[
{{cite key="advs3717-bib-0033" doi="10.1016/j.cell.2018.05.009" pmid="29861175" label="33" text="Walton et al., 2018"}}
] we also explored the link between circadian rhythm and tolerance. We first tested if 1,4‐DPCA is capable of inducing tolerance across the circadian cycle and observed that the drug worked equally well regardless of light cycle (Figure S5A, Supporting Information). Unexpectedly, the flipping of light cycle *alone* induced *Xenopus* tolerance to *A. hydrophila* infection (Figure S5B, Supporting Information). This unanticipated finding suggests that infection tolerance is controlled by multiple intersecting pathways, including the three explored in this study: hypoxia, metal ion transport, and circadian rhythm.

## ,4‐DPCA Treatment Mimics Active Infection Tolerance

2.6Given our finding that drug exposure impacts both the host and pathogen, we set out to distinguish the effects of 1,4‐DPCA on the pathogen versus the host. Using embryos infected with *A. hydrophila* that are susceptible to infection, we assessed the survival and pathogen burden of embryos treated prophylactically or after infection (**Figure** **6** and Figure S1, Supporting Information). In the prophylactic treatment groups, we explored the effects of pretreating the pathogen or the *Xenopus* embryos separately to assess the differential role of the drug on the overall tolerance response. Prophylactic treatment of either the pathogenic microbes or both the embryo and the pathogens simultaneously resulted in an increase in embryo survival to levels similar to that of uninfected controls (Figure 6A). Prophylactic treatment of embryos alone was less effective, but survival levels improved relative to untreated infection. Pathogen load decreased across all prophylactic groups except in the case of prophylactic treatment of embryos alone. However, bacterial CFUs were detectable in all prophylactically treated embryos whereas they were not in uninfected controls. The HPRI score, which combines these metrics, revealed that regardless of the prophylactic administration regimen utilized, all treated embryos improve over untreated infection but maintain a lower HPRI relative to uninfected controls. This result suggests that prophylaxis with 1,4‐DPCA induces some level of tolerance, but not resistance, in embryos infected with *A. hydrophila*. Importantly, treatment after the initiation of infection also substantially improved embryo survival with > 80% of embryos surviving infection (Figure 6B). Pathogen load decreased across all postinfection treatment embryos and the HPRI score also improved for these groups, with the best results observed in embryos exposed to a combination of prophylactic and postinfection treatments.

We further investigated how induction of HIF pathways by 1,4‐DPCA induces a tolerant state. Transcriptional analysis was carried out in embryos exposed to the prophylaxis and/or postinfection treatment regimens. Hierarchical clustering of differentially expressed genes for each group compared to uninfected controls revealed that prophylactically treating *only* the embryos produces a state similar to that of infected embryos that are not treated with 1,4‐DPCA (Figure 6D), which is consistent with our finding that this treatment regimen was less effective at inducing tolerance. Similar to earlier assessment of embryos sensitive to infection (Figure 2A), prophylactic treatment of embryos only and untreated infection produce marked upregulation of the inflammatory markers CXCL8, TLR5, CEBPD, TNFAIP3, and IRF1 as well as MMPs 1 and 8. Treatment of embryos with 1,4‐DPCA after infection produced similar transcriptomic responses that cluster together whether or not the embryos were also exposed to the drug prior to infection (Figure 6D). The level of inflammatory markers and matrix metalloproteinases (MMPs) decreased in both these treatment conditions relative to untreated or prophylactically treated embryos. Prophylactic treatment of the pathogen or both the pathogen and the embryo further decreased expression of the inflammatory and MMP genes, and these genes were restored to uninfected control levels by both treating the embryo and pathogen prophylactically and then continuing treatment after initiation of infection (Figure 6D). Importantly, the genes that undergo the greatest changes with 1,4‐DPCA treatment were involved in cation and metal ion binding (Figure 6E), and they are genes that we found within the 20‐gene signature for the active tolerance state (Figure 3B). Other notable findings involved changes in expression of genes in the zinc ion binding pathway, including the zinc‐dependent endopeptidases MMP1 and MMP8, as well as the zinc finger protein TNFAIP3. Overall, we show that treatment with 1,4‐DPCA induces a host response that closely mimics the active gram negative tolerance response when faced with an otherwise lethal pathogen.

## Discussion

3In this study, we demonstrated that clinically obtained bacterial pathogens are able to colonize and infect *Xenopus* embryos and stimulate a range of disease responses from passive tolerance to active tolerance or high susceptibility. In infection tolerant *Xenopus* embryos, survival was greater than 90% compared to 0% for susceptible *Xenopus* at 52 h postinoculation. Importantly although embryos survived exposure to infection, their pathogen burden remained elevated confirming the induction of a tolerant state rather than an increase in pathogen killing or clearance. To capture this complex host‐pathogen state associated with tolerance, we developed the HPRI score, which simultaneously accounts for host survival and pathogen levels in a single score and delineates susceptible, tolerant, and resistant host organisms.

Assessment of gene expression using computational network analysis revealed additional infection tolerance substates, with tolerant *Xenopus* embryos clustering into three separate groups at 28 h postinoculation: susceptible, actively tolerant to two different gram negative bacteria, and passively tolerant to two gram positive organisms. The latter state was termed passive because minimal changes in gene expression were observed compared to the many genes that became activated within widespread networks in susceptible *Xenopus* embryos. In contrast, we observed more confined gene changes and smaller subnetworks in the active tolerance state, with similar gene expression motifs being observed in tolerant embryos infected with two different gram negative pathogens. Of note, the larger changes in *Xenopus* gene expression that were seen with infection by gram negative compared to gram positive bacteria could result from release of LPS or other virulence factors produced by this class of bacteria, given that large differential gene networks were also observed in primates exposed to LPS.[
{{cite key="advs3717-bib-0007" doi="10.1073/pnas.2015855118" pmid="33771921" label="7" text="Hawash et al., 2021"}}
] Importantly, the small gene network we identified in association with active tolerance to gram negative bacteria is similar to the subnetwork observed in the mouse nasopharynx which is tolerant to infection with gram positive *S. pneumoniae* compared to blood cells in the same animals.[
{{cite key="advs3717-bib-0006" doi="10.1073/pnas.2010428117" pmid="33318198" label="6" text="D'Mello et al., 2020"}}
] The gene expression profiles we found to be associated with the active tolerance state are also similar to the tightly controlled gene expression pattern observed in mice tolerant to Ebola virus (i.e., another pathogen class).[
{{cite key="advs3717-bib-0034" doi="10.1016/j.celrep.2020.01.026" pmid="32049004" label="34" text="Price et al., 2020"}}
] Thus, key features of this active tolerance gene network appear to be relevant for tolerance induction in mammals, in addition to being highly conserved across species and pathogen types.

Assessment of active gram negative tolerance‐specific genes and pathways in *Xenopus* identified changes in ion binding and transport, especially cations and metals, as well as MMPs involved in extracellular matrix remodeling. We also found that the NGB gene that encodes neuroglobin, which is involved in increasing oxygen availability and providing protection under hypoxic and ischemic conditions, [
{{cite key="advs3717-bib-0030" doi="10.1073/pnas.1015379107" pmid="21115824" label="30" text="Avivi et al., 2010"}}
] is contained within the tolerance signature. Prior characterization of the transcriptional stress and damage response network associated with systemic infection has similarly implicated iron/heme redox reactions and the hypoxia transcription factor HIF‐1*α*,[
{{cite key="advs3717-bib-0032" doi="10.1146/annurev-immunol-042718-041739" pmid="30673535" label="32" text="Martins et al., 2019"}}
] suggesting their importance in conferring tissue damage control and establishing tolerance to infection.

Broadening our transcriptomic analysis to examine mouse and primate infection models identified overlaps and divergence between mature mammalian responses and those in developing *Xenopus*. Notable overlaps between the mouse nasopharynx and *Xenopus* were observed in their respective tolerance networks with respect to activation of inhibitors within the NF‐*κ*B pathway, including IKBKE, which encodes the inhibitor of NF‐*κ*B kinase subunit epsilon that regulates inflammatory responses to infection.[
{{cite key="advs3717-bib-0035" doi="10.1126/science.1081315" pmid="12702806" label="35" text="Sharma et al., 2003"}}, {{cite key="advs3717-bib-0036" doi="10.1038/nri3787" pmid="25614319" label="36" text="McNab et al., 2015"}}
] IKBKE also plays an important role in energy balance regulation by sustaining a state of chronic, low‐grade inflammation in obesity, which leads to a negative impact on insulin sensitivity.[
{{cite key="advs3717-bib-0021" doi="10.1073/pnas.1414536112" pmid="25540417" label="21" text="Patel et al., 2015"}}
] In addition, genes involved in metal ion transport were modulated in tolerance states across *Xenopus*, mice, and primates. These genes included CCND1, a core node previously identified in transcriptional stress and damage responses network[
{{cite key="advs3717-bib-0032" doi="10.1146/annurev-immunol-042718-041739" pmid="30673535" label="32" text="Martins et al., 2019"}}
] and SLC11A1, which can deplete iron and manganese by pumping these metals away from bacteria trapped in the phagosome within macrophages.[
{{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
]

The overlaps in infection tolerance states across *Xenopus* and mammals combined with the close homology between the human and *Xenopus* genomes[
{{cite key="advs3717-bib-0016" doi="10.3389/fphys.2019.00154" pmid="30863320" label="16" text="Nenni et al., 2019"}}, {{cite key="advs3717-bib-0037" doi="10.1038/nature19840" pmid="27762356" label="37" text="Session et al., 2016"}}, {{cite key="advs3717-bib-0038" doi="10.1126/science.1183670" pmid="20431018" label="38" text="Hellsten et al., 2010"}}
] suggests that *Xenopus* could be useful for discovery of therapeutics that induce infection tolerance based on modulation of innate immunity. *Xenopus* embryos have been previously shown to be a useful model for drug screening[
{{cite key="advs3717-bib-0016" doi="10.3389/fphys.2019.00154" pmid="30863320" label="16" text="Nenni et al., 2019"}}, {{cite key="advs3717-bib-0039" doi="10.1016/j.addr.2014.02.004" pmid="24576445" label="39" text="Schmitt et al., 2014"}}, {{cite key="advs3717-bib-0040" doi="10.1101/pdb.prot099937" pmid="29437995" label="40" text="Sullivan et al., 2018"}}
] as they enable rapid evaluation of drug efficacy due to their small size, extrauterine development, skin permeability to small molecules, and relative high‐throughput with thousands of eggs from a single female.

Based on the pathways that we found define the tolerance state in *Xenopus* and analysis of known mechanisms of tolerance, we screened drugs in *Xenopus* embryos infected with *A. hydrophila* bacteria, which induce high mortality levels in the absence of treatment. Both the metal ion chelator, DFOA, and the HIF agonist, 1,4‐DPCA, were found to shift *Xenopus* to a tolerant state as indicated by an increase in survival despite not clearing the bacterial pathogen. Although prophylaxis with 1,4‐DPCA prior to bacterial infection suggested there is some effect on bacteria, prophylactic treatment of embryos alone improves survival and postinfection treatment is the most effective, clarifying the critical role of the host response to these drugs.

Hypoxia and metal ion binding pathways are interconnected[
{{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
] and therefore targeting of either can induce tolerance to infection. Both metal ions and functional prolyl 4‐hydrolase enzymes are required to inhibit the production of HIF, and metal ion chelators and scavengers compete with collagen prolyl hydroxylase (CPH) for free metals. Thus, these treatments result in inhibition of CPH‐mediated hydroxylation of HIF‐1*α*, which prevents HIF‐1*α* degradation (Figure S6, Supporting Information). Preventing this HIF degradation may reduce tissue damage and increase disease tolerance to infection by metabolic adaptation in glucose, metabolites, and metals like iron that modulate macrophage polarization.[
{{cite key="advs3717-bib-0001" doi="10.1038/nri.2016.136" pmid="28044057" label="1" text="Soares et al., 2017"}}, {{cite key="advs3717-bib-0041" doi="10.1016/j.yexcr.2009.03.019" pmid="19332053" label="41" text="Dehne et al., 2009"}}
]

In addition to its role in HIF pathways, scavenging metal ions can lead to nutritional immunity by starving pathogens of essential nutrients for biological processes.[
{{cite key="advs3717-bib-0001" doi="10.1038/nri.2016.136" pmid="28044057" label="1" text="Soares et al., 2017"}}, {{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
] Bacteria require metal ions as cofactors or structural elements for enzymes, metabolic function, and virulence factor expression,[
{{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}}
] which may explain the success of metal scavenging approaches for inducing a tolerance state (Figure S6, Supporting Information). Furthermore, connections exist between circadian, metal, and hypoxia pathways that may account for their shared ability to produce a tolerant state. We observed some evidence of these connections in *Xenopus*, with metal ion binding, an oxygen transporter, and the circadian gene HNF4A all being included within the tolerance gene signature.

HNF4A represses CLOCK‐ARNTL/BMAL1 transcriptional activity and is essential for circadian rhythm maintenance and period regulation in liver and colon cells.[
{{cite key="advs3717-bib-0024" doi="10.1073/pnas.1816411115" pmid="30530698" label="24" text="Qu et al., 2018"}}
] The connections between circadian rhythm and metal ion levels, such as iron, can be explained by the central role of heme, an iron‐containing porphyrin that reversibly binds to nuclear receptor Rev‐erb*α*, a critical negative component of the circadian core clock.[
{{cite key="advs3717-bib-0042" doi="10.1126/science.1150179" pmid="18006707" label="42" text="Yin et al., 2007"}}, {{cite key="advs3717-bib-0043" doi="10.1038/s41580-018-0096-9" pmid="30635659" label="43" text="Reinke et al., 2019"}}
] Heme also acts as prosthetic group for enzymes involved in oxidative metabolism and transcription factors that regulate circadian rhythmicity.[
{{cite key="advs3717-bib-0042" doi="10.1126/science.1150179" pmid="18006707" label="42" text="Yin et al., 2007"}}
] In addition, hypoxia directly impacts circadian gene expression through the production of acid that suppresses the circadian clock through diminished translation of clock components.[
{{cite key="advs3717-bib-0033" doi="10.1016/j.cell.2018.05.009" pmid="29861175" label="33" text="Walton et al., 2018"}}
] The coordination between circadian cycles and the immune system may be especially important for promoting rhythms in immunity that anticipate exogenous microbial exposure through oscillations in epithelial cell STAT3 expression, as demonstrated in the rodent in response to intestinal microbiota.[
{{cite key="advs3717-bib-0044" doi="10.1016/j.cell.2021.07.001" pmid="34324837" label="44" text="Brooks et al., 2021"}}
] Because we demonstrate that host tolerance can be induced through at least three pathways, there might be an opportunity for development a new class of tolerance‐inducing drugs that could minimize tissue damage in the host during infection in the future.

We anticipate that host tolerance will be a valuable strategy to reduce the morbidity and even mortality associated with acute infection, such as bacterial septicemia, when it is not possible to achieve sterile immunity. For example, recent work has shown that immunity to severe life‐threatening infection with malaria is underpinned by acquired mechanisms of disease tolerance,[
{{cite key="advs3717-bib-0045" doi="10.7554/eLife.63838" pmid="33752799" label="45" text="Nahrendorf et al., 2021"}}, {{cite key="advs3717-bib-0046" doi="10.1016/j.redox.2018.04.011" pmid="29698924" label="46" text="Gardinassi et al., 2018"}}
] and this new understanding suggests that a future focus on tolerance‐inducing treatments is warranted. The use of a broad‐spectrum host tolerance‐inducing drug may be especially useful before a vaccine is available for a novel infectious pathogen or when bacteria develop resistance to existing antibiotics or antivirals. Although the present study focused on a single treatment of tolerance‐inducing compounds, we anticipate that these drugs might synergize with antibiotic and antiviral therapies when used in combination by both inducing tolerance and reducing the burden of pathogens, which would decrease the likelihood of spreading to others while also further reducing tissue damage. However, infection tolerance could result in organisms never fully clearing the pathogen and persistence of low‐grade infection. From a public health perspective, a tolerant individual could also continue to spread the infection and endanger nontolerant individuals around them.[
{{cite key="advs3717-bib-0047" doi="10.1073/pnas.1409968111" pmid="25331868" label="47" text="Gopinath et al., 2014"}}
] Therefore, careful consideration of public health outcomes must be considered before translation of tolerance drugs into human patients.

A unique aspect of Xenopus embryos is the lack of adaptive immunity development, enabling the study of innate immune responses in the presence of a complex organ system interaction without the overlapping adaptive response. This experimental platform enables natural isolation of the innate immune system without having to engineer an organism that could result in unpredictable effects. Although immature *Xenopus* elicit strong immune responses,[
{{cite key="advs3717-bib-0017" doi="10.4049/jimmunol.1900459" pmid="31591148" label="17" text="Rhoo et al., 2019"}}
] their responses are different and therefore any insights from the *Xenopus* embryo model will need to be validated in more adult‐like infection models. Nevertheless, the success of this integrated experimental‐bioinformatics screening approach used here demonstrates the value of the *Xenopus* infection model for gaining insight into mechanisms of host tolerance to infection and for discovery of broad‐spectrum tolerance‐inducing drugs. Using transcriptomic signatures and the *Xenopus* embryo infection screen, we identified that the hypoxia pathway involving prolyl‐4 hydroxylase and HIF‐1*α* play key roles in modulating infection tolerance and showed that metal ion chelators and a prolyl‐4 hydroxylase inhibitor can act as potential inducers of an active tolerance response to infection. Thus, this combined experimental and computational platform may help to accelerate the development of a new class of tolerance‐inducing therapeutics that could complement antibiotic therapies in the fight against life‐threatening infectious diseases, such as bacterial septicemia.

## Experimental Section

4

## Xenopus Husbandry

All experimental procedures involving *Xenopus* embryos were approved by the Institutional Animal Care and Use Committees (IACUC) and Tufts University Department of Laboratory Animal Medicine under protocol M2014‐79 and by the Office of the IACUC at Harvard Medical School under protocol IS00000658‐3. *Xenopus laevis* embryos were fertilized in vitro according to standard protocols in 0.1X Marc's Modified Ringer's solution (MMR; 10 × 10−3
m Na+, 0.2 × 10−3
m K+, 10.5 × 10−3
m Cl–, 0.2 × 10−3
m Ca2+, pH 7.8) and housed at 18 °C. Since exclusively sterile filtered solutions, including MMR culture medium, were used to avoid confounding effects of seasonally varying environmental bacteria, we dosed embryos overnight with 2.64 *μ*L KoiZyme probiotic solution (Koi Care Kennel, Las Vegas, NV) per 1 L of 0.1% MMR to avoid dysbiosis (Figure S7, Supporting Information). Sterile solutions were used for all studies. Embryos were staged according to Nieuwkoop and Faber.[
{{cite key="advs3717-bib-0048" label="48" text="Faber et al., 1994"}}
]

## Microinjection of Clinically Obtained Pathogen Strains

Bacteria (**Table** **2**) were streaked out from frozen glycerol stock of target bacterial strain on sheep blood agar media plates overnight at 37 °C. A single colony was selected from the streak and grown in LB medium at 37 °C. Exponentially growing bacteria were pelleted and resuspended in sterile saline/dextrose with 15% glycerol at a concentration of 1X109 CFU mL−1. Faber‐Nieuwkoop stage 13/14 embryos were injected with fresh bacterial suspensions using borosilicate glass needles calibrated for a bubble pressure of 25–30 kDa and 0.4 sec pulses to deliver 103–104 CFU of bacteria to each embryo (Figure S1, Supporting Information). Bacterial injections were performed with embryos submerged in 3% Ficoll prepared in 0.1X MMR. Even though bacteria were grown and concentrated following a constant methodology and embryos were collected and grown under the same conditions, variation in survival rates was observed between experiments. This was likely due to differences in bacterial growth in situ, which could be affected by differences in the genetic background of each individual from different egg clutches. For these reasons, every individual comparison within an experiment was conducted using eggs from a single fertilization and a single suspension of bacteria and replicate studies were conducted with completely independent batches of embryos.

## Quantification of Host Infection Tolerance

Infection tolerance state was determined by a combination of the survival rate and pathogen burden in a group of embryos. At selected time points after infection, embryo survival was assessed by microscopic evaluation. At the same time points, embryo lysate was spiral plated onto selective media plates by the Eddy Jet 2 Spiral Plater, cultured, and counted using the Flash & Go Automated Colony Counter to determine the concentration of viable pathogen. The survival and amount of viable pathogen could then be combined into a single score that reflected the host infection tolerance state, the Host Pathogen Response Index
(1)
HPRI=%embryosurvivallogCFU+1+1

## Drug Screening

Embryos were exposed to ion scavenging and hypoxia‐inducing compounds from Faber‐Nieuwkoop stage 13/14, including DFOA (Sigma‐Aldrich; St. Louis, MO), hydralazine (Sigma‐Aldrich), L‐mimosine (Sigma‐Aldrich), and 1,4‐DPCA (Santa Cruz Biotechnology; Dallas, TX) (Figure S1, Supporting Information). Compounds were dissolved in DMSO and further diluted in 0.1X MMR to a range of micromolar concentrations (Table 1). Embryos infected with *A. hydrophila* were dosed with drugs in 12‐well plates (*n* = 10 embryos per well) to assess therapeutic potential. Embryo survival, levels of viable pathogen, and HPRI were assessed for each treatment at 24, 48, and 120 h postinfection. To test the primary mechanism of action for 1,4‐DPCA, embryos were co‐treated with 1,4‐DPCA and a HIF‐1*α* inhibitor (Santa Cruz Biotechnology). 1,4‐DPCA treatment was also tested across the circadian cycle by flipping light cycles from the normal 12/12 light/dark cycle to a 12/12 dark/light cycle using isolated light boxes within the culture incubators. Following initial drug screening and mechanism studies, prophylactic and postinfection treatment was compared for 40 × 10−6
m 1,4‐DPCA treatment at 24 h postinfection.

## Transcriptomics

To determine the effects of bacterial infection and treatments on expression profiles in embryos, microarray analysis was performed at the conclusion of two experiments (Figure S1, Supporting Information). Separate microarray analyses were used to assess: 1) The effect of clinically obtained pathogen strains (Table 2) on embryos at 4 h and 28 h postinfection and 2) The therapeutic effect of prophylactic and postinfection treatment with 1,4‐DPCA on embryos infected with *A. hydrophila* at 24 h postinfection. For each experiment, RNA from *Xenopus* embryos (*n* = 2–3 replicates per condition) was separately extracted and purified using the RNeasy Micro Kit (Qiagen; Venlo, Netherlands) and microarray measurements were performed using the GeneChip *Xenopus laevis* Genome 2.0 Array (Affymetrix; Santa Clara, CA) at the Advanced Biomedical Laboratories (Cinnaminson, NJ). Microarray data were extracted from CEL files, Robust Multi‐array Average (RMA)[
{{cite key="advs3717-bib-0049" doi="10.1093/biostatistics/4.2.249" pmid="12925520" label="49" text="Irizarry et al., 2003"}}, {{cite key="advs3717-bib-0050" label="50" text="Bolstad, 2017"}}
] normalized in Matlab (Mathworks; Natick, MA), and expression data was log2‐transformed. The limma package[
{{cite key="advs3717-bib-0051" doi="10.1093/nar/gkv007" pmid="25605792" label="51" text="Ritchie et al., 2015"}}
] in R was used to determine differentially expressed genes after infection and treatment relative to uninfected controls using the Benjamini–Hochberg false discovery rate (FDR).[
{{cite key="advs3717-bib-0052" label="52" text="Benjamini et al., 2001"}}
] Heatmaps displaying genes that undergo the greatest differential expression were produced using the gplots package.[
{{cite key="advs3717-bib-0053" label="53" text="Warnes et al., 2019"}}
] To identify tolerant‐specific genes, we filtered for genes that were differentially expressed (FDR<0.05) in the active gram negative tolerance state (*K. pneumoniae* and *A. baumannii* infections) and removed any genes that were differentially expressed in the gram negative sensitive state (*P. aeruginosa* and *A. hydrophila* infections).

## Pathway Analyses

The infection tolerance expression signature was assessed using gene ontology (GO) enrichment tools to highlight pathways relevant to infection tolerance. Tolerance‐specific *Xenopus* gene names were first converted to human orthologs based on the HGNC Comparison of Orthology Predictions (HUGO Gene Nomenclature Committee at the European Bioinformatics Institute; https://www.genenames.org/). The PANTHER Classification System[
{{cite key="advs3717-bib-0026" doi="10.1038/nprot.2013.092" pmid="23868073" label="26" text="Mi et al., 2013"}}
] (http://pantherdb.org/) was used to perform a functional classification analysis based on GO[
{{cite key="advs3717-bib-0027" doi="10.1038/75556" pmid="10802651" label="27" text="27"}}, {{cite key="advs3717-bib-0028" doi="10.1093/nar/gkaa1113" pmid="33290552" label="28" text="28"}}
] biological processes, molecular function, and Reactome[
{{cite key="advs3717-bib-0029" doi="10.1186/s12859-017-1559-2" pmid="28249561" label="29" text="Fabregat et al., 2017"}}
] (https://reactome.org/) pathways amongst genes of the tolerance signature for *Homo sapiens*. Pathways were identified using the PANTHER Overrepresentation Test and sorted based on the number of genes identified along each pathway.

## Gene Network Analyses

Gene networks for each bacterial infection were analyzed and visualized in Matlab (Mathworks; Natick, MA) to identify subnetworks and motifs of interacting genes that were activated in infection tolerance and sensitive states. The overall gene network was built using known molecular interactions from the KEGG (https://www.genome.jp/kegg/) and TRRUST databases (https://www.grnpedia.org/trrust/).[
{{cite key="advs3717-bib-0018" doi="10.1093/nar/28.1.27" pmid="10592173" label="18" text="Kanehisa et al., 2000"}}, {{cite key="advs3717-bib-0019" doi="10.1038/srep11432" pmid="26066708" label="19" text="Han et al., 2015"}}, {{cite key="advs3717-bib-0020" doi="10.1093/nar/gkx1013" pmid="29087512" label="20" text="Han et al., 2018"}}
] The active subnetworks and motifs for each infection and treatment condition were identified by searching the overall network for genes found to be significantly differentially expressed by limma analyses. Activated subnetworks and motifs include genes that were interconnected with at least one other gene and disconnected gene nodes were removed from each network. For each network, the importance of each node was determined by calculating its degree centrality, which counts the number of edges connecting to each node. The same methods were applied to previously published and processed gene expression data from *S. pneumoniae*‐infected mice[
{{cite key="advs3717-bib-0006" doi="10.1073/pnas.2010428117" pmid="33318198" label="6" text="D'Mello et al., 2020"}}
] and LPS‐exposed primates.[
{{cite key="advs3717-bib-0007" doi="10.1073/pnas.2015855118" pmid="33771921" label="7" text="Hawash et al., 2021"}}
]

## Statistical Analyses

Statistical analyses of survival and pathogen load were performed using one‐way ANOVAs and Tukey's or Šídák's multiple comparisons test. These experiments used *n* = 3–6 replicates per group per time point with *n* = 10 embryos/replicate and data are presented as mean ± standard deviation. Statistics were calculated using Prism Version 9.1.2 (GraphPad; San Diego, CA). For microarray experiments, expression data were normalized by RMA in Matlab, log2‐transformed, and groups (*n* = 2–3 replicates per group) were compared with the R package limma using a linear model and the Benjamini–Hochberg false discovery rate (FDR) adjustment method. Across experiments, differences were considered significant for *p* < 0.05.

## Conflict of Interest

The authors declare no conflict of interest.

## Supporting information

Supporting information

Click here for additional data file.

## Bibliography

- {{cite key="advs3717-bib-0001" doi="10.1038/nri.2016.136" pmid="28044057" label="1" text="Soares et al., 2017"}} Soares, Teixeira, Moita (2017).  Nat. Rev. Immunol.
- {{cite key="advs3717-bib-0002" doi="10.1146/annurev-immunol-020711-075030" pmid="22224770" label="2" text="Ayres et al., 2012"}} Ayres, Schneider (2012).  Annu. Rev. Immunol.
- {{cite key="advs3717-bib-0003" doi="10.1086/649557" pmid="20001600" label="3" text="Warren et al., 2010"}} Warren, Fitting, Hoff et al. (2010).  J. Infect. Dis.
- {{cite key="advs3717-bib-0004" doi="10.1038/nrd4368" pmid="25190187" label="4" text="Fink et al., 2014"}} Fink, Warren (2014).  Nat. Rev. Drug Discovery
- {{cite key="advs3717-bib-0005" label="5" text="Seok et al., 2013"}} Seok, Warren, Alex et al. (2013).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0006" doi="10.1073/pnas.2010428117" pmid="33318198" label="6" text="D'Mello et al., 2020"}} D'Mello, Riegler, Martínez et al. (2020).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0007" doi="10.1073/pnas.2015855118" pmid="33771921" label="7" text="Hawash et al., 2021"}} Hawash, Sanz‐Remón, Grenier et al. (2021).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0008" doi="10.3389/fcimb.2013.00090" pmid="24367764" label="8" text="Porcheron et al., 2013"}} Porcheron, Garénaux, Proulx et al. (2013).  Front. Cell. Infect. Microbiol.
- {{cite key="advs3717-bib-0009" doi="10.1073/pnas.1814273116" pmid="30808756" label="9" text="Napier et al., 2019"}} Napier, Andres‐Terre, Massis et al. (2019).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0010" doi="10.1016/j.cell.2011.07.033" pmid="21871655" label="10" text="Dang et al., 2011"}} Dang, Barbi, Yang et al. (2011).  Cell
- {{cite key="advs3717-bib-0011" doi="10.1016/j.immuni.2016.02.016" pmid="26982356" label="11" text="Soares et al., 2016"}} Soares, Hamza (2016).  Immunity
- {{cite key="advs3717-bib-0012" pmid="33886183" label="12" text="Rehder et al., 2015"}} Rehder, Black, Bornhorst et al. (2015).  Metals in Host‐Microbe Interaction: The Host Perspective
- {{cite key="advs3717-bib-0013" doi="10.1038/s41551-021-00718-9" pmid="33941899" label="13" text="Si et al., 2021"}} Si, Bai, Rodas et al. (2021).  Nat. Biomed. Eng.
- {{cite key="advs3717-bib-0014" doi="10.1016/j.molcel.2019.04.001" pmid="31047795" label="14" text="Campos et al., 2019"}} Campos, Zampieri (2019).  Mol. Cell
- {{cite key="advs3717-bib-0015" doi="10.1038/s41467-018-05116-5" pmid="30002366" label="15" text="Cheng et al., 2018"}} Cheng, Desai, Handy et al. (2018).  Nat. Commun.
- {{cite key="advs3717-bib-0016" doi="10.3389/fphys.2019.00154" pmid="30863320" label="16" text="Nenni et al., 2019"}} Nenni, Fisher, James‐Zorn et al. (2019).  Front. Physiol.
- {{cite key="advs3717-bib-0017" doi="10.4049/jimmunol.1900459" pmid="31591148" label="17" text="Rhoo et al., 2019"}} Rhoo, Edholm, Forzán et al. (2019).  J. Immunol.
- {{cite key="advs3717-bib-0018" doi="10.1093/nar/28.1.27" pmid="10592173" label="18" text="Kanehisa et al., 2000"}} Kanehisa, Goto (2000).  Nucleic Acids Res.
- {{cite key="advs3717-bib-0019" doi="10.1038/srep11432" pmid="26066708" label="19" text="Han et al., 2015"}} Han, Shim, Shin et al. (2015).  Sci. Rep.
- {{cite key="advs3717-bib-0020" doi="10.1093/nar/gkx1013" pmid="29087512" label="20" text="Han et al., 2018"}} Han, Cho, Lee et al. (2018).  Nucleic Acids Res.
- {{cite key="advs3717-bib-0021" doi="10.1073/pnas.1414536112" pmid="25540417" label="21" text="Patel et al., 2015"}} Patel, Bernard, Milev et al. (2015).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0022" doi="10.1126/science.aay8085" pmid="33060333" label="22" text="Bosch et al., 2020"}} Bosch, Sánchez‐Álvarez, Fajardo et al. (2020).  Science
- {{cite key="advs3717-bib-0023" doi="10.1016/j.cell.2016.07.026" pmid="27610573" label="23" text="Wang et al., 2016"}} Wang, Huen, Luan et al. (2016).  Cell
- {{cite key="advs3717-bib-0024" doi="10.1073/pnas.1816411115" pmid="30530698" label="24" text="Qu et al., 2018"}} Qu, Duffy, Hirota et al. (2018).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0025" doi="10.1038/s41467-019-11400-9" pmid="31511530" label="25" text="Sengupta et al., 2019"}} Sengupta, Tang, Devine et al. (2019).  Nat. Commun.
- {{cite key="advs3717-bib-0026" doi="10.1038/nprot.2013.092" pmid="23868073" label="26" text="Mi et al., 2013"}} Mi, Muruganujan, Casagrande et al. (2013).  Nat. Protoc.
- {{cite key="advs3717-bib-0027" doi="10.1038/75556" pmid="10802651" label="27" text="27"}}  (2000).  Nat. Genet.
- {{cite key="advs3717-bib-0028" doi="10.1093/nar/gkaa1113" pmid="33290552" label="28" text="28"}}  (2021).  Nucleic Acids Res.
- {{cite key="advs3717-bib-0029" doi="10.1186/s12859-017-1559-2" pmid="28249561" label="29" text="Fabregat et al., 2017"}} Fabregat, Sidiropoulos, Viteri et al. (2017).  BMC Bioinf.
- {{cite key="advs3717-bib-0030" doi="10.1073/pnas.1015379107" pmid="21115824" label="30" text="Avivi et al., 2010"}} Avivi, Gerlach, Joel et al. (2010).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0031" doi="10.1016/0092-8674(90)90347-h" pmid="2180580" label="31" text="Ohno et al., 1990"}} Ohno, Takimoto, McKeithan (1990).  Cell
- {{cite key="advs3717-bib-0032" doi="10.1146/annurev-immunol-042718-041739" pmid="30673535" label="32" text="Martins et al., 2019"}} Martins, Carlos, Braza et al. (2019).  Annu. Rev. Immunol.
- {{cite key="advs3717-bib-0033" doi="10.1016/j.cell.2018.05.009" pmid="29861175" label="33" text="Walton et al., 2018"}} Walton, Patel, Brooks et al. (2018).  Cell
- {{cite key="advs3717-bib-0034" doi="10.1016/j.celrep.2020.01.026" pmid="32049004" label="34" text="Price et al., 2020"}} Price, Okumura, Haddock et al. (2020).  Cell Rep.
- {{cite key="advs3717-bib-0035" doi="10.1126/science.1081315" pmid="12702806" label="35" text="Sharma et al., 2003"}} Sharma, TenOever, Grandvaux et al. (2003).  Science
- {{cite key="advs3717-bib-0036" doi="10.1038/nri3787" pmid="25614319" label="36" text="McNab et al., 2015"}} McNab, Mayer‐Barber, Sher et al. (2015).  Nat. Rev. Immunol.
- {{cite key="advs3717-bib-0037" doi="10.1038/nature19840" pmid="27762356" label="37" text="Session et al., 2016"}} Session, Uno, Kwon et al. (2016).  Nature
- {{cite key="advs3717-bib-0038" doi="10.1126/science.1183670" pmid="20431018" label="38" text="Hellsten et al., 2010"}} Hellsten, Harland, Gilchrist et al. (2010).  Science
- {{cite key="advs3717-bib-0039" doi="10.1016/j.addr.2014.02.004" pmid="24576445" label="39" text="Schmitt et al., 2014"}} Schmitt, Gull, Brändli (2014).  Adv. Drug Delivery Rev.
- {{cite key="advs3717-bib-0040" doi="10.1101/pdb.prot099937" pmid="29437995" label="40" text="Sullivan et al., 2018"}} Sullivan, Levin (2018).  Cold Spring Harbor Protoc.
- {{cite key="advs3717-bib-0041" doi="10.1016/j.yexcr.2009.03.019" pmid="19332053" label="41" text="Dehne et al., 2009"}} Dehne, Brüne (2009).  Exp. Cell Res.
- {{cite key="advs3717-bib-0042" doi="10.1126/science.1150179" pmid="18006707" label="42" text="Yin et al., 2007"}} Yin, Wu, Curtin et al. (2007).  Science
- {{cite key="advs3717-bib-0043" doi="10.1038/s41580-018-0096-9" pmid="30635659" label="43" text="Reinke et al., 2019"}} Reinke, Asher (2019).  Nat. Rev. Mol. Cell Biol.
- {{cite key="advs3717-bib-0044" doi="10.1016/j.cell.2021.07.001" pmid="34324837" label="44" text="Brooks et al., 2021"}} Brooks, Behrendt, Ruhn et al. (2021).  Cell
- {{cite key="advs3717-bib-0045" doi="10.7554/eLife.63838" pmid="33752799" label="45" text="Nahrendorf et al., 2021"}} Nahrendorf, Ivens, Spence (2021).  Elife
- {{cite key="advs3717-bib-0046" doi="10.1016/j.redox.2018.04.011" pmid="29698924" label="46" text="Gardinassi et al., 2018"}} Gardinassi, Arévalo‐Herrera, Herrera et al. (2018).  Redox Biol..
- {{cite key="advs3717-bib-0047" doi="10.1073/pnas.1409968111" pmid="25331868" label="47" text="Gopinath et al., 2014"}} Gopinath, Lichtman, Bouley et al. (2014).  Proc. Natl. Acad. Sci. USA
- {{cite key="advs3717-bib-0048" label="48" text="Faber et al., 1994"}} Faber, Nieuwkoop (1994).  Normal Table of Xenopus Laevis (Daudin): A Systematical & Chronological Survey of the Development from the Fertilized Egg till the End of Metamorphosis
- {{cite key="advs3717-bib-0049" doi="10.1093/biostatistics/4.2.249" pmid="12925520" label="49" text="Irizarry et al., 2003"}} Irizarry, Hobbs, Collin et al. (2003).  Biostatistics
- {{cite key="advs3717-bib-0050" label="50" text="Bolstad et al., 2017"}} Bolstad (2017).
- {{cite key="advs3717-bib-0051" doi="10.1093/nar/gkv007" pmid="25605792" label="51" text="Ritchie et al., 2015"}} Ritchie, Phipson, Wu et al. (2015).  Nucleic Acids Res..
- {{cite key="advs3717-bib-0052" label="52" text="Benjamini et al., 2001"}} Benjamini, Yekutieli (2001).  Ann. Stat.
- {{cite key="advs3717-bib-0053" label="53" text="Warnes et al., 2019"}} Warnes, Bolker, Bonebakker et al. (2019).
