# Tracing information flow from Erk to target gene induction reveals mechanisms of dynamic and combinatorial control

### Maxwell Z Wilson

### Pavithran T Ravindran

### Wendell A Lim

### Jared E Toettcher

- Author information

- Article notes

- Copyright and License information

Corresponding Author and Lead Contact: Jared Toettcher, Lewis Thomas Laboratory Room 140, Washington Road, Princeton, NJ 08544, 609-258-9243 (phone), 609-258-1894 (fax), toettcher@princeton.edu

Issue date 2017 Sep 7.

## Summary

Cell signaling networks coordinate specific patterns of protein expression in response to external cues. Yet the logic by which signaling pathway activity determines the eventual abundance of target proteins is complex and poorly understood. Here, we describe an approach for simultaneously controlling the Ras/Erk pathway while monitoring a target gene’s transcription and protein accumulation in single live cells. We apply our approach to dissect how Erk activity is decoded by immediate-early genes (IEGs). We find that IEG transcription decodes Erk dynamics through a shared band-pass filtering circuit: repeated Erk pulses transcribe IEGs more efficiently than sustained Erk inputs. However, despite highly similar transcriptional responses, each IEG exhibits dramatically different protein-level accumulation, demonstrating a high degree of post-transcriptional regulation by combinations of multiple pathways. Our results demonstrate that the Ras/Erk pathway is decoded both by dynamic filters and logic gates to shape target gene responses in a context-specific manner.

Keywords: optogenetics, cell signaling, gene regulation, MAP kinase

## eTOC blurb

Signaling protein dynamics are widespread but their biological functions are poorly understood. In this issue of Molecular Cell , Wilson et al. use optogenetics to control Ras signaling while visualizing target gene responses, revealing dynamic and combinatorial control of gene expression.

## Introduction

Cells respond to extracellular stimuli in diverse ways: they may move, grow, or adopt specific cell fates. Such responses are typically controlled at two distinct levels. Initially, signaling pathways transmit information from membrane-localized receptors to intracellular compartments within seconds–minutes. On the order of minutes–hours, intracellular pathways modulate the expression of networks of target genes to induce prolonged changes in cell state. Yet although both signaling pathways and their downstream target gene networks have been the subject of intensive study, major questions remain about how they are interconnected. Which signaling pathways are sufficient to induce the expression of particular sets of target genes? How do specific signaling states, defined by the combination of active pathways and their temporal dynamics, determine which target genes are induced?

Addressing these important questions has been extremely challenging because of the complex interconnections between upstream signaling and downstream target genes. Receptor-level stimulation can activate many parallel pathways with complex dynamics, making it difficult to causally relate a single pathway to a particular target gene’s response. The expression of a single target gene product may also be regulated at multiple steps, from the initiation of transcription to the stabilization of protein products. Thus, an ideal approach for disentangling this complexity would have three properties: it would (i) isolate a single pathway at a time, to avoid regulation by uncontrolled signaling pathway combinations; (ii) exert precise control over stimulus dynamics, so as to causally relate input stimuli to downstream responses; and (iii) enable the experimentalist to monitor multiple nodes during the process of target gene induction to dissect regulation at each step of the central dogma.

Here, we develop an approach with exactly these properties, by coupling optogenetic stimulation with live-cell reporters of pathway activity, target gene transcription and target protein accumulation. Optogenetic control enables the selective activation of a single pathway, greatly reducing the combinatorial complexity of the signals that are turned on by extracellular stimuli ( Toettcher et al., 2013 ). Light can also be quickly toggled on and off, enabling the delivery of precisely defined input dynamics ( Hannanta-Anan and Chow, 2016 ). On the reporter side, the advent of CRISPR-based genome modification has made it possible to directly tag endogenous genes with fluorescent reporters for visualizing transcription ( Darzacq et al., 2009 ) and protein accumulation ( Stewart-Ornstein and Lahav, 2016 ). High resolution live-cell biosensors are also available for a growing number of intracellular signaling pathways ( Regot et al., 2014 ). We show that these diverse technologies can be combined in a single cell to provide a full input-output view of signaling pathway transmission through the central dogma ( Figure 1a ).

### Figure 1. A global map of Ras-induced transcriptional dynamics.

( a ) Schematic of an idealized system for connecting signaling dynamics to gene expression, implementing both controlled inputs and live-cell reporters at multiple nodes. ( b ) To determine PDGF- and Ras-specific transcriptomes, NIH3T3 OptoSOS cells were stimulated with PDGF or activating light and subjected to RNA-seq analysis. ( c,d ) Comparison of transcript abundance between unstimulated cells and 30 minutes of light-activated Ras ( c ) or between 30 min of PDGF and 30 min of light ( d ). Genes that were upregulated at any timepoint are colored red. ( e ) Transcript abundance for all upregulated genes, normalized to each gene’s maximal expression condition. Genes were hierarchically clustered using Ward’s method. See also Figure S1 .

We apply our approach to study a canonical signaling/gene expression interface: the regulation of immediate-early genes (IEGs) by the mammalian Ras/Erk pathway. IEGs are among the best-characterized targets of Ras/Erk signaling and play crucial roles in learning and memory ( Guzowski et al., 1999 ), cell proliferation, and cancer ( Miller et al., 1984 ). They are characterized by their rapidity of response, with transcript levels peaking 1–2 h after the addition of growth factor, and by the observation that IEG transcription does not require new protein synthesis, such that even quiescent cells are primed to induce IEGs. The expression of IEGs and other Ras-dependent genes is also thought to be subject to complex, multilayered regulation. Different growth factors can induce distinct dynamics of Erk activity, gene expression and cell fate outcomes ( Bishop et al., 1994 ; Marshall, 1995 ), leading to the proposal that certain IEGs selectively respond to sustained but not transient Erk stimuli. A putative mechanism for dynamic discrimination has even been established: Erk modulates both transcription and protein stabilization for the canonical IEG Fos ( Murphy et al., 2002 ), forming a coherent feed-forward loop that would be predicted to selectively respond to sustained inputs ( Mangan and Alon, 2003 ).

Recent studies using live-cell pathway reporters have uncovered far more ornate Erk dynamics than the canonical transient and sustained responses. Stochastic Erk pulses, traveling waves, and long-term oscillation have been observed both in vitro and in vivo ( Albeck et al., 2013 ; Aoki et al., 2013 ; Hiratsuka et al., 2015 ). Cellular responses that were previously thought to require sustained Erk stimulation may also be activated by specific pulse sequences, suggesting that these natural dynamics could play an important physiological role ( Zwang et al., 2011 ). Moreover, the contribution of different pathway combinations induced by growth factors remains poorly understood ( Klinghoffer et al., 2002 ). Together, these observations highlight the importance of revisiting questions about how time-varying Erk activity is interpreted by downstream genes with quantitative, single-cell resolution.

To address these questions, we combine precise control of Ras signaling with quantitative analysis of the dynamics of Erk localization, IEG transcription and IEG protein accumulation in single live cells. We find that optogenetic Ras stimulation induces a highly stereotyped, transient pulse of IEG transcription, after which IEGs remain insensitive to Ras stimulation for hours. Through a combination of mathematical modeling and experiments we demonstrate that transcriptional adaptation implements a tunable band-pass filter on Ras/Erk dynamics. Recurrent Erk pulses can efficiently activate target genes, whereas sustained activation or infrequent Erk pulses each lead to reduced transcription. Despite sharing a stereotyped global transcriptional response, we report that IEG induction at the protein level is subject to additional, gene-specific control. Thus, different combinations of extracellular stimuli activate distinct subsets of IEGs in a manner that cannot be predicted from their transcriptional responses. Our work thus reveals that dynamic and combinatorial regulation each play crucial roles in Erk-dependent IEG induction, but that these two regulatory modes act at distinct levels of the central dogma.

## Results

### OptoSOS stimulation activates the dynamic Ras transcriptome

In prior work we developed an optogenetic system for delivering highly precise, time-varying inputs to Ras, termed OptoSOS ( Toettcher et al., 2013 ). This system relies on a membrane-targeted photoswitchable protein (Phy-CAAX) and a cytoplasmic Ras activator (PIF-SOScat) whose localization to the membrane can be triggered on and off by exposure to 650 and 750 nm light. We found that this system is selective for Ras/Erk and does not activate parallel growth factor signaling branches such as PI3K/Akt, Src, or Jnk ( Toettcher et al., 2013 ). It can also be used to deliver highly precise levels and dynamics of Ras/Erk signaling both in vitro and in vivo ( Johnson et al., 2017 ). As a major goal of the present study is to extend the reach of our OptoSOS system to probe target gene induction, we first set out to globally assess the transcriptional response to light-activated Ras and compare it to that induced by growth factor stimulation.

We stimulated NIH3T3 OptoSOS cells with either constant activating red light or PDGF and measured transcriptional responses by RNAseq. Total mRNA was collected after 0, 30, 60 and 120 minutes and used to track the dynamics of transcript abundance in both conditions ( Figure 1b ). Genes were defined as upregulated if they were induced at least three-fold over unstimulated cells for at least two consecutive timepoints ( Figure 1c,d , red points; Figure S1a ). By these criteria we detected 118 genes that were upregulated within 2 h by either PDGF or light stimulation, a comparable number of Ras-responsive genes to that found in previous studies ( Tullai et al., 2007 ).

We found that both PDGF and light induced nearly identical profiles of gene expression, with 100/118 genes induced by PDGF and 110/118 induced by light. At each time point we found excellent agreement between the levels of gene induction in response to both stimuli ( Figure 1d ; Figure S1b ). This agreement also extended to response dynamics ( Figure 1e ), where hierarchical clustering revealed three classes of dynamic responses: an early response peaking within 30 min, an intermediate response peaking at ~1 h, and a late response where gene expression gradually increased over the full 2 h timecourse. In all three classes, we found that light and PDGF led to highly similar expression changes over time. We thus concluded that sole stimulation of the Ras/Erk pathway by light was sufficient to recapitulate at least the first two hours of the PDGF-induced transcriptional response.

### Developing an engineered cell line for single-cell profiling of Ras-dependent IEG induction

Although RNAseq provides a global snapshot of target gene induction, its insights are limited in some important respects. RNAseq only reports on transcript levels, whereas signaling pathways such as Ras/Erk can influence multiple steps along the central dogma by regulating mRNA stability ( Amit et al., 2007 ), target protein levels ( Murphy et al., 2002 ), and even protein subcellular localization ( Grimm et al., 2012 ). Such multi-level regulation may be important for implementing the regulatory networks that shape target gene responses ( Mangan and Alon, 2003 ). In addition, RNAseq relies on population-averaged measurements at a small number of timepoints, whereas Erk activity can vary rapidly and asynchronously across a population of cells ( Albeck et al., 2013 ). Population-averaged measurements thus cannot be used to accurately relate signaling dynamics to target gene induction. To surmount these issues we sought to couple our OptoSOS system to live-cell reporters of signaling pathway output (e.g. Erk activity), target gene transcription and target protein accumulation ( Figure 2a ).

#### Figure 2. A system for profiling Ras/Erk control of IEGs in single live cells.

( a ) Schematic overview of all-optical input-output system. Dynamic Ras stimuli can be delivered by illuminating OptoSOS cells with red/infrared light. Ras pathway activity, target gene transcription and target protein accumulation are inferred from BFP-Erk localization, MCP-mCherry nuclear foci, and msfYFP expression respectively. ( b ) Co-transfection of Cas9 with an appropriate gRNA and the msfYFP-MS2(24X) flanked by homology to the genomic cut site induces stable integration of the msfYFP-MS2 tag at an endogenous genomic locus. ( c ) Fold-change of expression profiles for each IEG tagged using the approach in b . ( d ) Images of msfYFP expression for each genomically-tagged IEG used in this study. Red box indicates tags that are mislocalized or exhibit fluorescent protein cleavage. See also Figure S2 .

To do so, we took advantage of live-cell reporters that were recently developed at all three of these individual nodes. At the signaling level, we previously demonstrated that the nuclear translocation of a fluorescent Erk fusion protein faithfully tracks light stimuli delivered to the OptoSOS system ( Toettcher et al., 2013 ). At the transcript level, the MS2/MCP system can be used to quantitatively visualize transcription from endogenous genomic loci ( Garcia et al., 2013 ; Larson et al., 2011 ). In this system, multiple repeats of an RNA stem-loop (MS2 loops) are introduced into a target gene. During transcription, nascent MS2 loops are bound by a fluorescent viral coat protein (MCP-mCherry), resulting in the appearance of a bright, fluorescent spot at the site of transcription. At the protein level, we adopted a strategy of introducing a fluorescent protein fusion into the endogenous gene locus ( Stewart-Ornstein and Lahav, 2016 ). We chose a superfolder YFP variant (msfYFP) for its fast maturation time (< 10 min), enabling accurate measurement of fast changes in protein levels ( Pedelacq et al., 2006 ). Finally, we incorporated a fluorescent histone 2B (H2B-dirFP) to label nuclei for cell segmentation ( Regot et al., 2014 ).

We pursued a two-step approach to integrate all of these components in a single cell line. First, we generated a clonal NIH3T3 “chassis” cell line that expresses all system components that are independent of a specific target gene (the OptoSOS system, BFP-Erk, MCP-mCherry, and H2B-dirFP) ( Figure S2a ). Light stimulation of the chassis cell line reversibly translocated SOScat on and off of the membrane and induced Erk phosphorylation to levels comparable with PDGF induction ( Figure S2b–e ). Second, we modified our chassis cell line to tag specific Ras-responsive target genes. We designed an msfYFP-24xMS2 reporter tag that can be integrated at the C terminus of any target gene of interest using CRISPR-Cas9 ( Figure 2b ; STAR Methods). Our cassette is designed to be inserted in-frame at the C terminus of the target gene, enabling us to visualize both protein accumulation (from msfYFP fluorescence) and target mRNA production (from MCP-mCherry nuclear foci).

We used our approach to construct cell lines for five canonical IEGs: fos , rhob , btg2 , klf2 , and dusp4 . These genes were chosen because they exhibited a wide range of dynamic responses by RNAseq ( Figure 2c ) and are involved in diverse biological processes. After sorting for msfYFP expression, we confirmed proper integration of all five tags by genomic PCR and sequencing. Henceforth we refer to the five resulting cell lines according to which target gene is tagged in each case (OptoSOS-Fos, OptoSOS-RhoB, etc.).

All five IEG reporter cell lines were subjected to extensive testing and validation. First, we checked that the MS2/MCP system was able to detect stimulus-dependent transcription. Transcription could be induced by light or PDGF, and was blocked by the transcription inhibitor actinomycin D or the MEK inhibitor U0126 ( Figure S2f–i ). Second, we probed lysates collected from each cell line with an anti-GFP antibody to validate that IEG-msfYFP fusion proteins were expressed at the correct molecular weight ( Figure S2j ). Four of five genes passed this test, but it was revealed that the msfYFP tag was cleaved from the Klf2-msfYFP fusion protein. Our Klf2.YFP cell line could thus be used to report on the rates of mRNA production and translation (by quantifying MCP-mCherry foci and YFP induction, respectively) but not total Klf2 protein levels or localization.

Third, we validated proper protein localization of each fusion protein by live-cell microscopy. This test revealed a defect in RhoB-YFP localization, which can be explained by the loss of a functional CAAX sequence as a result of the C-terminal msfYFP fusion. We found that adding the RhoB-CAAX sequence back to the C-terminus of YFP rescued RhoB’s membrane localization, and comparing the levels of nuclear RhoB-YFP and membrane-localized RhoB-YFP-CAAX in individual cells demonstrated that both exhibited similar dynamics after light stimulation ( Figure S2k–m ).

Finally, to test that our tagging system did not dramatically alter mRNA or protein half-life we measured Fos-msfYFP decay after a pulse of light-stimulated Erk ( Figure S2n ). Fos-msfYFP exhibited a half-life of ~40 min, consistent with published reports for the untagged Fos protein in 3T3 cells after pulsatile Erk activation ( Murphy et al., 2002 ). Taken together, our results demonstrate the flexibility of the chassis line / CRISPR-tagging approach as a general method to track mRNA production and protein accumulation of genes of interest in single live cells.

### Similar IEG transcription dynamics suggest a common Ras-responsive module

Our OptoSOS-IEG cell lines can be used to control Ras activity while simultaneously tracking responses at three output nodes: MAPK signaling output, target gene transcription, and target protein accumulation. We found that sequences of red/infrared light could be used to reversibly stimulate OptoSOS activity and gene expression, even while performing four-color fluorescent imaging at multiple z-positions to ensure that all nuclear MCP foci were captured ( STAR Methods ). Focusing first on the OptoSOS-RhoB and -Fos cell lines, we observed that pulses of activating red light drove corresponding pulses of nuclear Erk and target gene transcription, as well as the gradual accumulation of RhoB-YFP or Fos-YFP protein ( Figure 3a,b ; Movie S1 ).

#### Figure 3. Visualizing signal transmission through the central dogma.

( a ) Nuclear BFP-Erk (left), MCP-mCherry transcriptional foci (middle), and RhoB-msfYFP protein accumulation (right) in response to a sequence of red and infrared light inputs applied to OptoSOS-RhoB cells. ( b ) Representative images before and after light stimulation for the cell quantified in a . Note the appearance of two foci (red arrows) corresponding to the rhob expression from both genomic loci. ( c ) Sustained light stimulation of all five OptoSOS-IEG cell lines. Curves indicate mean + SEM of nuclear BFP Erk translocation (left), MCP-mCherry nuclear focus intensity (middle), and msfYFP-IEG protein accumulation (right) from at least 20 cells per panel. ( d ) Delay times (mean + SEM) between maximum instantaneous nuclear BFP-Erk accumulation and peak target gene activation. ( e ) The amplitude of transcriptional foci (mean + SEM) after light stimulation plotted against the 3′ UTR length for each IEG. Dotted line indicates linear fit. ( f ) Quantification of cytoplasmic Btg2-YFP in cells treated with Dox or PDGF. Mean + SEM are shown. See also Figure S3 .

How might information from dynamic Ras/Erk signaling be decoded into IEG accumulation? To answer this question, we imaged Erk localization, transcript production and protein accumulation of all five IEGs ( Figure 3c ; Movie S2 ). Continuous red light stimulation led to immediate and sustained Erk accumulation in the nucleus, as expected from prior work ( Toettcher et al., 2013 ). Light-activated Erk induced transcription of all five target genes with strikingly similar dynamics, reaching a transient peak of activation and then adapting back to baseline over the next hour. In contrast, we observed highly divergent responses at the level of target protein accumulation. Some gene products were strongly induced by light (RhoB and Fos), whereas for others, OptoSOS stimulation induced little to no change in msfYFP accumulation (Btg2 and Klf2). We also observed one case where nuclear-cytoplasmic shuttling, but not overall protein accumulation, responded to light-activated Ras (Dusp4). In sum, all IEGs exhibited highly similar dynamics at the transcriptional level, yet led to a wide variety of protein-level outcomes.

Just as in our prior transcriptomic analysis, optogenetic Ras stimulation and PDGF treatment broadly induced qualitatively similar transcript- and protein-level responses ( Figure S3a ). Both stimuli elicited a transient pulse of IEG transcription, as well as accumulation of the same IEG protein products. However, some differences were also apparent: PDGF treatment induced a pulse of nuclear Erk that decreased to an intermediate level over ~30 min, possibly due to receptor-level negative feedback ( Mori et al., 1992 ). Consistent with the lower sustained amplitude of Erk signaling, PDGF also induced noisier transcriptional responses and reduced nuclear-cytoplasmic shuttling of Dusp4.

The light-induced transcriptional dynamics we observed were surprising for two reasons: they lacked the characteristic “bursting” dynamics reported by prior studies using the MS2/MCP system ( Senecal et al., 2014 ) and they were limited in duration to the first hour of stimulation, despite continuous light stimulation and nuclear Erk accumulation. Bursts of transcription are typically explained by the probabilistic switching of a DNA locus between an “ON” state that produces mRNA and an “OFF” state with a low rate of transcription. In contrast, IEG transcription was largely deterministic: for all genes we observed highly synchronous, sustained transcription that began 10–20 mins after light stimulation and then returned to baseline over the subsequent ~1 hour ( Figure 3d ; Movie S2 ). The similarity across all five genomic loci raised the possibility that all IEGs share a single transcriptional regulatory module that initially induces a constant, high level of transcript production and then adapts over time.

We reasoned that if IEGs are regulated by a single transcriptional input module, each gene may also exhibit a similar amplitude of transcription. Amplitude can be determined from the brightness of nuclear MCP foci, which should be proportional to the number of nascent transcripts whose MS2 stem-loops have already been transcribed and loaded with MCP protein. For two genes with equal rates of transcription, the brightness of foci should be proportional to the length of the 3′ untranslated region (UTR) following transcription of the MS2 loops. Strikingly, we found that this naïve model was sufficient to explain the intensity of transcriptional foci for all five IEGs ( Figure 3e ): burst intensity was linearly proportional to 3′ UTR length across all five IEGs tested, as would be predicted if each was transcribed with similar rates of polymerase loading, elongation, and termination. Taken together, our results suggest that IEGs share highly similar transcriptional responses, with a similar amplitude and duration of transcript production in response to a constant mitogenic stimulus.

### IEG protein accumulation is regulated by combinatorial signaling control

Our initial experiments revealed that IEGs exhibit strong similarities in transcriptional dynamics but divergent patterns of protein accumulation. Where might these differences arise? To address this question we focused on Btg2, an IEG with no detectable protein accumulation in response to light. Moreover, none of the dynamic light inputs applied in this study induced Btg2-YFP accumulation, strongly suggesting that Ras temporal dynamics alone are insufficient to regulate Btg2. We thus sought to test whether different combinations of pathways might instead elicit a Btg2 response.

Btg2 is also known to be activated in contexts other than growth factor signaling; notably, its transcription is induced after DNA damage in a p53-dependent manner ( Porter et al., 2016 ). To test if DNA damage would elicit fundamentally different transcript- or protein-level dynamics, we treated OptoSOS-Btg2 cells with the DNA damaging agent doxorubicin (Dox) or PDGF. Both Dox and PDGF induced similar MCP foci indicating btg2 transcription, but only Dox led to the induction of Btg2-YFP at the protein level ( Figure 3f ). In Dox-treated cells the levels of Btg2-YFP continued to accumulate over at least 6 hours. As Btg2 is known to be highly unstable in resting cells, with a protein half-life of less than 15 min ( Mauxion et al., 2008 ), it is possible that DNA damage signaling acts both to activate btg2 transcription and stabilize Btg2 protein.

The post-transcriptional regulation we observed for Btg2 led us to hypothesize that distinct cellular inputs such as growth factor stimulation and DNA damage might be differentially decoded by other IEGs as well. To further elucidate the range of computations made by IEGs, we set out to systematically compare Btg2 to the two genes that showed strong protein-level responses to PDGF, Fos and RhoB. We treated OptoSOS-Btg2, Fos, and RhoB cells with Dox, PDGF or a cocktail of both stimuli and quantified transcription and protein accumulation. Each target gene exhibited distinct logical responses to Dox, PDGF or their combination ( Figures S3b–d ; Movie S3 ). These experiments revealed cases where the mRNA- and protein-level responses were dramatically different for a single gene. For instance, we observed transcription without detectable protein accumulation for Btg2, Dusp4, and Klf2 after light and PDGF stimulation ( Figure 3c ; Figure S3c ). Moreover, although PDGF and PDGF+Dox treatment led to rhob transcription, only PDGF induced RhoB protein accumulation ( Figures S3e–g ). Thus, despite a common transcriptional response, individual IEGs are subject to diverse post-transcriptional regulation that ensures protein-level responses are limited to specific combinations of stimuli.

### Dephosphorylation of nuclear Erk drives transcriptional adaptation

We have shown that continuous Ras stimulation drives persistent Erk phosphorylation and nuclear localization, yet only elicits transient IEG transcription. Conversion of a persistent input to a transient response is a hallmark of adaptation, a process that is prevalent in a wide range of sensory systems (e.g. animal vision; cellular stress responses). Adaptation is thought to allow pathway responses to a wide range of input stimulus strengths ( Hoeller et al., 2014 ). It can be achieved by a variety of detailed mechanisms, but typically involves the delayed induction of a negative regulator, either in proportion to the input (thereby forming an incoherent feed-forward loop) or to the output (a negative feedback loop) ( Ma et al., 2009 ). Many potential feedback loops have been identified that could potentially regulate Ras/Erk signaling and downstream gene expression ( Amit et al., 2007 ), and we sought to identify whether any of these network motifs play an indispensable role in IEG transcriptional adaptation.

Based on the ~1 h timescale of adaptation in our system, we reasoned that the negative regulator may also be an Erk target gene. We tested whether treatment with the translation inhibitor cycloheximide (CHX) could block transcriptional adaptation, focusing primarily on OptoSOS-RhoB cells. Indeed, CHX treatment completely abrogated adaptation of rhob transcription, leading to sustained, high-amplitude transcription over time ( Figure 4a ; Movie S4 ). Similar results were obtained from the other four target genes and also extended to dynamic stimuli: in the presence of CHX, transcriptional dynamics precisely tracked time-varying light inputs for at least 5 hours ( Figure S4a,b ). Newly-synthesized negative regulators are thus sufficient to explain all of the transcriptional adaptation we observe, ruling out contributions from known post-translational feedback loops (e.g. Raf phosphorylation by Erk) or additional Ras-to-Erk feed-forward signaling.

#### Figure 4. Organelle-specific dephosphorylation of nuclear Erk drive transcriptional adaptation.

( a–d ) Quantification of MCP-mCherry nuclear foci (mean + SEM) over time in OptoSOS-RhoB cells after light stimulation. Cells were stimulated with cycloheximide (CHX) or vehicle control in ( a ), light with or without pre-treatment with PDGF in ( b ), PDGF with or without pre-treatment with light in ( c ), and sequential stimulation with light and 10% fetal bovine serum in ( d ). ( e ) Images of dpErk localization in the OptoSOS chassis cell line after light-stimulation and in the presence or absence of CHX. Images show fluorescent histone H2B-diRFP (left), antibody staining for dpErk (middle) and BFP-Erk2 localization (right). ( f ) Nuclear and cytoplasmic dpErk quantified over time after light stimulation (mean + SEM), with or without CHX. ( g ) MCP-mCherry nuclear focus intensity (mean + SEM) in cells transduced with BFP-Erk2 D319N (blue) or BFP-Erk2 (red). ( h ) Negative feedback on nuclear Erk can be blocked by translation inhibition and reduced by expression of Erk D319N. See also Figure S4 .

We also tested whether the adaptation uncovered by optogenetic Ras stimulation was relevant to the physiological inputs that normally activate the Ras/Erk pathway in fibroblasts. Again focusing on the RhoB-YFP cell line, we first tested whether PDGF pre-treatment could induce an adapted state that would interfere with subsequent light-induced transcription ( Figure 4b ). We found that PDGF induced a pulse of rhob transcription that, after adaptation, prevented further light-induced transcription. Conversely, pre-treatment with a 90 minute light pulse also prevented PDGF-induced transcription ( Figure 4c ). Similar results were also obtained for serum treatment, an alternative Erk-activating stimulus ( Figure 4d ). Our results thus demonstrate transcriptional adaptation is a general response to sustained Ras/Erk stimuli, and could serve as an integration point for comparing recent Erk-activating inputs.

We next sought to identify the molecular process targeted by this adaptation circuit. Erk-dependent negative feedback could in principle operate upstream of Erk, targeting members of the Ras/Erk cascade, or downstream, targeting Erk or the transcriptional machinery directly. However, sustained light stimulation continued to drive nuclear Erk localization even long after transcription had fully adapted, consistent with upstream signaling that does not adapt ( Figure 3c ). We therefore focused on downstream nodes, starting with nuclear Erk activity. Immunofluorescence imaging of doubly-phosphorylated Erk (dpErk) after light stimulation revealed that nuclear Erk phosphorylation also adapted to pre-stimulus levels on the same timescale as IEG transcription, and that adaptation was blocked by CHX pretreatment ( Figure 4e,f ). In contrast, cytoplasmic dpErk levels remained high as long as light was present and were unaffected by CHX. Similar effects on nuclear dpErk levels were also obtained when transcription was blocked by actinomycin D treatment ( Figure S4c,d ), confirming that negative feedback acts via new transcript/protein synthesis.

Our data are thus consistent with a model of organelle-specific negative feedback. A sustained input to Ras induces continuous MEK activity and phosphorylation of cytoplasmic Erk, leading to Erk nuclear translocation. Negative feedback in the nucleus (but not cytoplasm) leads to dephosphorylation of nuclear Erk without affecting cytoplasmic MEK activity, resulting in a state with high nuclear Erk levels but low kinase activity and suppression of Erk-dependent transcription.

We hypothesized that negative feedback on nuclear Erk might depend on a well-described class of negative regulators, the dual specificity phosphatases (DUSPs). Multiple members of the DUSP family are known to dephosphorylate Erk and are also restricted to the nucleus ( Caunt et al., 2008 ). Our RNAseq data confirm that dusp genes are induced in response to Ras activation ( Figure S4e,f ), thereby forming a putative negative feedback loop. To further test this model, we used a mutant allele of Erk (ErkD319N) known to confer insensitivity to DUSPs ( Brunner et al., 1994 ; Caunt et al., 2008 ). We transduced OptoSOS-RhoB cells with similar expression levels of BFP-Erk or BFP-ErkD319N ( Figure S4g ) and monitored light-induced rhob transcription and RhoB-YFP protein levels. When compared to unmutated Erk, light-stimulated ErkD319N cells showed a higher overall amplitude of rhob transcription and did not completely adapt, leading to persistent puncta of nuclear MCP ( Figure 4g ; Movie S5 ). We also observed higher levels of RhoB-YFP accumulation in ErkD319N-expressing cells ( Figure S4h ).

Despite their persistent transcriptional response, some adaptation was still present in D319N cells. This residual adaptation could be explained in three ways: first, our cells express ErkD319N on top of endogenous Erk1 and Erk2, which could still be targeted by DUSPs; second, the D319N mutation may only partly block DUSP binding; or third, additional negative regulators of nuclear Erk may also contribute to adaptation. Nevertheless, our results demonstrate that Erk-dependent DUSP phosphatase activity plays at least a partial role in limiting the duration of IEG transcription, providing one mechanism for ensuring transient IEG transcription despite sustained MAPK pathway activation ( Figure 4h ).

### Adaptation of IEG transcription implements band-pass filtering of Erk dynamics

Our studies have so far implicated negative feedback in limiting IEG output in response to constant, sustained Erk inputs. Yet more complex Erk dynamics have been observed in experimental systems ranging from cultured epithelial cells ( Albeck et al., 2013 ) to primary cells in live mice ( Hiratsuka et al., 2015 ). Some evidence suggests that Erk target genes may be selectively transcribed in response to certain dynamic stimuli, although the mechanisms underlying dynamic filtering are still unknown ( Aoki et al., 2013 ). How might transcriptional adaptation affect responses to the Erk dynamics observed in diverse natural contexts?

To address this question, we first built a mathematical model focused on three central processes: activation of Erk by upstream inputs, feedback inhibition on nuclear Erk, and Erk-induced transcription of target genes. Our model consists of four equations representing Erk, dusp transcripts, DUSP protein (which represent both DUSPs as well as any other putative Erk-dependent negative regulators), and transcription of a representative target IEG ( Figure 5a ; STAR Methods; Supplementary Code ). We set out to use this model as a simple and concise framework for investigating how MAPK pathway dynamics might affect the magnitude of IEG responses.

#### Figure 5. Adaptation of IEG transcription implements a band-pass filter of dynamic Erk activity.

( a ) Mathematical model of Erk-induced transcription. Schematic representation of interactions simulated using equations representing nuclear dpErk, dusp mRNA, Dusp protein, and IEG transcripts with differing sensitivities to Erk. ( b ) Simulations showing adaptation of transcription under continuous light (top) but repeated bouts of transcription in response to intermittent light pulses (bottom). ( c ) Simulations showing decreased transcription if the frequency of light pulses is too high (top) or low (bottom). ( d ) Simulated total transcript production as a function of t OFF for target genes with different sensitivities to Erk ( K i ). Each curve is normalized to its peak output. ( e ) Images of transcriptional foci (top; white arrows) and quantified MCP-mCherry nuclear focus intensity (bottom) of a representative OptoSOS-RhoB cell demonstrating repeated responses to optimally spaced input pulses. ( f ) Quantification of MCP-mCherry nuclear focus intensity (mean + SEM) during timecourses as in e , where cells were subjected to 20 min activating light pulses separated by inactivating light pulses lasting from 4 to 384 min. See also Figure S5 .

We focused primarily on simulating inputs that are reminiscent of the experimentally-observed endogenous Erk activity pulses, which typically last for ~20 min and occur with a time between pulses that varies with cellular context, ranging from ~30 min to ~4 h ( Albeck et al., 2013 ; Aoki et al., 2013 ). We applied inputs with a constant 20 min t ON but variable t OFF ( Figure 5b,c ). Continuous stimulation (t OFF = 0 min) drove adaptation in target transcription due to induction of negative feedback, similar to that observed experimentally ( Figure 5b ; upper panel). In contrast, recurrent input pulses (t OFF = 64 min) were much more efficient, leading to repeated pulses of target transcription without triggering adaptation ( Figure 5b ; lower panel). Our results were highly sensitive to t OFF : too much time between pulses and transcription was inefficient; too little, and adaptation led to a damping envelope that reduced the response amplitude of later pulses ( Figure 5c ). Thus, the model predicts that an intermediate stimulus frequency can drive maximum IEG expression, the hallmark response of band-pass filtering.

We next tested whether band-pass filtering might be altered by parameters that could vary between target genes. We found that the parameter K i , which represents the level of Erk required to induce half-maximal transcript production, is a critical determinant of dynamic filtering ( Figure 5d ). For promoters with high Erk sensitivity (low K i ), simulations revealed that even the low Erk activity reached after adaptation could induce a transcriptional response. High-sensitivity promoters would thus be expected to respond to constant stimuli and act as low-pass filters of Erk dynamics ( Figure 5d , light blue). In contrast, band-pass filtering was predicted for promoters with low to intermediate Erk sensitivity (i.e. intermediate-high values of K i ). In this regime, the optimal stimulus frequency varied with a gene’s Erk sensitivity ( Figure 5d ). Notably, a wide range of Ras/Erk dynamics have been observed experimentally, with t OFF ranging from 15′ to multiple hours ( Albeck et al., 2013 ; Shankaran et al., 2009 ). As expected, we found that negative feedback was necessary for adaptation and band-pass filtering. A second parameter, mRNA stability, was predicted to have no effect on dynamic filtering ( Figure S5a,b ). Our computational results thus demonstrate that a remarkably simple model – Erk adaptation coupled to target promoters with varying Erk sensitivity – could relay these different naturally-occurring Erk dynamics to distinct sets of target genes.

We next set out to compare our model results to experimental IEG induction profiles. We first tested if recurrent input pulses could indeed drive multiple rounds of transcription without triggering adaptation. We stimulated OptoSOS-RhoB cells with 20 min activating red light pulses separated by 20 min periods of deactivating infrared light and monitored rhob transcription. We observed repeated pulses of rhob transcription that tracked our light input for at least 5 h, confirming that Erk pulses can repeatedly activate IEG transcription without triggering complete adaptation ( Figure 5e ; Movie S6 ). We next tested if all 5 IEGs were bandpass filtered by measuring their responses across a range of dynamic light stimuli. We delivered 20 min pulses of activating light separated by periods of deactivating light (t OFF ) ranging from 4–334 minutes. We found that 4 of 5 genes exhibited clear maximal responses at intermediate input pulse frequencies, with klf2 exhibiting a weaker frequency-selective response. Interestingly, the optimal frequency of stimulation varied between IEGs ( Figure 5f ; Figure S5c ), with dusp4 and btg2 sharing a peak output (t OFF = 128 min) and fos / rhob exhibiting different maximum responses (t OFF = 32 min and 64 min, respectively). Band-pass filtering was also evident at the protein level for Fos-YFP ( Figure S5d,e ). We thus conclude that IEGs can act as tunable band-pass filters of upstream stimulus dynamics. More broadly, our results reveal that a rich set of signals can be transmitted through the Ras/Erk pathway and processed to induce dynamics-sensitive gene expression.

## Discussion

### The OptoSOS system: tracing signal flow through the central dogma in live cells

The development of live cell biosensors at multiple intracellular nodes is revolutionizing our understanding of the fundamental dynamics governing cell signaling ( Purvis and Lahav, 2013 ), transcription ( Larson et al., 2011 ) and translation ( Wu et al., 2016 ). However, despite an increasingly detailed picture within each level, we are only beginning to understand how information is propagated between them. Here we set out to implement an end-to-end system for dissecting information flow through a signaling pathway to the nucleus, and then back out through the central dogma for specific target genes.

Based on our data, we propose a two-tiered scheme by which upstream signaling regulates IEG accumulation ( Figure 6 ). At the transcriptional level, we find that the production of IEG mRNA is dynamically gated: repeated pulses of Erk activity drive multiple cycles of transcription, whereas sustained or infrequent inputs induce lower levels of transcription. Modeling and experimental data indicate that dynamic filtering can be regulated in a gene-specific manner, leading to different amounts of transcript production even for a single dynamic input stimulus.

#### Figure 6. IEGs are regulated by dynamic and combinatorial control.

Our study suggests a two-tiered scheme for IEG regulation. First, IEG transcription is dynamically controlled by the Ras/Erk pathway. Long-term Erk inputs lead to adaptation of IEG transcription, whereas periodic Erk stimuli lead to repeated cycles of transcriptional induction. Second, IEG protein production is combinatorially controlled: two stimuli that both elicit transcription can have differential protein-level outcomes, demonstrating that different pathway inputs control both transcriptional and post-transcriptional steps.

We also find evidence for a second level of regulation, acting post-transcriptionally, that controls which IEGs are produced in response to extracellular cues. Despite similar transcription profiles, many IEGs do not accumulate at the protein level after light-activated Ras or PDGF stimulation. Moreover, IEG protein accumulation can be induced or suppressed by specific combination of signaling cues. For instance, although rhob is always transcribed in response to growth factor treatment, RhoB protein induction appears to evaluate the logical expression “growth factor AND NOT DNA damage”. Our observations thus suggest that even for a classic signaling-to-gene-expression system like the growth factor control of IEGs, rich layers of regulation remain to be uncovered and mechanistically understood.

The two-tiered regulatory scheme we propose might enable cells to combine information encountered by the cell on very different timescales ( Gordley et al., 2016 ). On a slow timescale, transcript accumulation could respond to multiple cycles of dynamic pathway activity, enabling cells to integrate information about environmental conditions (e.g. whether the cell’s environment is permissive for growth) over periods of multiple hours. In contrast, a fast layer of post-transcriptional combinatorial control could enable cells to rapidly transduce information from additional input pathways (e.g. the acute presence of cellular stress) into a protein-level response, taking advantage of transcripts that have already integrated long-timescale information.

### A pulse generator links Erk dynamics to target gene transcription

The observation of band-pass filtering at the transcriptional level could have far-reaching consequences for understanding how information is transmitted from the Ras/Erk pathway to target gene induction. Rather than focusing solely on model cellular contexts where Erk activity is thought to be either transient or sustained, our work points to the importance of the pulsatile Erk dynamics that have now been observed across a wide range of contexts both in vitro ( Albeck et al., 2013 ; Aoki et al., 2013 ; Shankaran et al., 2009 ) and in vivo ( Hiratsuka et al., 2015 ; Kumagai et al., 2015 ). Moreover, we found that the enrichment of Erk in the nucleus does not necessarily imply a high level of nuclear Erk activity. Such organelle-specific regulation provides an elegant solution to the challenge of decoupling the multiple roles of Erk within the cell, enabling the dynamic regulation of target genes without affecting Erk substrate phosphorylation in other cellular compartments. Our results also highlight the importance of biosensors that report directly on kinase activity, not just protein localization ( Regot et al., 2014 ).

Why might a pathway encode information in a temporal sequence of pulses rather than in the amplitude or duration of a constant stimulus? One possible reason may relate to the role of Ras/Erk signaling in disease: cancer and many developmental disorders are thought to rely on enhanced signaling through the Ras/Erk pathway to drive improper proliferation or differentiation ( Johnson et al., 2017 ). We would predict that oncogenic Ras pathway mutations (e.g. at EGFR, Ras or Raf) would induce nuclear Erk activity that would still be subject to DUSP-mediated adaptation and thus drive a brief transcriptional pulse, providing a valuable brake on sustained growth-promoting gene activation. This model would imply that nuclear-localized, Erk-specific DUSPs play a crucial role in suppressing Erk-dependent transcription in response to activating Ras pathway mutations and function as important tumor suppressors, as has recently been reported ( Balko et al., 2013 ; Rushworth et al., 2014 ).

A second reason that temporal encoding may be advantageous is that it could enable a single pathway to be repurposed to differentially regulate target genes. Our model demonstrates that a remarkably simple network – a single negative feedback loop, coupled to target gene promoters with different sensitivities to Erk – enables target genes to act as tunable band-pass filters that respond to specific frequencies of Ras pulses. The frequency of upstream stimuli may thus be decoded into distinct cellular responses, consistent with recent studies showing that pulsatile NGF stimulation induces more homogenous differentiation in PC-12 cells than does continuous stimulation ( Ryu et al., 2016 ), as well as by the finding that certain frequencies of osmolarity stress dramatically reduce yeast cell growth ( Mitchell et al., 2015 ). Future studies combining precise optogenetic stimuli and reporters of cell fate could shed new light on whether the dynamics of a single pathway are sufficient to distinguish among cell fate responses.

## STAR Methods

### CONTACT FOR REAGENT AND RESOURCE SHARING

Further information and requests for resources and reagents should be directed to and will be fulfilled by the Lead Contact, Jared Toettcher, ( toettcher@princeton.edu ).

### METHOD DETAILS

#### Cell culture

NIH 3T3 mouse embryonic fibroblasts were grown in DMEM supplemented with 10% FBS. Cells were maintained on Thermo Scientific ™ Nunc ™ Cell Culture Treated Flasks with Filter Caps and grown at 37°C with 5% CO 2 . The number of passages of any cell line was limited to 10. For cell lines expressing puromycin and/or hygromycin resistance genes media was supplemented with 50 μg/ml hygromycin and/or 1 μg/ml puromycin.

#### RNA sequencing

NIH3T3 OptoSOS cells were starved overnight and stimulated with PDGF or light for the appropriate time. Total RNA was collected by TRIzol treatment followed by isopropanol precipitation. mRNA purification and cDNA library preparation were performed using the TruSeq mRNA library preparation kit (Illumina), resulting in a single pooled cDNA library of barcoded samples from all stimulus conditions. The quality of the cDNA library from each experimental condition was separately assessed by Agilent Bioanalyzer. After pooling equal quantities of each barcoded sample, 50 bp reads were collected on 3 lanes of an Illumina HiSeq 2000.

Sequenced reads were trimmed for adaptor sequence and masked for low-complexity or low-quality sequences. All reads from the same index (e.g. the same experimental condition) were pooled from all 3 lanes, resulting in a total of 30–50 million reads per condition. Any remaining ribosomal/tRNA reads were excluded by first using Bowtie to map to an rRNA/tRNA genome, and discarding any successfully-mapped reads. Non-ribosomal/tRNA reads were then mapped using Tophat using the mm9 genome and mouse genome annotation file (GTF) from Illumina’s iGenomes page. Cufflinks/Cuffcompare was then used to generate a tracking file to compare transcript abundance (FPKM values) across all samples.

Baseline transcript abundance was measured in biological triplicate (0 min controls) and each successive timepoint was measured in a single experiment. Genes were considered upregulated if they were induced at least 5-fold in at least two consecutive timepoints relative to their baseline abundance.

#### Lentivirus production and transduction

Lentivirus was produced as per the protocol described in Toettcher et. al., 2013 . Briefly, Lenti-X 293T cells were plated in a 6-well plate at 70% confluency and co-transfected with the appropriate pHR expression plasmid and lentiviral packaging plasmids (pMD2.G and p8.91 – gifts from the Trono lab) using Fugene HD transfection reagent. Viral supernatants were collected 2 days after transfection and passed through a 0.45 mm filter.

NIH3T3 cells to be infected with lentivirus were plated in a 6 well dish at 20–40% confluency. After adherence to the plate, 10–100 μl of filtered virus were added to the cells. 24 hours post-infection, viral media was replaced with normal growth media and cells were imaged at least 48 h after infection to allow time for integration and expression.

#### Generation of clonal chassis cell line

First, wild-type NIH 3T3 cells were co-transfected with a plasmid bearing the Super PiggyBac transposase and a second plasmid, pUC piggyBac, containing the optogenetic system components- phyB , bfp-erk , iRFP-PIF-SOScat – as well as a puromycin resistance gene for selection and construct maintenance. Fragments encoding key domains were amplified from plasmids using PCR and ligated into pHR lentiviral backbones, PiggyBAC transposase vectors, or CRISPR-compatible vectors using Gibson assembly (New England Biolabs, Ipswitch MA).

After undergoing one week of selection in puromycin these cells were sorted once for high bfp-erk expression. Following the transposed cell population was then infected with lentivirus bearing the mcp-mCherry and h2b-diRFP genes. This twice-modified population was then sorted for single-cell clones using fluorescence activated cell sorting (FACS) gating for single cells that expressed both high levels of bfp expression as well as intermediate levels of mCherry expression- with each gated channel representing one of the two separate genomic integration events. Clones were grown in cell culture treated 96 well plates in a 1:1 ratio of DMEM + 10% FBS and NIH 3T3 conditioned media. After 2 weeks clones were evaluated for light-dependent translocation of iRFP-PIF to the membrane as well as light-dependent nuclear translocation of BFP-Erk. Upon passing both of these tests cells were expanded, aliquoted, and frozen down in liquid nitrogen for future experimentation and CRISPR tag integration.

#### CRISPR integration and isolation of native loci tagged IEGs

For each IEG to be tagged a plasmid was constructed with 2 kb of upstream genomic homology and downstream genomic homology, as predicted by the mm9 mouse genome assembly, flanking, in-frame, the codons for msfYFP followed by a stop codon and 24x repeats of the MS2 RNA aptamer. DNA strands with genomic homology were isolated using PCR, using PrimeSTAR GXL polymerase from Clonetech, with genomic DNA templates isolated by Epicentre QuickExtract DNA extraction solution following the manufacturers’ guidelines. Plasmids were transformed into One Shot Stbl3 chemically competent E. coli to avoid loss through recombination of the MS2 repeats. Genomic targeting was done using the pX330 plasmid expressing Cas9 nuclease as well as a unique gRNA for each tagged IEG. gRNAs were inserted into this plasmid using BbsI digestion as has been previously reported ( Xue et al., 2014 ). Candidate gRNAs were first selected for proximity to the stop-codon of the candidate IEG. Only gRNAs that would result in a double-stranded cut >30 bp away from the stop codon were considered. Next gRNAs were filtered for their off-target activity using the Zhang Lab’s gRNA design tool ( http://crispr.mit.edu/ ). Finally gRNAs were eliminated if, upon cutting and directing homologous recombination of the msfYFP-MS2 tag, the entire gRNA-binding, genomic site remained intact. For gRNAs that did not already begin with a guanine nucleotide one was added. Single-stranded gRNAs with 20 bp overhangs were synthesized by Integrated DNA Technologies, annealed, and inserted into BbsI-digested pX330 plasmid using Gibson assembly. All plasmids were verified by restriction enzyme digest followed by insert sequencing.

The chassis cell-line or other NIH 3T3 derived line was plated to a low to intermediate confluency (20%–40%) in six-well dishes and 2.5 μg of both purified plasmids, pX330 and homology bearing, were co-transfected using Lipofectamine LTX & Plus reagent by Life Technologies using Opti-MEM as the vehicle according to the manufacturer’s guidelines. Media was replaced with fresh DMEM + 10% FBS after 24 hrs. Cells were checked for msfYFP fluorescence by confocal fluorescence microscopy 3 days after transfection and then bulk-sorted for msfYFP expression using FACs.

#### Cell preparation prior to imaging

For all imaging experiments cells were plated on 96-well, black-walled, 0.17 mm high performance glass bottom plates from In Vitro Scientific that had been pretreated with 10 μg/ml fibronectin in phosphate buffer saline (PBS). Cells were allowed to adhere overnight in DMEM + 10% FBS. To activate the Phy-PIF optogenetic system 10 μM phycocyanobillin in DMSO was added to cultures for 1 hour. Cells were maintained under continuous 750 nm deactivating light supplied by custom designed LED-bearing circuit boards. Four hours prior to the experiment DMEM + 10% FBS was exchanged by washing cells twice in DMEM + 1 mg/ml Bovine Serum Albumin (BSA). Media exchanges were done in the dark using Energizer Vision HD headlamps modified with 750 nm LEDs. Just prior to imaging 50 μl of mineral oil was added to the top of each well to stop evaporation.

#### Imaging

Cells were maintained at 37°C with 5% CO2 for the duration of an imaging experiment. Confocal microscopy was performed on a Nikon Eclipse Ti microscope with a Prior linear motorized stage, a Yokogawa CSU-X1 spinning disk, an Agilent laser line module containing 405, 488, 561 and 650 nm lasers, and an iXon DU897 EMCCD camera.

#### Optogenetic stimulation hardware

For microscopy experiments both 650 nm red and 750 nm infrared light was delivered using two X-Cite XLED1 light sources. XLED1s were individually coupled to their own Polygon400 Mightex Systems digital micromirror device to control the temporal dynamics of light inputs. For all other experiments light inputs were delivered through custom 36-LED printed circuit boards with all LEDs wired to a single power source.

#### Quantification of transcriptional foci

Transcriptional bursts were quantified using a semi-automated procedure. First bursting cells were imaged by taking a 7-layered Z-stack spanning 4 μm (0.8 μm between z-slices), which was centered on the medial Z-plan of the nuclei of interest. The maximum projection in the Z dimension was then computed to bring all imaged bursts into the same plane. Positional information about the location of each burst over time was then annotated by hand using the ImageJ ‘measure’ tool. Hand tracking was necessary to exclude the quantification of burst-like debris floating in the imaging field that could be confused as bursts. From there we developed a Matlab script that (a) identifies a burst region in the maximum intensity projected time series, (b) fits a 2-dimensional Gaussian to the identified region whose parameters were limited to exclude relatively large underlying fluctuations in background intensity, and (c) calculates the integrated area under the fit Gaussian as the burst intensity.

#### Drug treatment

All drug additions were done using 200 μl gel-loading tips. Drugs were pre-diluted to a 1:10 stock concentration in the current experimental media and added directly to cells on the microscope. Final drug concentrations were: Cycloheximide 100 μg/ml, Actinomycin D 100 μg/ml, PDGF 10 ng/ml and Doxorubicin 1 μM.

#### Immunofluorescence staining

Cells were first fixed with Cytofix from BD Biosciences according to manufacturers instructions and then permeablized with 100% ice-cold methanol. Samples were re-suspended in immunofluorescence buffer (PBS, 10% FBS, 2 mM EDTA) and blocked for 1 hour at room temperature. For staining phosphorylated Erk samples were incubated with anti-phospho-p44/42 MAPK (Erk1/2) (Thr202/Tyr204) rabbit mAb (Cell Signaling) #4370 was diluted 1:200 in immunofluorescence buffer at 4°C overnight. Cells were then washed 5 times in immunofluorescence buffer + 0.3% (V/V) Triton 100-X (IF-Triton) and incubated with anti-rabbit secondary for 1 hour at room temperature. Finally cells were washed 5 times with IF-Triton and imaged in the presence of 1 μg/ml DAPI.

#### Cell lysate collection/Western blots

Media was aspirated from cells grown in 6-well (9 cm 2 ) tissue culture treated dishes. Cells were immediately lysed in 120 μl ice-cold RPPA lysis buffer (1% Triton X-100, 50mM HEPES, pH 7.4, 150mM NaCl, 1.5mM MgCl2, 1mM EGTA, 100mM NaF, 10mM Na pyrophosphate, 1mM Na3VO4, 10% glycerol, freshly added protease and phosphatase inhibitors from Sigma-Aldrich Cat# 11836170001 and 04906837001, respectively). Cell lysates were collected in microfuge tubes and centrifuged at 13,000 rpm for 10 minutes at 4°C. Supernatants were collected and then mixed with 4x NuPAGE LDS sample buffer and heated at 95°C for 5 minutes. Samples were then loaded onto 4–12% Bis-Tris gels, transferred to nitrocellulose, probed with primary and secondary antibodies and imaged using a LiCor Odyssey CLx imaging system.

#### Mathematical model of Erk-to-transcription dynamic transmission

##### State variables

- E : Erk protein

E : Erk protein

- m : dusp mRNA

m : dusp mRNA

- p : DUSP protein

p : DUSP protein

- m i : target mRNA

m i : target mRNA

##### Inputs

u ( t ): pathway input (OptoSOS induced Ras activity), which we choose to take the values {0, 10} depending on whether light is OFF or ON, respectively.

It has been experimentally observed that ppErk pulses occur with a similar pulse width but variable time between pulses ( Albeck et al., 2013 ; Hiratsuka et al., 2015 ). Pulses in Erk activity can occur as frequently as once per 20 min ( Shankaran et al., 2009 ) or as rarely as one per 4 hours ( Aoki et al., 2013 ). We thus simulated Erk pulses on this experimentally measured timescale (e.g. 20 min pulses of input, repeating every 20 min to multiple hours).

##### Model equations

Our model comprises 4 equations:

##### Parameters

There are four basic parameters in our model. Two parameters ( K 1 and δ ) characterize our negative feedback loop, one representing the strength of Erk-induced DUSP transcription and the other representing the DUSP-induced dephosphorylation of Erk. One degradation rate ( γ ) characterizes the basic transition rates of Erk activation, mRNA production and protein accumulation. For simplicity these three transitions through the central dogma are assumed to occur on a similar timescale. This assumption is accurate within an order of magnitude, as we have measured the delays experimentally in ( Toettcher et al., 2013 ) and Figure 3D–E to be 10–30 min. Finally, we assume some cooperativity in the ability of nuclear ppErk to induce gene expression, and between DUSP expression and nuclear ppErk inhibition.

For all simulations in Figure 5 , the parameter values were chosen are as follows:

- K 1 = 0.05

K 1 = 0.05

- δ = 50

δ = 50

- γ =1

γ =1

- n = 2

n = 2

There are also two parameters per target gene that represent their activation by nuclear ppErk, and their degradation rate:

- K i = variable

K i = variable

- γ i = variable

γ i = variable

These do not affect Erk or DUSP dynamics (which are completely specified by inputs and the negative feedback loop above) but rather reflect potential gene-to-gene variations Erk sensitivity ( K i ) or rate of turnoff in the absence of input ( γ i ).

##### Simulating the model

Model simulations were conducted in Python 3 using the Anaconda 4.3 distribution from Continuum Analytics. Numerical simulations were conducted using the odeint function from the SciPy v0.18.1 scipy.integrate module, which is used as a wrapper for the USCD1227 LSODA ordinary differential equation solver for stiff or non-stiff systems.

All computational experiments can be found in the Supplementary iPython notebook (Methods S1) . After defining the nonhomogeneous, pulse-delivering, input function u ( t ) we defined a function, nfDeg, capturing our description of the model. Initial conditions, state0, were set to 0 and a typical pulse input sequence was simulated for 350 minute (modeled time) with 20-minute input pulses separated by 60 minute off periods. All state variables were then plotted using the matplotlib plotting library.

For band-pass input scan experiments the simulation time was increased to 10,000 minutes to avoid artifacts resulting from the averaging system outputs with different period lengths. This substantially increased simulation time and memory. The first 2 input periods for each stimulation were omitted from calculations of the average output to avoid the ‘first burst effects’ and better represent the model behavior as t → ∞ . For these computations the parameter corresponding to promoter affinity, K 2 i , was varied over two orders of magnitude, from 0.1 to 10.

For simulations where the negative feedback was removed the rate of creation of negative feedback protein Dusp was simply multiplied by 0. Band-pass experiments for these systems were run the same as those with negative feedback.

For degradation rate scans the parameter γ i was varied by five orders of magnitude, from 0.01 to 100.

### QUANTIFICATION AND STATISTICAL ANALYSIS

All quantification was performed using ImageJ or MATLAB and statistical analysis was performed using Matlab. Data are typically presented as mean ± SEM as specified in the figure legends.

### DATA AND SOFTWARE AVAILABILITY

The accession number for the raw and analyzed RNA-seq data reported in this paper is GEO: GSE 100816.

## Supplementary Material

Time-lapse imaging of OptoSOS-IEG cell lines expressing BFP-Erk, MCP-mCherry and the appropriate IEG-YFP fusion, showing the ability to visualize signaling, transcription and protein accumulation in single cells. Part 1 of the video shows OptoSOS-RhoB; part 2 shows OptoSOS-Fos. MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Cells were stimulated with deactivating 750 nm light for 18 min followed by activating 650 nm light for the remainder of the experiment. Images were acquired at 3 min intervals.

Time-lapse imaging of OptoSOS-IEG cell lines expressing BFP-Erk, MCP-mCherry and the appropriate IEG-YFP fusions for all 5 IEGs in this study. Part 1 of the video shows BFP-Erk translocation into the nucleus for all cell lines; part 2 of the video shows mCherry-MCP localization for all cell lines; part 3 shows IEG-YFP protein expression for all cell lines. MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Genes from left to right are Btg2, Dusp4, Fos, RhoB and Klf2. Cells were stimulated with deactivating 750 nm light for 18 min followed by activating 650 nm light for the remainder of the experiment. Images were acquired at 3 min intervals.

Time-lapse imaging of IEG-YFP fusion protein accumulation for combinatorial logic gate experiments. Cells were treated with doxorubin + PDGF (left), doxorubicin alone (middle), or PDGF (right panel). Part 1 shows OptoSOS-Btg2 cells, with images acquired every 6 min. Part 2 shows OptoSOS-Fos cells, with images acquired every 4 min. Part 3 shows OptoSOS-RhoB cells, with images acquired every 5 min.

Time-lapse imaging of OptoSOS-RhoB cells in the MCP-mCherry channel to visualize transcriptional induction. MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Cells were stimulated with light in the presence of DMSO carrier control (left) or cycloheximide (right). Images were acquired at 2 min intervals.

Time-lapse imaging of OptoSOS-RhoB derived cells expressing BFP-Erk2D319N (left panel) or BFP-Erk2 (right panel). MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Cells were stimulated with light in both cases. Images were acquired at 2 min intervals.

Time-lapse imaging of OptoSOS-RhoB cells in response to repeated 20 min pulses of activating 650 nm light separated by 30 min periods of inactivating 750 nm light. Images show BFP-Erk (left panel), MCP-mCherry (middle panel), and RhoB-YFP (right panel). MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Images were acquired at 2 min intervals.

## Highlights.

- OptoSOS-IEG cells couple precise Ras control to live-cell mRNA/protein reporters

OptoSOS-IEG cells couple precise Ras control to live-cell mRNA/protein reporters

- Negative feedback on Erk converts a sustained input to a pulse of transcription

Negative feedback on Erk converts a sustained input to a pulse of transcription

- Immediate early genes (IEGs) act as band-pass filters of dynamic input stimuli

Immediate early genes (IEGs) act as band-pass filters of dynamic input stimuli

- IEG protein accumulation is gated by combinations of upstream pathways

IEG protein accumulation is gated by combinations of upstream pathways

## Acknowledgments

We thank all members of the Toettcher lab for helpful comments. This work was supported by NIH grant DP2EB024247 (to J.E.T.), an Innovation Award from the New Jersey Health Foundation (to M.Z.W.), and the Howard Hughes Medical Institute and NIH Grant P50GM081879 (to W.A.L.). We also thank Dr. Gary Laevsky and the Princeton Molecular Biology Microscopy Core for microscopy support, Dr. Christina DeCoste and the Princeton Molecular Biology Flow Cytometry Resource Center for cell sorting, and the UCSF Center for Advanced Technology for sequencing support.

## Footnotes

Author contributions

Conceptualization: M.Z.W. and J.E.T.; Methodology: M.Z.W. and J.E.T.; Investigation: M.Z.W., P.T.R., and J.E.T.; Writing – original draft: M.Z.W. and J.E.T.; Writing – Review & Editing: M.Z.W., P.T.R., and J.E.T.; Funding Acquisition: W.A.L. and J.E.T.; Resources: W.A.L. and J.E.T.; Supervision: J.E.T.

Publisher's Disclaimer: This is a PDF file of an unedited manuscript that has been accepted for publication. As a service to our customers we are providing this early version of the manuscript. The manuscript will undergo copyediting, typesetting, and review of the resulting proof before it is published in its final citable form. Please note that during the production process errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

## References

- Albeck JG, Mills GB, Brugge JS. Frequency-modulated pulses of ERK activity transmit quantitative proliferation signals. Mol Cell. 2013;49:249–261. doi: 10.1016/j.molcel.2012.11.002. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Amit I, Citri A, Shay T, Lu Y, Katz M, Zhang F, Tarcic G, Siwak D, Lahad J, Jacob-Hirsch J, et al.  A module of negative feedback regulators defines growth factor signaling. Nature Genet. 2007;39:503–512. doi: 10.1038/ng1987. [ DOI ] [ PubMed ] [ Google Scholar ]

- Aoki K, Kumagai Y, Sakurai A, Komatsu N, Fujita Y, Shionyu C, Matsuda M. Stochastic ERK activation induced by noise and cell-to-cell propagation regulates cell density-dependent proliferation. Mol Cell. 2013;52:529–540. doi: 10.1016/j.molcel.2013.09.015. [ DOI ] [ PubMed ] [ Google Scholar ]

- Balko JM, Schwarz LJ, Bhola NE, Kurupi R, Owens P, Miller TW, Gomez H, Cook RS, Arteaga CL. Activation of MAPK pathways due to DUSP4 loss promotes cancer stem cell-like phenotypes in basal-like breast cancer. Cancer Res. 2013;73:6346–6358. doi: 10.1158/0008-5472.CAN-13-1385. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Battich N, Stoeger T, Pelkmans L. Control of Transcript Variability in Single Mammalian Cells. Cell. 2015;163:1596–1610. doi: 10.1016/j.cell.2015.11.018. [ DOI ] [ PubMed ] [ Google Scholar ]

- Bishop JM, Capobianco AJ, Doyle HJ, Finney RE, McMahon M, Robbins SM, Samuels ML, Vetter M. Proto-oncogenes and plasticity in cell signaling. Cold Spring Harb Symp Quant Biol. 1994;59:165–171. doi: 10.1101/sqb.1994.059.01.020. [ DOI ] [ PubMed ] [ Google Scholar ]

- Brunner D, Oellers N, Szabad J, Biggs WH, 3rd, Zipursky SL, Hafen E. A gain-of-function mutation in Drosophila MAP kinase activates multiple receptor tyrosine kinase signaling pathways. Cell. 1994;76:875–888. doi: 10.1016/0092-8674(94)90362-x. [ DOI ] [ PubMed ] [ Google Scholar ]

- Caunt CJ, Armstrong SP, Rivers CA, Norman MR, McArdle CA. Spatiotemporal regulation of ERK2 by dual specificity phosphatases. J Biol Chem. 2008;283:26612–26623. doi: 10.1074/jbc.M801500200. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Darzacq X, Yao J, Larson DR, Causse SZ, Bosanac L, de Turris V, Ruda VM, Lionnet T, Zenklusen D, Guglielmi B, et al.  Imaging transcription in living cells. Annu Rev Biophys. 2009;38:173–196. doi: 10.1146/annurev.biophys.050708.133728. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Garcia HG, Tikhonov M, Lin A, Gregor T. Quantitative imaging of transcription in living Drosophila embryos links polymerase activity to patterning. Curr Biol. 2013;23:2140–2145. doi: 10.1016/j.cub.2013.08.054. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Giardine B, Riemer C, Hardison RC, Burhans R, Elnitski L, Shah P, Zhang Y, Blankenberg D, Albert I, Taylor J, et al.  Galaxy: a platform for interactive large-scale genome analysis. Genome Res. 2005;15:1451–1455. doi: 10.1101/gr.4086505. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Gordley RM, Williams RE, Bashor CJ, Toettcher JE, Yan S, Lim WA. Engineering dynamical control of cell fate switching using synthetic phospho-regulons. Proc Natl Acad Sci. 2016;113:13528–13533. doi: 10.1073/pnas.1610973113. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Grimm O, Sanchez Zini V, Kim Y, Casanova J, Shvartsman SY, Wieschaus E. Torso RTK controls Capicua degradation by changing its subcellular localization. Development. 2012;139:3962–3968. doi: 10.1242/dev.084327. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Guzowski JF, McNaughton BL, Barnes CA, Worley PF. Environment-specific expression of the immediate-early gene Arc in hippocampal neuronal ensembles. Nat Neurosci. 1999;2:1120–1124. doi: 10.1038/16046. [ DOI ] [ PubMed ] [ Google Scholar ]

- Hannanta-Anan P, Chow BY. Optogenetic Control of Calcium Oscillation Waveform Defines NFAT as an Integrator of Calcium Load. Cell Systems. 2016;2:283–288. doi: 10.1016/j.cels.2016.03.010. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hiratsuka T, Fujita Y, Naoki H, Aoki K, Kamioka Y, Matsuda M. Intercellular propagation of extracellular signal-regulated kinase activation revealed by in vivo imaging of mouse skin. eLife. 2015;4:e05178. doi: 10.7554/eLife.05178. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hoeller O, Gong D, Weiner OD. How to understand and outwit adaptation. Dev Cell. 2014;28:607–616. doi: 10.1016/j.devcel.2014.03.009. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Johnson HE, Goyal Y, Pannucci NL, Schupbach T, Shvartsman SY, Toettcher JE. The Spatiotemporal Limits of Developmental Erk Signaling. Dev Cell. 2017;40:185–192. doi: 10.1016/j.devcel.2016.12.002. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Klinghoffer RA, Hamilton TG, Hoch R, Soriano P. An allelic series at the PDGFalphaR locus indicates unequal contributions of distinct signaling pathways during development. Dev Cell. 2002;2:103–113. doi: 10.1016/s1534-5807(01)00103-4. [ DOI ] [ PubMed ] [ Google Scholar ]

- Kumagai Y, Naoki H, Nakasyo E, Kamioka Y, Kiyokawa E, Matsuda M. Heterogeneity in ERK activity as visualized by in vivo FRET imaging of mammary tumor cells developed in MMTV-Neu mice. Oncogene. 2015;34:1051–1057. doi: 10.1038/onc.2014.28. [ DOI ] [ PubMed ] [ Google Scholar ]

- Larson DR, Zenklusen D, Wu B, Chao JA, Singer RH. Real-time observation of transcription initiation and elongation on an endogenous yeast gene. Science. 2011;332:475–478. doi: 10.1126/science.1202142. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ma W, Trusina A, El-Samad H, Lim WA, Tang C. Defining network topologies that can achieve biochemical adaptation. Cell. 2009;138:760–773. doi: 10.1016/j.cell.2009.06.013. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mangan S, Alon U. Structure and function of the feed-forward loop network motif. Proc Natl Acad Sci. 2003;100:11980–11985. doi: 10.1073/pnas.2133841100. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Marshall CJ. Specificity of receptor tyrosine kinase signaling: transient versus sustained extracellular signal-regulated kinase activation. Cell. 1995;80:179–185. doi: 10.1016/0092-8674(95)90401-8. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mauxion F, Faux C, Seraphin B. The BTG2 protein is a general activator of mRNA deadenylation. EMBO J. 2008;27:1039–1048. doi: 10.1038/emboj.2008.43. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Miller AD, Curran T, Verma IM. c-fos protein can induce cellular transformation: a novel mechanism of activation of a cellular oncogene. Cell. 1984;36:51–60. doi: 10.1016/0092-8674(84)90073-4. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mitchell A, Wei P, Lim WA. Oscillatory stress stimulation uncovers an Achilles’ heel of the yeast MAPK signaling network. Science. 2015;350:1379–1383. doi: 10.1126/science.aab0892. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mori S, Heldin CH, Claesson-Welsh L. Ligand-induced polyubiquitination of the platelet-derived growth factor beta-receptor. J Biol Chem. 1992;267:6429–6434. [ PubMed ] [ Google Scholar ]

- Murphy LO, Smith S, Chen RH, Fingar DC, Blenis J. Molecular interpretation of ERK signal duration by immediate early gene products. Nat Cell Biol. 2002;4:556–564. doi: 10.1038/ncb822. [ DOI ] [ PubMed ] [ Google Scholar ]

- Pedelacq JD, Cabantous S, Tran T, Terwilliger TC, Waldo GS. Engineering and characterization of a superfolder green fluorescent protein. Nat Biotechnol. 2006;24:79–88. doi: 10.1038/nbt1172. [ DOI ] [ PubMed ] [ Google Scholar ]

- Porter JR, Fisher BE, Batchelor E. p53 Pulses Diversify Target Gene Expression Dynamics in an mRNA Half-Life-Dependent Manner and Delineate Co-regulated Target Gene Subnetworks. Cell Systems. 2016;2:272–282. doi: 10.1016/j.cels.2016.03.006. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Purvis JE, Lahav G. Encoding and decoding cellular information through signaling dynamics. Cell. 2013;152:945–956. doi: 10.1016/j.cell.2013.02.005. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Regot S, Hughey JJ, Bajar BT, Carrasco S, Covert MW. High-sensitivity measurements of multiple kinase activities in live single cells. Cell. 2014;157:1724–1734. doi: 10.1016/j.cell.2014.04.039. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rushworth LK, Kidger AM, Delavaine L, Stewart G, van Schelven S, Davidson J, Bryant CJ, Caddye E, East P, Caunt CJ, et al.  Dual-specificity phosphatase 5 regulates nuclear ERK activity and suppresses skin cancer by inhibiting mutant Harvey-Ras (HRasQ61L)-driven SerpinB2 expression. Proc Natl Acad Sci. 2014;111:18267–18272. doi: 10.1073/pnas.1420159112. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ryu H, Chung M, Dobrzynski M, Fey D, Blum Y, Sik Lee S, Peter M, Kholodenko BN, Li Jeon N, Pertz O. Frequency modulation of ERK activation dynamics rewires cell fate. Mol Syst Biol. 2016;12:866. doi: 10.15252/msb.20166982. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Senecal A, Munsky B, Proux F, Ly N, Braye FE, Zimmer C, Mueller F, Darzacq X. Transcription factors modulate c-Fos transcriptional bursts. Cell Reports. 2014;8:75–83. doi: 10.1016/j.celrep.2014.05.053. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Shankaran H, Ippolito DL, Chrisler WB, Resat H, Bollinger N, Opresko LK, Wiley HS. Rapid and sustained nuclear-cytoplasmic ERK oscillations induced by epidermal growth factor. Mol Syst Biol. 2009;5:332. doi: 10.1038/msb.2009.90. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Stewart-Ornstein J, Lahav G. Dynamics of CDKN1A in Single Cells Defined by an Endogenous Fluorescent Tagging Toolkit. Cell Reports. 2016;14:1800–1811. doi: 10.1016/j.celrep.2016.01.045. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Toettcher JE, Gong D, Lim WA, Weiner OD. Light-based feedback for controlling intracellular signaling dynamics. Nature Methods. 2011;8:837–839. doi: 10.1038/nmeth.1700. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Toettcher JE, Weiner OD, Lim WA. Using optogenetics to interrogate the dynamic control of signal transmission by the Ras/Erk module. Cell. 2013;155:1422–1434. doi: 10.1016/j.cell.2013.11.004. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Tullai JW, Schaffer ME, Mullenbrock S, Sholder G, Kasif S, Cooper GM. Immediate-early and delayed primary response genes are distinct in function and genomic architecture. J Biol Chem. 2007;282:23981–23995. doi: 10.1074/jbc.M702044200. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Xue W, Chen S, Yin H, Tammela T, Papagiannakopoulos T, Joshi NS, Cai W, Yang G, Bronson R, Crowley DG, et al.  CRISPR-mediated direct mutation of cancer genes in the mouse liver. Nature. 2014;514:380–384. doi: 10.1038/nature13589. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Wu B, Eliscovich C, Yoon YJ, Singer RH. Translation dynamics of single mRNAs in live cells and neurons. Science. 2016;352:1430–1435. doi: 10.1126/science.aaf1084. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zwang Y, Sas-Chen A, Drier Y, Shay T, Avraham R, Lauriola M, Shema E, Lidor-Nili E, Jacob-Hirsch J, Amariglio N, et al.  Two phases of mitogenic signaling unveil roles for p53 and EGR1 in elimination of inconsistent growth signals. Mol Cell. 2011;42:524–535. doi: 10.1016/j.molcel.2011.04.017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials

Time-lapse imaging of OptoSOS-IEG cell lines expressing BFP-Erk, MCP-mCherry and the appropriate IEG-YFP fusion, showing the ability to visualize signaling, transcription and protein accumulation in single cells. Part 1 of the video shows OptoSOS-RhoB; part 2 shows OptoSOS-Fos. MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Cells were stimulated with deactivating 750 nm light for 18 min followed by activating 650 nm light for the remainder of the experiment. Images were acquired at 3 min intervals.

Time-lapse imaging of OptoSOS-IEG cell lines expressing BFP-Erk, MCP-mCherry and the appropriate IEG-YFP fusions for all 5 IEGs in this study. Part 1 of the video shows BFP-Erk translocation into the nucleus for all cell lines; part 2 of the video shows mCherry-MCP localization for all cell lines; part 3 shows IEG-YFP protein expression for all cell lines. MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Genes from left to right are Btg2, Dusp4, Fos, RhoB and Klf2. Cells were stimulated with deactivating 750 nm light for 18 min followed by activating 650 nm light for the remainder of the experiment. Images were acquired at 3 min intervals.

Time-lapse imaging of IEG-YFP fusion protein accumulation for combinatorial logic gate experiments. Cells were treated with doxorubin + PDGF (left), doxorubicin alone (middle), or PDGF (right panel). Part 1 shows OptoSOS-Btg2 cells, with images acquired every 6 min. Part 2 shows OptoSOS-Fos cells, with images acquired every 4 min. Part 3 shows OptoSOS-RhoB cells, with images acquired every 5 min.

Time-lapse imaging of OptoSOS-RhoB cells in the MCP-mCherry channel to visualize transcriptional induction. MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Cells were stimulated with light in the presence of DMSO carrier control (left) or cycloheximide (right). Images were acquired at 2 min intervals.

Time-lapse imaging of OptoSOS-RhoB derived cells expressing BFP-Erk2D319N (left panel) or BFP-Erk2 (right panel). MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Cells were stimulated with light in both cases. Images were acquired at 2 min intervals.

Time-lapse imaging of OptoSOS-RhoB cells in response to repeated 20 min pulses of activating 650 nm light separated by 30 min periods of inactivating 750 nm light. Images show BFP-Erk (left panel), MCP-mCherry (middle panel), and RhoB-YFP (right panel). MCP-mCherry images were collected at 7 z-stacks and processed by maximum intensity projection. Images were acquired at 2 min intervals.