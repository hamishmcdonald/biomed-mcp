# Real-time imaging of translation on single mRNA transcripts in live cells

### Chong Wang

### Boran Han

### Ruobo Zhou

### Xiaowei Zhuang

- Author information

- Copyright and License information

Correspondence to: zhuang@chemistry.harvard.edu

## SUMMARY

Translation is under tight spatial and temporal controls to ensure protein production in the right time and place in cells. Methods that allow real-time, high-resolution visualization of translation in live cells are essential for understanding the spatiotemporal dynamics of translation regulation. Based on multivalent fluorescence amplification of the nascent polypeptide signal, we develop a method to image translation on individual mRNA molecules in real time in live cells, allowing direct visualization of translation events at the translation sites. Using this approach, we monitor transient changes of translation dynamics in responses to environmental stresses, capture distinct mobilities of individual polysomes in different subcellular compartments, and detect 3’UTR-dependent local translation and active transport of polysomes in dendrites of primary neurons.

## Graphical Abstract

## INTRODUCTION

Translation enables flow of the genetic information carried by mRNAs into functional proteins. In eukaryotes, translation is under both global and gene-specific regulation by a complex network of factors, including cis elements encoded in mRNAs, post-transcriptional modifications of mRNAs, kinases and other signaling molecules that are regulated by environmental stimuli as well as cellular metabolic states, RNA-binding proteins, and non-coding RNAs ( Dever, 2002 ; Gebauer and Hentze, 2004 ; Holcik and Sonenberg, 2005 ; Liu and Pan, 2016 ; Ma and Blenis, 2009 ; Spriggs et al., 2010 ). This regulation network is used by cells to fine tune protein production without additional mRNA synthesis or degradation, allowing cells to make fast and reversible responses towards acute changes in the environment or cell states. In addition, in polarized cells such as neurons, translation is also subjected to spatial regulation, in which the translation of specific mRNAs only happen when the mRNAs are localized to their destination or receive signals from local stimuli ( Besse and Ephrussi, 2008 ; Buxbaum et al., 2015 ; Holt and Schuman, 2013 ). Such localized translation can both save the time and energy used for delivering protein products and reduce the risk of mis-targeting. Translation regulation is thus an essential part of gene expression regulation program, and mis-regulation of translation is implicated in human diseases such as autism, neural degeneration and cancers ( Jung et al., 2014 ; Silvera et al., 2010 ). Knowledge about the spatiotemporal regulation of translation is therefore critical for understanding of basic cellular behaviors as well as diseases.

A variety of methods have been used to study translation regulation. For example, translation activity can be measured by metabolic labeling of all newly synthesized polypeptide with radioactive or fluorescence probes ( Dieterich et al., 2010 ; Starck et al., 2004 ), or by encoding fluorescent proteins in the transcript of interest, which allows the measurement of the translation of specific genes in a spatially resolved manner in live cells ( Aakalu et al., 2001 ; Leung et al., 2006 ; Yu et al., 2006 ). To interrogate gene-specific translation activity at the whole-genome scale, polysome profiling ( Arava et al., 2003 ) and ribosome profiling ( Brar and Weissman, 2015 ; Ingolia, 2014 ; Ingolia et al., 2009 ) methods have been developed. In particular, the recent development of ribosome profiling has allowed analysis of ribosome footprints on mRNAs with sub-codon resolution at the transcriptome scale, enabling systems-level quantitative interrogation of translation activity, accurate open reading frame identification, and monitoring of translation at some specific subcellular compartments such as the endoplasmic reticulum (ER) and mitochondria ( Brar and Weissman, 2015 ; Ingolia, 2014 ; Ingolia et al., 2009 ; Li et al., 2012 ). Notwithstanding the success of these previous methods, a method that can follow transient dynamics of translation activity on individual mRNA molecules in real-time in live cells and preserve accurate spatial information of translation sites is still desired for a better understanding of the spatiotemporal regulation of translation.

Indeed, single-molecule studies have already provided exciting insights into translation mechanisms in vitro ( Blanchard, 2009 ; Bustamante et al., 2011 ; Petrov et al., 2012 ; Tinoco and Gonzalez, 2011 ); likewise, we expect studies of translation at the single-transcript level in vivo to substantially advance our understandings of translation regulation inside the cell. However, in vivo detection of translation on individual mRNA molecules remains challenging. Labeling of newly synthesized proteins with biarsenical dyes ( Gaietta et al., 2002 ; Griffin et al., 1998 ) has allowed the detection of single translation sites in live cells ( Rodriguez et al., 2006 ), nonetheless, the inclusion of a washing step to remove dye molecules from the solution and enable single-polysome detection makes continuous monitoring of translation in real time challenging. Recently, an elegant method has been developed to study the initiation of protein synthesis on single mRNA transcripts based on the displacement of RNA binding proteins by translating ribosomes ( Halstead et al., 2015 ). Colocalization of mRNA and ribosome signals has also been used to infer individual mRNA molecules that are potentially undergoing translation ( Katz et al., 2016 ). However, a method that allows continuous, real-time imaging of translation activity on individual mRNAs is still in demand.

In this work, we developed an imaging method to directly monitor the translation activity on individual mRNA molecules in real time in live cells. This method, based on the recently developed SunTag system ( Tanenbaum et al., 2014 ), detects the nascent polypeptide by the binding of fluorescent single-chain variable fragment (scFv) antibody to a tandem array of cognate peptides. By using pre-formed fluorophores, which avoids a delayed readout of translation activity caused by the maturation time of fluorescent proteins, this method allows translation events to be visualized directly at the translation sites. We applied this method to different systems to demonstrate various aspects of its capabilities. First, to test the ability of our approach to capture dynamics of translation regulation in real time, we studied translational responses to environmental stresses, and captured an interesting pulse-like up-regulation of translation for transcripts harboring ATF4 upstream open reading frames (uORFs). Next, we demonstrate the capability of this method to resolve spatial dynamics of individual polysomes by studying the mobilities of polysomes in different subcellular compartments. Finally, we test whether our system can be applied to study local translation in complex polarized cells using primary neurons, and directly captured 3’ untranslated region (3’UTR)-dependent local translation in dendrites and observed active transport of mRNA molecules after they already started translation and entered the polysome state.

## RESULTS

### Visualizing translation on single mRNA molecules

The SunTag system enables the detection of single protein molecules with high signal-to-noise ratio in live cells using multivalent fluorescence amplification ( Tanenbaum et al., 2014 ). Here, we modified this system to fluorescently amplify nascent polypeptide signals for the purpose of detecting translation activity on single mRNA transcripts. To this end, we encoded a tandem array (24 copies) of short V4 peptides ( Tanenbaum et al., 2014 ) in a reporter mRNA transcript, and expressed this construct in HeLa cells stably expressing a GFP-labeled scFv that can specifically bind to the cognate V4 peptide ( Figure 1A ). During translation, we anticipate that the nascent polypeptides will each bind multiple copies of pre-formed scFv-GFP and become readily detectable. This method thus avoids the time delay caused by the additional time required for GFP maturation, during which the protein product could diffuse away from the translation site. In addition, we fused an ornithine decarboxylase (ODC) to the C terminus of the V4 peptide array ( Figure 1A ). ODC is one of the most short-lived proteins, which can facilitate fast degradation of the V4 peptide array after translation is completed, potentially reducing the sequestration of scFv-GFP by the translation products and allowing the detection of translation at a relatively high expression level. Consistent with this anticipation, we found that detection of a large number of translation sites became more difficult if ODC was replaced with a stable protein. Finally, for the detection of mRNA molecules independent of translation, we also placed a tandem array (24 copies) of PP7 hairpins after the stop codon such that the mRNA can bind tdTomato-labeled PP7-coat proteins (tdPCP) ( Figure 1A ) ( Wu et al., 2012 ). The tdTomato-tdPCP used in this work carried a nuclear localization signal such that unbound tdTomato-tdPCP molecules were mostly localized to the cell nucleus to reduce background ( Wu et al., 2012 ).

#### Figure 1. Visualization of translation on individual mRNA molecules in live HeLa cells.

(A) Top: An mRNA construct map used for the detection of translation in live cells. Bottom: Scheme showing translation on an mRNA transcript (black) by multiple ribosomes (yellow). The tandem array of V4 peptides in the translation product are shown in orange, scFv-GFP molecules are shown in green, and tdPCP-tdTomato molecules are shown in magenta. Binding of scFv-GFP to the V4 peptide array allows detection of translation and binding of tdPCP-tdtomato to the PP7 hairpin array at the 3’UTR of the mRNA allows the detection of the mRNA.

(B) Image of individual translation complexes (polysomes) labeled by GFP (left), image of individual mRNA molecules labeled by tdTomato (middle) and their overlay (right). Scale Bars: 5 μm. Insets: Enlarged view of the boxed region. Some mRNA (tdTomato) foci do not have colocalizing GFP signal because not all mRNA molecules are simultaneously translated.

See also Figure S1

Successful visualization of the translation sites requires that they are distinguishable from the protein products released after translation. Since an mRNA molecule binds multiple ribosomes simultaneously to form a large polysome complex, which moves much more slowly than the freely diffusing protein products, individual translating polysomes were readily detectable as bright GFP foci in the cytoplasm whereas the rapidly diffusing protein products formed a diffusive fluorescence background at our detection frame rate of 10 Hz ( Figure 1B ). As a validation, these GFP foci indeed co-localized with tdPCP-tdTomato signals associated with the mRNA ( Figure 1B ). As controls, when we deleted the PP7 array from the construct, we observed fluorescence foci only in the GFP channel but not in the tdTomato channel ( Figure S1A ); when we deleted the V4 array from the construct, we observed fluorescence foci only in the tdTomato channel but not in the GFP channel ( Figure S1B ).

For the full reporter construct containing both V4 and PP7, the distribution of the signals detected from individual foci in the tdTomato channel showed primarily a single peak corresponding to a signal that is equivalent to ~16 purified tdTomato molecules ( Figure S1C ), which is consistent with the notion that most of the observed foci correspond to single mRNA molecules because the binding efficiency of tdPCP to the PP7 hairpin has been previously shown to be close to 100% ( Wu et al., 2012 ). We note that, in addition to the primary peak, the distribution also showed a longer tail with a small fraction of foci exhibiting signals apparently greater than that of ~24 tdTomato molecules ( Figure S1C ), which may represent clusters or aggregates of more than one mRNA molecules. In addition, we also determined the distribution of the signals of the detected foci in the GFP channel and compared these signals with the signal expected from a single V4 peptide array to estimate how many ribosomes reside in individual translation foci ( Figure S1D , see caption of this Figure for the detailed method). Results of this comparison gave an estimate of ~12 ribosomes per mRNA molecule on average. This number corresponds to an average inter-ribosome distance of ~260 nucleotides on our transcript construct, which is consistent with previously measured values at a transcriptome scale in human cells ( Hendrickson et al., 2009 ), although we note that such value should vary between different transcripts.

### Imaging changes in translation activity caused by translation inhibitors

To further confirm that the observed GFP foci were indeed translation sites, we used translation inhibitors to probe the dynamics of these spots. We first studied the effect of two inhibitors for translation elongation, puromycin (Puro) and cycloheximide (CHX). Mimicking tRNA, Puro binds to the ribosome A site and receives the elongating nascent polypeptide chain from the P site tRNA. Upon Puro treatment, the GFP foci rapidly disappeared ( Figure 2A, B , Figure S2B , Movie S1 ) due to the release of the nascent polypeptides after being transferred to Puro. As expected, the rate with which the GFP foci disappeared (k obs ) depended on the concentration of Puro ( Figure 2C , red). CHX, on the other hand, binds to the ribosome E site, preventing the releasing of E site tRNA for subsequent ribosomal translocation ( Schneider-Poetsch et al., 2010 ), which stalls ribosomes on mRNA and should lead to the stabilization of the GFP foci signal. Consistent with this expectation, after addition of CHX, the signals observed from the GFP foci did not change substantially over time: in 100 sec of continuous illumination (1000 frames and 0.1 s per frame), the signal changed by no more than ~10–20% under this condition ( Figure 2B ). This result also provides a control to show that the changes induced by Puro treatment, or Puro plus CHX treatment (shown later) were not substantially affected by photobleaching. Next, we used Puro to probe CHX inhibition because the activity of Puro depends on tRNA translocation to expose the A site for Puro binding, while CHX binding will trap the ribosome in a pretranslocation state with an occupied A site. Indeed, consistent with previous in vitro studies of the CHX effect ( Colombo et al., 1965 ), we observed a slowdown of the Puro-induced GFP foci disappearance due to CHX in a CHX concentration dependent manner ( Figure 2B, C ).

#### Figure 2. Probing translation sites with translation inhibitors.

(A) Images of translation foci in the same field of view before and after treatment of 275 μM puromycin (Puro) at 37 °C. Insets show the zoom-in of the boxed region. Scale Bars: 5 μm. The full time course is shown in Movie S1 .

(B) Time courses of the normalized total intensities of the GFP foci in individual cells under different drug treatments. Thin black line: upon 275 μM Puro treatment. Thick black line: upon 200 μM Cycloheximide (CHX) treatment. Medium black line: upon 275 μM Puro treatment in the presence of 50 μM CHX. The curves are normalized to the average of the first 5 data points. Puro was added at the time indicated by the dashed line. The translation signal shows a decay after the Puro or Puro + CHX treatment. A single-exponential fit of the decay region for Puro treatment (red line) and for Puro + CHX treatment (purple line) gives the observed rate constant (k obs ) of the foci disappearance after drug treatment.

(C) Plot of k obs vs. [Puro] under conditions of Puro treatment only (red) or Puro treatment in the presence of three different concentrations of CHX (purple, green and blue). Error bars are S.E.M. (n = 5–10 cells for each condition, in each cell the number of polysomes before drug treatment is 30 -100)

See also Figures S2 , S3 and Movie S1 .

We next investigated the effect of a translation inhibitor, homoharringtonine (Homo). Homo inhibits elongation during initial rounds of peptide bond formation, effectively stalling the ribosomes that have just completed the initiation phase and are in the very early elongation phase, whereas the ribosomes that have already entered active elongation phase are not affected by this drug and hence can complete translation and run off the mRNA ( Fresno et al., 1977 ). After the application of Homo, we observed a gradual decay of signals from the GFP foci, reflecting runoff of the ribosomes from the mRNA ( Figure S3A, B ). The decay kinetics allowed us to estimate the average time needed for a ribosome to translocate through the entire message (T trans , Figure S3B ). As expected, the average T trans increased linearly with the length of the transcript ( Figures S3B, C ), from which we obtained an elongation rate of 4 amino acids per second. Our result approximately agrees with the rate of 5.6 amino acids per second for mammalian cells measured previously by ribosome profiling ( Ingolia et al., 2011 ) and with the rate of 3–5 amino acids per second measured by a similar translation imaging method reported in this issue of Cell ( Yan et al, 2016 ).

Taken together, these experiments with translation inhibitors provided further confirmation that the observed GFP foci represent translating polysomes.

### Translational response to unfolded protein stress and oxidative stresses

To illustrate the utility of our method to monitor the dynamics of translation regulation in real time, we chose to study the responses of translation activity to two stress conditions: 1) DTT-induced unfolded protein stress in ER and 2) sodium arsenite (NaAsO 2 )-induced oxidative stress. DTT- and NaAsO 2 -induced stresses lead to the activation of the PERK and HRI kinases, respectively, both of which can phosphorylate the a subunit of eIF2 (eIF2a) ( Figure S4A ) ( Dever, 2002 ; Gebauer and Hentze, 2004 ). Translation initiation depends on the GTP-bound form of eIF2 (eIF2-GTP), which is hydrolyzed to eIF2-GDP after translation initiation. Recycling of eIF2-GDP back to eIF2-GTP is catalyzed by eIF2B. During stress, phosphorylated eIF2a (eIF2a(P)) will bind stably to eIF2B, acting as a competitive inhibitor that prevents efficient GDP-to-GTP exchange of eIF2, leading to a decrease of the eIF2-GTP level, and thus a reduction in global translation ( Figure S4A ) ( Dever, 2002 ; Gebauer and Hentze, 2004 ). As expected, both DTT and NaAsO 2 treatments induced a decrease in the polysome signals of our reporter construct containing the V4 peptide array in HeLa cells ( Figure 3A–C, 3D, E red lines, and Movie S2 ). As a control, pre-treatment with the translation inhibitor CHX, which prevents ribosome run-off, abrogated the reduction in translation signals under both stress conditions ( Figure 3D, E , black lines), which again shows that the measured translation signal decay was not due to photobleaching.

#### Figure 3. Imaging translational responses to unfolded protein and oxidative stresses.

(A) Images of translation foci in the same field of view before and after treatment of 1mM DTT at 37 °C. The full time course is shown in Movie S2 .

(B) and (C) Typical time courses of the translation activity measured in single cells in response to DTT treatment (B) and NaAsO 2 treatment (C). Each cell contains 50–100 polysomes at time zero. The translational activity is measured as the total intensity of the translation foci in the cell normalized to the average value of the first 80s.

(D) and (E) Averaged time courses of translation activity changes in response to DTT (D) and NaAsO 2 (E) under different conditions. The curves are average over 20–30 cells each and the shades represent S.E.M. For each cell, the translation activity is normalized as described (B) and (C). Red lines are average time courses in response to DTT (1 mM ) or NaAsO 2 (0.5 mM) treatment alone. Black, blue, magenta lines are average DTT or NaAsO 2 time courses in the presence of translation inhibitor CHX (200 μM), kinase inhibitor GSK2606414 (1 μM), and integrated stress response inhibitor ISRIB (400 nM), respectively.

See also Figure S4 and Movie S2 .

Next, we studied the effect of a potent inhibitor of the PERK kinase, GSK2606414. Addition of this kinase inhibitor prevented translation shutdown induced by DTT, and also inhibited the NaAsO 2 -induced translation shutdown but to a weaker extent ( Figure 3D, E , blue lines), consistent the known weaker activity of this inhibitor for the HRI kinase ( Axten et al., 2012 ). We further studied the effect of ISRIB on the translation responses to stresses. ISRIB is an integrated stress response inhibitor that enhances memory performance ( Sidrauski et al., 2013 ) and has been recently shown to compensate the eIF2a(P)-induced inhibition effect of eIF2B ( Sekine et al., 2015 ; Sidrauski et al., 2015 ). Addition of ISRIB nearly completely eliminated DDT-induced translation reduction ( Figure 3D , magenta line), and also inhibited the NaAsO 2 -induced translation reduction but again to a weaker extent ( Figure 3E , magenta line). This could be due to the fact that NaAsO 2 induced a higher level of eIF2a phosphorylation ( Figure S4B, C ), which could reduce the counteracting effect of ISRIB ( Sidrauski et al., 2015 ). These experiments also indicate that the decay of translation signals in the presence of DTT and NaAsO 2 could be largely accounted for by the eIF2a phosphorylation pathway and was unlikely a reflection of the generic decay of cell health.

Notably, the kinetics of translation signal changes upon DTT and NaAsO 2 treatments were similar, as observed both in single-cell time profiles ( Figure 3B, C ) and in ensemble-average curves of many cells ( Figure 3D, E , red line). Several possible factors could potentially contribute to the observed kinetics: 1) the time required for the stress agents to enter the cell, 2) the time required to activate the kinases and phosphorylate eIF2a to inhibit eIF2B, 3) the time required to consume existing eIF2-GTP in the cell, and 4) the run-off time of ribosomes that were on and actively translating the mRNAs. The first factor was unlikely to be rate limiting because when we added Puro to inhibit translation, the translation signal decrease started within several seconds, much shorter than the 200–300 lag times observed in the DTT and NaAsO 2 cases. Our observation that the kinetics of translation signal decays were largely similar for DTT and NaAsO 2 treatments with the DTT-induced decay being only slightly slower ( Figure 3D, E , red lines), in spite of the substantially higher level of eIF2a phosphorylation induced by NaAsO 2 ( Figure S4B, C ), suggests that the second factor – the time required to reach a sufficient level of eIF2a phosphorylation to cause substantial eIF2B inhibition – was also unlikely a major rate limiting factor in our measured kinetics. This is probably because eIF2B is expressed at a much lower level compared to eIF2a and hence a slight eIF2a phosphorylation can lead to efficient inhibition of eIF2B ( Dever, 2002 ). The third factor could potentially be a rate-limiting factor: after the activity of eIF2B is inhibited, the time required to consume existing eIF2-GTP in the cell to sufficiently low levels to cause reduction in the translation initiation rate may contribute significantly to the observed lag times and decay kinetics in the translation signals. Finally, the fourth factor could also contribute significantly to the observed kinetics: even if translation initiation was shut down immediately, it would still take a substantial amount of time (~300s) for those ribosomes already on the mRNA to finish translation ( Figure S3B ); this ribosome run-off time would convolve with the translation initiate rate decay to give the overall decay kinetics in our observed translation signals. The third and fourth factors should not be dependent on the eIF2a phosphorylation level, which could explain the apparent similar kinetics in the observation translation signal decays in the DTT and NaAsO 2 treatments.

Although global translation is repressed under unfolded protein and oxidative stresses, some specific genes are known to be up-regulated, exemplified by ATF4, whose translation is controlled by two upstream open reading frames (uORFs) ( Harding et al., 2000 ). After translation of the first short ORF (uORF1), under the normal condition when eIF2-GTP is abundant, the second ORF (uORF2) will be translated through re-initiation, suppressing the expression of the ORF of the ATF4 gene (ORF3) ( Figure 4A ). During stress when the eIF2-GTP level is reduced, uORF2 will not be as efficiently re-initiated, which will allow ORF3 to be translated and cause an up-regulation of ATF4 ( Lu et al., 2004 ; Vattem and Wek, 2004 ). To study this effect, we made a reporter construct containing the ATF4 uORFs and the V4 peptide array in ORF3 ( Figure 4A ). Notably, we observed that both DTT and NaAsO 2 treatments induced only a transient increase in translation signals, which was then followed by a substantial signal decrease both in individual cells ( Figure 4B–E and Movie S3 ) and in the ensemble average of many cells ( Figure. S5 ). Such a pulse-like translation up-regulation was observed for most cells (23 out 23 cells in the NaAsO 2 case and 21 out 25 cells in the DTT case). The kinetics of the pulse-like up-regulation were also largely similar for the two treatments, with the DTT-induced change being only moderately slower, consistent with the rate-limiting mechanisms described above. The decrease in translation following the initial increase is likely because, under our stress conditions, the eIF2-GTP level eventually decreased to a level too low to support efficient translation initiation of ORF3, suggesting that the ATF4 requires a certain range of eIF2-GTP levels for optimum expression. It is thus possible that the up-regulation would be sustained under weaker stress conditions. Consistent with this interpretation, a previous ensemble, steady-state study showed that effective up-regulation in the translation of endogenous ATF4 or a reporter construct controlled by ATF4 uORFs only occurs at an intermediate range of stress agent concentration and eIF2a phosphorylation level, and when the concentrations of the stress agent and the phosphorylation level of eIF2a become too high, the translation of ATF4 (or the reporter construct) is no longer up-regulated ( Lu et al., 2004 ). uORFs have been found to regulate many other genes during stress responses ( Andreev et al., 2015 ) and synaptic plasticity ( Di Prisco et al., 2014 ). Similar to ATF4 uORFs, these other uORFs might also exert a temporal regulation of their down-stream genes under certain environmental stimuli. Overall, these results demonstrate the ability of our imaging method to capture, in real time, the transient changes in translation activity in response to environmental stimuli.

#### Figure 4. Transient up-regulation of translation for construct harboring ATF4 uORFs in responses to unfolded protein and oxidative stresses.

(A) The translation reporter construct regulated by ATF4 uORFs. The construct contains two upstream open reading frames (uORF1 and uORF2) before the open reading frame 3 (ORF3). The stop codon of uORF2 located downstream of the start codon of ORF3 is frame-shifted from ORF3 and thus does not affect translation the V4 peptide array and ODC contained in ORF3.

(B) and (D) Snapshots of the translation activity of the ATF4 reporter construct in a cell under DTT-induced stress (B) or NaAsO 2 -induced stress (D) at indicated time points. The full time course of the cell shown in (B) is shown in Movie S3 . Scale Bars: 5 μm.

(C) and (E) Corresponding time course of the translation activity of the cell shown in (B) and (D), respectively. The translational activity is measured as the total intensity of the translation foci in the cell normalized to the initial value (average of the first 80s). 20–30 cells were measured for each treatment (NaAsO 2 or DTT), and the ensemble-averaged time courses are shown in Figure S5 .

See also Figure S5 and Movie S3 .

### Distinct mobilities of individual polysomes in different subcellular compartments

Our ability to observe translation of mRNA transcripts in real time also allowed us to track the movement of individual translating polysomes. Previous studies have revealed diverse mobility behaviors of mRNAs ( Park et al., 2014 ), although it is unknown whether the mRNAs are undergoing translation in these experiments. We analyzed the movements of individual polysomes in HeLa cells. The motion of polysomes could be mainly categorized into three categories: stationary, sub-diffusive, and diffusive ( Figure 5A ), consistent with previous mobility analysis using fluorescently labeled mRNAs ( Fusco et al., 2003 ). Occasionally, rapid and directed motion could be observed for the polysomes, but at a very low frequency (less than 0.1% of the polysomes). The polysomes displayed a broad range of mobility (measured in terms of the mean-squared displacement (MSD) at 0.5 s time delay, Figure 5B ), which had little correlation with fluorescence signal intensity (correlation coefficient -0.006), suggesting that the number of translating ribosomes on the mRNA was not a main determinant of the polysome mobility. We measured the mobilities of polysomes translating cytosolic proteins using both our original construct containing the V4 peptide array and ODC, as well as a construct containing a blue fluorescent protein (BFP) encoding sequence upstream of the V4 peptide array. Both constructs showed very similar polysome mobility behaviors. The average diffusion coefficients of the polysomes in individual cells varied from 0.01 to 0.06 μm 2 /s, and have averaged values at 0.021± 0.002 μm 2 /s and 0.021± 0.001 μm 2 /s (mean ± S.E.M. n = 42 and 45 cells) for the two constructs, respectively. These values are similar to previously reported mRNA mobility in human cancer cell lines ( Halstead et al., 2015 ; Mor et al., 2010 ).

#### Figure 5. Tracking the movements of individual polysomes in live cells.

(A) Left panel: A single snapshot of individual polysomes in a region of a cell. Three specific foci are marked and their time trajectories are shown on the right. Scale bar: 5 μm. Right panels: mobility analysis of the three marked polysomes in the left image. The top panels show movement trajectories of polysomes. Scale bars: 320 nm. The bottom panels show mean squared displacement (MSD) vs. time for the corresponding polysomes. Polysomes 1, 2 and 3 are representative examples of stationary, sub-diffusive and diffusive movement, respectively.

(B) and (C) Distributions of MSD of individual polysomes for the indicated constructs. The MSD value is determined at the 0.5 s time delay. The two histograms in (B) are for cytosolic proteins and the two in (C) are for a secreted protein (sBFP, upper) and a transmembrane protein (SMOTM, lower). A P2A sequence that undergoes co-translational cleavage is inserted between the sBFP or SMOTM coding region and the V4 peptide array to avoid i) secretion of the V4 peptide array facilitated by sBFP, which prevents binding of scFv-GFP and ii) detection of the fully translated SMOTM-V4 protein products, which would also be anchored to ER and thus not rapidly diffusing. Although cleavage at P2A prevents observation of the protein products, in a polysome where multiple ribosomes are translating the mRNA simultaneously, the ribosomes that are translating the sBFP/SMOTM portion can mediate anchorage to ER, while other ribosomes that are translating the V4 peptide array portion allow visualization of the polysome through scFv-GFP binding. The observed fluorescent foci disappear after Puro treatment ( Figure S6A, B ), confirming their identity as translating polysomes. As a control, P2A is also inserted between the cytosolic BFP and the V4 peptide array (B, lower panel). For each construct, 40–50 cells are analyzed.

See also Figure S6

In comparison, we studied the mobility of polysomes translating secreted and transmembrane proteins by placing a secreted form of BFP (sBFP) or Smoothened receptor transmembrane domain (SMOTM) upstream of the V4 peptide array ( Figure 5C and Figure S6A, B ). We observed much smaller mobilities for these polysomes ( Figure 5C ), with a substantially reduced fraction of diffusive polysomes and much smaller average diffusion coefficients (0.0013 ± 0.0001μm 2 /s for sBFP and 0.0017 ± 0.0001μm 2 /s for SMOTM, n = 42 and 44 cell, respectively) ( Figure S6C, D ). The polysomes translating secretory or transmembrane proteins are known to be anchored to the ER through interactions with translocons ( Johnson and van Waes, 1999 ). Such anchorage likely accounts for the observed low mobility.

Notably, the polysomes translating cytosolic proteins exhibit a heterogeneous mobility distribution, displaying a peak with low mobility values and a long tail of higher mobility values ( Figure 5B ). Furthermore, the polysomes in the perinuclear region exhibited a much larger percentage of such low-mobility polysomes, whereas this low-mobility population was substantially reduced, but not fully eliminated, in the non-perinuclear polysomes ( Figure 6A, B and Movie S4 ). As a result, the average diffusion coefficient of the perinuclear polysomes, 0.0053±0.0003 μm 2 /s, was much smaller than those of the polysomes not in the perinuclear region, 0.028± 0.002 μm 2 /s ( Figure 6C ). We speculate that this subpopulation of slowly moving polysomes may be interacting with cellular structures, giving rise to their low mobility. Given the enrichment of this slow-moving population in the perinculear region, such cellular structures may also be enriched in the perinuclear region, with possible candidates being ER ( Reid and Nicchitta, 2015 ), the nuclear envelop ( Mahamid et al., 2016 ) or other structures.

#### Figure 6. Polysomes translating cytosolic proteins display a lower mobility in the perinuclear region.

(A) Trajectories of polysomes of the cytosolic protein construct in a typical cell. The movies showing the movement of these polysomes are shown in Movie S4 . The contour of the nucleus is shown by red dashed line. The trajectories are color-coded according to their mobility values, quantified by MSD at the 0.5 s time delay, with higher mobility shown in red and lower mobility shown in blue. Scale bar, 5 μm.

(B) Distributions of the MSD values at 0.5 s time delay for polysomes in the perinuclear region (magenta) and for polysomes not in the perinuclear region (blue). See supplemental experimental procedures for the operational definition of perinuclear and non-perinuclear regions.

(C) Average diffusion coefficients of perinuclear polysomes (left) and non-perinuclear polysomes (right). P-value is calculated from unpaired t test (n = 40 cells).

See also Movie S4 .

### Visualizing local translation in the dendrites of neurons

Last, we demonstrated the ability of our method to probe the dynamics of local translation in complex, polarized cells, such as neurons. Spatial regulation of translation is critical for the functions of neurons ( Buxbaum et al., 2015 ; Jung et al., 2014 ; Sutton and Schuman, 2006 ). We expressed the scFv-GFP and the reporter construct containing the V4 peptide array in cultured primary hippocampal neurons using lentivirus. Fluorescent translation foci were readily detected in neurons and the disappearance of these foci upon Puro treatment confirmed their identity as translation sites ( Figure 7A ). The polysomes in neurons displayed a substantially lower mobility compared to those in HeLa cells: the average diffusion coefficient of polysomes was 0.006 ± 0.001 μm 2 /s in neurons versus 0.021± 0.002 μm 2 /s in HeLa cells (p-value = 0.001 using unpaired t test, n = 35 cells for neurons, n = 42 cells for HeLa cells), suggesting different interactions of polysomes with local cellular environment in different cell types. This result is in line with previously observed low mobility of mRNAs in neurons ( Park et al., 2014 ).

#### Figure 7. Imaging local translation in the dendrites of live hippocampal neurons.

(A) Individual fluorescence loci observed inside neurons disappear after Puro treatment, confirming their identity as translating polysomes. The construct without the Arc 3’UTR is used here.

(B) Translating polysomes observed in a dendrite (corresponding to the boxed region of the neuron image in the inset) using the construct with the Arc 3’UTR.

(C) Average number of translation foci observed in 10 μm segments of dendrites at varying distance from the cell body using constructs with (blue) and without (red) the Arc 3’UTR. Error bars represent S.E.M. (n = 26 cells for construct with the Arc 3’UTR, n = 21 cells for construct without the Arc 3’UTR).

(D) (Left two panels) Image snapshots of a dendritic region showing a polysome undergoing directed movement (indicated by arrow). (Right panel) Kymograph of the boxed region in the left showing the directed movement of the arrow-indicated polysome. The full time course of the movement of this polysome is shown in Movie S5 .

(E) Histogram of the movement speeds of 41 polysomes showing directed movement.

The neurons used in this figure are in DIV 14–16.

Scale bar: 5μm for (A), (B) and (D).

See also Movie S5 .

It has been shown previously that the 3’UTR of some mRNAs, such as that of the Arc gene, harbor ‘zipcode’ sequences that are responsible for transporting these mRNAs to dendrites for local translation ( Bramham et al., 2008 ; Buxbaum et al., 2015 ). We thus placed the 3’UTR of the Arc gene, after the stop codon of our V4 peptide array construct ( Figure 7B ). As anticipated, more translating polysomes were observed in the dendrites after addition of the Arc 3’UTR ( Figure 7B, C ). The average distance to the cell body was 42 ± 2 μm for the polysomes with the Arc 3’UTR, substantially larger compared to the average distance (19 ± 2 μm) observed for the polysomes without the Arc 3’UTR (p-value = 0.0002, unpaired t test, n = 26 and 21 cells for construct with and without Arc 3’UTR, respectively).

Surprisingly, we also observed a substantially larger fraction of translating polysomes exhibiting rapid and directed motion in the dendrites of neurons than in HeLa cells (7% in neurons versus <0.1% in HeLa cells) ( Figure 7D and Movie S5 ). These polysomes could move in both anterograde (56%) and retrograde (44%) directions. The speed of the directed motion was distributed around 1 – 3 μm/s ( Figure 7E ), with the average value being 2.0 μm/s. Since we detect the nascent polypeptide signal here, these results show that active transport of mRNA can occur after translation has already started and the mRNA has already entered the polysome state. We note that the reporter constructs used in these experiments did not contain the PP7 array, hence untranslated mRNAs were not detected and it is thus unknown what fraction of the mRNAs undergoing active transport were translated. It has been previously suggested that locally translated mRNAs are kept in a translationally silent state before being transported to the proper destination by the binding of repressing factors that block translation initiation, translation is repressed during mRNA transport, and such inhibition is lifted after these mRNAs are localized to their destinations by local signaling or locally enriched trans-acting factors ( Besse and Ephrussi, 2008 ). Our observation that active transport of mRNA can occur after the mRNA has already started translation and entered the polysome state suggests that the engagements of mRNA with transport machinery and with translation machinery are in fact not mutually exclusive, at least for some mRNAs, highlighting the complexity of spatial regulation of translation. We cannot, however, rule out the possibility that the already initiated translation of the polysomes could become momentarily repressed during transport, for example by ribosome stalling.

## DISCUSSION

### Strengths and limitations of the method

In this paper, we developed an imaging approach that allows translation of individual mRNA molecules to be directly visualized in live cells and demonstrated the capabilities of this method to reveal spatiotemporal dynamics of translation regulation under different environmental stimuli and in different cell types. A similar in vivo single-molecule translation imaging method based on SunTag is reported in the same issue of Cell ( Yan et al, 2016 ).

As a direct visualization method, this imaging method has several advantages in the investigation of translation regulation. First, it provides a real-time readout of translation activity, which allows the dynamics of transient translational regulation events to be readily captured. For example, we detected an intriguing pulse-like translation up-regulation for the transcripts containing the ATF4 uORFs. Yan et al. detected translation initiation, elongation, ribosome stalling, and rapid and reversible transitions between active and inactive translation states of individual mRNA molecules in real time ( Yan et al, 2016 ). Second, this imaging method preserves accurate spatial information of translation sites, which enables the study of the movement dynamics of individual polysomes and the local translation activities in specific subcellular compartments. Taking advantages of this capability, we observed that polysomes translating different types of proteins (cytosolic or membrane/secretary) had distinct mobilities and that polysomes translating cytosolic proteins even exhibited distinct mobilities in different subcellular locations. Moreover, we directly captured local translation in neuron dendrites and observed that mRNAs that already started translation in the polysome state can undergo active transport. High detection sensitivity is a third merit of this approach. The ability to detect translation activity of single mRNA molecules makes this method a valuable tool to study translation regulation of lowly expressed genes.

It is however worth noting that an imaging method like this one also has its own limitations. For example, the method has a relatively low throughput, typically allowing the study of only one or two mRNA species at a time, and can be challenging for studying those special cell types that are difficult to introduce recombinant genes. In comparison, ribosome profiling has much higher throughput since it provides information about translation activity of endogenous genes at the whole transcriptome level. Moreover, ribosome profiling also provides translation rate with sub-ORF and even sub-codon resolution, whereas our imaging method does not have such resolution since the translation activity is reported by adding a reporter tag (V4 peptide array) to the mRNA of interest. In addition, the introduction of the reporter tag sequence into the target mRNA could potentially leads to perturbation. In this current study, our experimental observations, such as the measured translation elongation rate, the observed translation responses to inhibitors and environmental stresses, and the observed 3’UTR-dependent local translation in dendrites are all consistent with previous results, suggesting that the perturbation induced by the reporter tag was not substantial. However, we cannot formally rule out the possibility that, when attached to certain specific transcripts, the reporter tag could potentially exert appreciable perturbation and that additional measures may need to be taken to minimize such perturbation.

### Future development of the method

#### Studying translation activity on endogenous transcripts

The properties of an mRNA can be influenced by the local environment of its endogenous transcription locus, for example by the loading of specific regulation factors at these sites ( Bregman et al., 2011 ; Trcek et al., 2011 ; Zid and O'Shea, 2014 ). Thus, for some genes, in order to accurately recapitulate translation regulation, it may be important to study the translation activity of their endogeneous transcripts. In this respect, future work to incorporate the translation reporter tag into endogenous gene loci using CRISPR-Cas9 genome editing tools ( Hsu et al., 2014 ; Wright et al., 2016 ) would be particularly interesting. In case the introduction of the V4 peptide array to endogenous proteins interferes with the protein function, a P2A self-cleavage sequence could be used to decouple V4 peptide array from the protein after translation.

#### Studying the interrelationship of translation with other mRNA life cycle states

During its life time, an mRNA molecule can go through many states, including transcription, processing, nuclear exportation, cytoplasmic transport, storage, translation, and degradation ( Moore, 2005 ). It is interesting to understand the inter-relationship between the translation state and the other states of an mRNA that takes place in the cytoplasm, and we envision that our method could be used for these studies. Moreover, it would be interesting to investigate how different protein factors regulate the shuffling of mRNAs between translation and other states ( Mitchell and Parker, 2014 ). A recently developed technique based on two-photon fluctuation analysis has enabled the measurement of protein-RNA interaction in live cells at the single-molecule level ( Wu et al., 2015 ). A combination of this technique with our method may be particularly powerful for investigating this class of questions. The investigation of mRNA life cycle regulation would also benefit from long-term tracking of individual mRNA molecules. In our current setup, the in and out of focus movement of mRNAs make such long-term tracking challenging. Combination of our approach with recently developed fast 3D imaging techniques ( Chen et al., 2014 ) could potentially allow mRNAs and polysomes to be tracked in the entire cell volume, further facilitating the study of these questions related to the mRNA life cycle regulation.

In summary, by multivalent fluorescence amplification of nascent peptide signal through preformed genetically encoded fluorophores, we realized in situ measurement of translation activity on individual mRNA transcripts in real time. The ability of this method to resolve spatiotemporal information of translation on individual mRNA molecules promise to open up new opportunities to interrogate the dynamics and mechanisms of translation regulation in living cells.

## EXPERIMENTAL PROCEDURES

### DNA constructs

DNA constructs used in this study (pFUGW-scFv-sfGFP-GB1, pFUGW-NLS-tdPCP-tdTomato, pEF-24xV4-ODC-24xPP7, pEF-24xV4-MBP-CAAX-24xPP7, pEF-24xV4-TagBFP-ODC-24xPP7, pEF-24xV4-MBP-ODC-24xPP7, pEF-ATF4 uORFs-24xV4-ODC-24xPP7, pEF-sBFP-P2A-24xV4-ODC-24xPP7, pEF-SMOTM-P2A-24xV4-ODC-24xPP7, pFUGW-24xV4-ODC, pFUGW-24xV4-ODC-Arc 3’UTR) were generated using Gibson assembly from different insert fragments and linear vector backbones. A detailed description is provided in Supplemental Experimental Procedures .

### HeLa cell line stably expressing scFv-GFP and tdPCP-tdTomato

Hela cells were infected with lentiviruses encoding scFv-GFP and NLS-tdPCP-tdTomato. A stable cell line that expresses both components at optimal levels for the detection of translation foci was selected as described in Supplemental Experimental Procedures .

### Primary hippocampal neuron culture

Primary hippocampal neurons were infected at 1 day in vitro (DIV 1) by lentiviruses encoding scFv-GFP and translation reporter constructs. The translation signals were visualized at DIV 14–16. The neuronal culture conditions were provided in Supplemental Experimental Procedures .

### Live cell imaging

The objective (Olympus UPlanSApo 100×, 1.4 NA) was maintained at 37 °C throughout the experiment by objective heater (Bioptechs). A 488-nm krypton gas laser (Innova 70C, Coherent) and a 561-nm solid-state laser (Sapphire, Coherent) were used to excite GFP and tdTomato, respectively. The emissions of GFP and tdTomato were separated by a quad-view system (photometrics) onto different quadrants of an electron-multiplying CCD camera (iXon897, Andor). In the quadview system, the emissions of GFP and RFP were separated by a 560-nm long pass dichoic mirror, and further passed emission filters ET525/50m and ET595/50m, respectively. The GFP and tdTomato channels were aligned using 100 nm fluorescent microspheres (TetraSpeck, Invitrogen) immobilized on a glass coverslip. The images were recorded at a camera frame rate of 10 Hz and, in some experiments, the laser illumination was only turned on in a subset of frames as detailed in Supplemental Experimental Procedures .

### Image analysis

Individual translation foci were identified using a previously described peak-finding algorithm ( Bates et al., 2007 ), which provides the intensity as well as the centroid position of each fluorescence foci. The analyses of translation activity during drug or stress treatments, as well as detailed polysome tracking procedures, are provided in Supplemental Experimental Procedures .

## Supplementary Material

## Highlights.

- Translation activity on individual mRNA molecules is imaged using SunTag.

Translation activity on individual mRNA molecules is imaged using SunTag.

- Transient translation responses to environmental stress are captured in real time.

Transient translation responses to environmental stress are captured in real time.

- Polysomes display distinct mobilities at different subcellular localizations.

Polysomes display distinct mobilities at different subcellular localizations.

- Local translation and active transport of polysomes are observed in dendrites.

Local translation and active transport of polysomes are observed in dendrites.

## eTOC Blurb.

Wang et al. (Zhuang)

Real-time imaging of translation activities on individual mRNAs in live cells enables the detection of transient translational responses to environmental stresses, motion dynamics of individual polysomes at different subcellular compartments, and local translation and active transport of polysomes in the dendrites of neurons.

## Acknowledgments

We thank Siyuan Wang and Jeff Moffitt for assistance with data analysis, and Hazen Babcock for technical support on the imaging setup. This work was supported in part by the Howard Hughes Medical Institute (HHMI). C. W. acknowledges support by the Jane Coffin Childs fellowship. R. Z. acknowledges support by the Life Science Foundation fellowship. X.Z. is a HHMI Investigator.

## Footnotes

AUTHOR CONTRIBUTIONS: C.W. and X.Z. conceived and designed the project. C.W. performed the experiments and analysed the data. B.H. helped with data analysis and figure preparation. R.Z. helped with primary neuron preparations. C.W. and X.Z. interpreted the data and wrote the manuscript with input from B.H and R.Z..

Publisher's Disclaimer: This is a PDF file of an unedited manuscript that has been accepted for publication. As a service to our customers we are providing this early version of the manuscript. The manuscript will undergo copyediting, typesetting, and review of the resulting proof before it is published in its final citable form. Please note that during the production process errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

## References

- Aakalu G, Smith WB, Nguyen N, Jiang C, Schuman EM. Dynamic visualization of local protein synthesis in hippocampal neurons. Neuron. 2001;30:489–502. doi: 10.1016/s0896-6273(01)00295-1. [ DOI ] [ PubMed ] [ Google Scholar ]

- Andreev DE, O'Connor PB, Fahey C, Kenny EM, Terenin IM, Dmitriev SE, Cormican P, Morris DW, Shatsky IN, Baranov PV. Translation of 5' leaders is pervasive in genes resistant to eIF2 repression. eLife. 2015;4:e03971. doi: 10.7554/eLife.03971. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Arava Y, Wang Y, Storey JD, Liu CL, Brown PO, Herschlag D. Genome-wide analysis of mRNA translation profiles in Saccharomyces cerevisiae. Proceedings of the National Academy of Sciences of the United States of America. 2003;100:3889–3894. doi: 10.1073/pnas.0635171100. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Axten JM, Medina JR, Feng Y, Shu A, Romeril SP, Grant SW, Li WH, Heerding DA, Minthorn E, Mencken T, et al.  Discovery of 7-methyl-5-(1-{[3-(trifluoromethyl)phenyl]acetyl}-2,3-dihydro-1H-indol-5-yl)-7H-p yrrolo[2,3-d]pyrimidin-4-amine (GSK2606414), a potent and selective first-in-class inhibitor of protein kinase R (PKR)-like endoplasmic reticulum kinase (PERK) Journal of medicinal chemistry. 2012;55:7193–7207. doi: 10.1021/jm300713s. [ DOI ] [ PubMed ] [ Google Scholar ]

- Bates M, Huang B, Dempsey GT, Zhuang X. Multicolor super-resolution imaging with photo-switchable fluorescent probes. Science. 2007;317:1749–1753. doi: 10.1126/science.1146598. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Besse F, Ephrussi A. Translational control of localized mRNAs: restricting protein synthesis in space and time. Nature reviews Molecular cell biology. 2008;9:971–980. doi: 10.1038/nrm2548. [ DOI ] [ PubMed ] [ Google Scholar ]

- Blanchard SC. Single-molecule observations of ribosome function. Current opinion in structural biology. 2009;19:103–109. doi: 10.1016/j.sbi.2009.01.002. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Bramham CR, Worley PF, Moore MJ, Guzowski JF. The immediate early gene arc/arg3.1: regulation, mechanisms, and function. The Journal of neuroscience : the official journal of the Society for Neuroscience. 2008;28:11760–11767. doi: 10.1523/JNEUROSCI.3864-08.2008. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Brar GA, Weissman JS. Ribosome profiling reveals the what, when, where and how of protein synthesis. Nature reviews Molecular cell biology. 2015;16:651–664. doi: 10.1038/nrm4069. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Bregman A, Avraham-Kelbert M, Barkai O, Duek L, Guterman A, Choder M. Promoter elements regulate cytoplasmic mRNA decay. Cell. 2011;147:1473–1483. doi: 10.1016/j.cell.2011.12.005. [ DOI ] [ PubMed ] [ Google Scholar ]

- Bustamante C, Cheng W, Mejia YX. Revisiting the central dogma one molecule at a time. Cell. 2011;144:480–497. doi: 10.1016/j.cell.2011.01.033. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Buxbaum AR, Haimovich G, Singer RH. In the right place at the right time: visualizing and understanding mRNA localization. Nature reviews Molecular cell biology. 2015;16:95–109. doi: 10.1038/nrm3918. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Chen BC, Legant WR, Wang K, Shao L, Milkie DE, Davidson MW, Janetopoulos C, Wu XS, Hammer JA, 3rd, Liu Z, et al.  Lattice light-sheet microscopy: imaging molecules to embryos at high spatiotemporal resolution. Science. 2014;346:1257998. doi: 10.1126/science.1257998. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Colombo B, Felicetti L, Baglioni C. Inhibition of Protein Synthesis by Cycloheximide in Rabbit Reticulocytes. Biochemical and biophysical research communications. 1965;18:389–395. doi: 10.1016/0006-291x(65)90719-9. [ DOI ] [ PubMed ] [ Google Scholar ]

- Dever TE. Gene-specific regulation by general translation factors. Cell. 2002;108:545–556. doi: 10.1016/s0092-8674(02)00642-6. [ DOI ] [ PubMed ] [ Google Scholar ]

- Di Prisco GV, Huang W, Buffington SA, Hsu CC, Bonnen PE, Placzek AN, Sidrauski C, Krnjevic K, Kaufman RJ, Walter P, et al.  Translational control of mGluR-dependent long-term depression and object-place learning by eIF2alpha. Nature neuroscience. 2014;17:1073–1082. doi: 10.1038/nn.3754. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Dieterich DC, Hodas JJ, Gouzer G, Shadrin IY, Ngo JT, Triller A, Tirrell DA, Schuman EM. In situ visualization and dynamics of newly synthesized proteins in rat hippocampal neurons. Nature neuroscience. 2010;13:897–905. doi: 10.1038/nn.2580. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Fresno M, Jimenez A, Vazquez D. Inhibition of translation in eukaryotic systems by harringtonine. European journal of biochemistry / FEBS. 1977;72:323–330. doi: 10.1111/j.1432-1033.1977.tb11256.x. [ DOI ] [ PubMed ] [ Google Scholar ]

- Fusco D, Accornero N, Lavoie B, Shenoy SM, Blanchard JM, Singer RH, Bertrand E. Single mRNA molecules demonstrate probabilistic movement in living mammalian cells. Current biology : CB. 2003;13:161–167. doi: 10.1016/s0960-9822(02)01436-7. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Gaietta G, Deerinck TJ, Adams SR, Bouwer J, Tour O, Laird DW, Sosinsky GE, Tsien RY, Ellisman MH. Multicolor and electron microscopic imaging of connexin trafficking. Science. 2002;296:503–507. doi: 10.1126/science.1068793. [ DOI ] [ PubMed ] [ Google Scholar ]

- Gebauer F, Hentze MW. Molecular mechanisms of translational control. Nature reviews Molecular cell biology. 2004;5:827–835. doi: 10.1038/nrm1488. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Griffin BA, Adams SR, Tsien RY. Specific covalent labeling of recombinant protein molecules inside live cells. Science. 1998;281:269–272. doi: 10.1126/science.281.5374.269. [ DOI ] [ PubMed ] [ Google Scholar ]

- Halstead JM, Lionnet T, Wilbertz JH, Wippich F, Ephrussi A, Singer RH, Chao JA. Translation. An RNA biosensor for imaging the first round of translation from single cells to living animals. Science. 2015;347:1367–1671. doi: 10.1126/science.aaa3380. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Harding HP, Novoa I, Zhang Y, Zeng H, Wek R, Schapira M, Ron D. Regulated translation initiation controls stress-induced gene expression in mammalian cells. Molecular cell. 2000;6:1099–1108. doi: 10.1016/s1097-2765(00)00108-8. [ DOI ] [ PubMed ] [ Google Scholar ]

- Hendrickson DG, Hogan DJ, McCullough HL, Myers JW, Herschlag D, Ferrell JE, Brown PO. Concordant regulation of translation and mRNA abundance for hundreds of targets of a human microRNA. PLoS biology. 2009;7:e1000238. doi: 10.1371/journal.pbio.1000238. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Holcik M, Sonenberg N. Translational control in stress and apoptosis. Nature reviews Molecular cell biology. 2005;6:318–327. doi: 10.1038/nrm1618. [ DOI ] [ PubMed ] [ Google Scholar ]

- Holt CE, Schuman EM. The central dogma decentralized: new perspectives on RNA function and local translation in neurons. Neuron. 2013;80:648–657. doi: 10.1016/j.neuron.2013.10.036. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hsu PD, Lander ES, Zhang F. Development and applications of CRISPR-Cas9 for genome engineering. Cell. 2014;157:1262–1278. doi: 10.1016/j.cell.2014.05.010. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ingolia NT. Ribosome profiling: new views of translation, from single codons to genome scale. Nature reviews Genetics. 2014;15:205–213. doi: 10.1038/nrg3645. [ DOI ] [ PubMed ] [ Google Scholar ]

- Ingolia NT, Ghaemmaghami S, Newman JR, Weissman JS. Genome-wide analysis in vivo of translation with nucleotide resolution using ribosome profiling. Science. 2009;324:218–223. doi: 10.1126/science.1168978. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ingolia NT, Lareau LF, Weissman JS. Ribosome profiling of mouse embryonic stem cells reveals the complexity and dynamics of mammalian proteomes. Cell. 2011;147:789–802. doi: 10.1016/j.cell.2011.10.002. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Johnson AE, van Waes MA. The translocon: a dynamic gateway at the ER membrane. Annu Rev Cell Dev Biol. 1999;15:799–842. doi: 10.1146/annurev.cellbio.15.1.799. [ DOI ] [ PubMed ] [ Google Scholar ]

- Jung H, Gkogkas CG, Sonenberg N, Holt CE. Remote control of gene function by local translation. Cell. 2014;157:26–40. doi: 10.1016/j.cell.2014.03.005. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Katz ZB, English BP, Lionnet T, Yoon YJ, Monnier N, Ovryn B, Bathe M, Singer RH. Mapping translation 'hot-spots' in live cells by tracking single molecules of mRNA and ribosomes. eLife. 2016:5. doi: 10.7554/eLife.10415. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Leung KM, van Horck FP, Lin AC, Allison R, Standart N, Holt CE. Asymmetrical beta-actin mRNA translation in growth cones mediates attractive turning to netrin-1. Nature neuroscience. 2006;9:1247–1256. doi: 10.1038/nn1775. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li GW, Oh E, Weissman JS. The anti-Shine-Dalgarno sequence drives translational pausing and codon choice in bacteria. Nature. 2012;484:538–541. doi: 10.1038/nature10965. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Liu N, Pan T. N-methyladenosine-encoded epitranscriptomics. Nature structural & molecular biology. 2016;23:98–102. doi: 10.1038/nsmb.3162. [ DOI ] [ PubMed ] [ Google Scholar ]

- Lu PD, Harding HP, Ron D. Translation reinitiation at alternative open reading frames regulates gene expression in an integrated stress response. The Journal of cell biology. 2004;167:27–33. doi: 10.1083/jcb.200408003. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ma XM, Blenis J. Molecular mechanisms of mTOR-mediated translational control. Nature reviews Molecular cell biology. 2009;10:307–318. doi: 10.1038/nrm2672. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mahamid J, Pfeffer S, Schaffer M, Villa E, Danev R, Cuellar LK, Forster F, Hyman AA, Plitzko JM, Baumeister W. Visualizing the molecular sociology at the HeLa cell nuclear periphery. Science. 2016;351:969–972. doi: 10.1126/science.aad8857. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mitchell SF, Parker R. Principles and properties of eukaryotic mRNPs. Molecular cell. 2014;54:547–558. doi: 10.1016/j.molcel.2014.04.033. [ DOI ] [ PubMed ] [ Google Scholar ]

- Moore MJ. From birth to death: the complex lives of eukaryotic mRNAs. Science. 2005;309:1514–1518. doi: 10.1126/science.1111443. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mor A, Suliman S, Ben-Yishay R, Yunger S, Brody Y, Shav-Tal Y. Dynamics of single mRNP nucleocytoplasmic transport and export through the nuclear pore in living cells. Nature cell biology. 2010;12:543–552. doi: 10.1038/ncb2056. [ DOI ] [ PubMed ] [ Google Scholar ]

- Park HY, Lim H, Yoon YJ, Follenzi A, Nwokafor C, Lopez-Jones M, Meng X, Singer RH. Visualization of dynamics of single endogenous mRNA labeled in live mouse. Science. 2014;343:422–424. doi: 10.1126/science.1239200. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Petrov A, Chen J, O'Leary S, Tsai A, Puglisi JD. Single-molecule analysis of translational dynamics. Cold Spring Harbor perspectives in biology. 2012;4:a011551. doi: 10.1101/cshperspect.a011551. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Reid DW, Nicchitta CV. Diversity and selectivity in mRNA translation on the endoplasmic reticulum. Nature reviews Molecular cell biology. 2015;16:221–231. doi: 10.1038/nrm3958. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rodriguez AJ, Shenoy SM, Singer RH, Condeelis J. Visualization of mRNA translation in living cells. The Journal of cell biology. 2006;175:67–76. doi: 10.1083/jcb.200512137. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Schneider-Poetsch T, Ju J, Eyler DE, Dang Y, Bhat S, Merrick WC, Green R, Shen B, Liu JO. Inhibition of eukaryotic translation elongation by cycloheximide and lactimidomycin. Nature chemical biology. 2010;6:209–217. doi: 10.1038/nchembio.304. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Sekine Y, Zyryanova A, Crespillo-Casado A, Fischer PM, Harding HP, Ron D. Stress responses. Mutations in a translation initiation factor identify the target of a memory-enhancing compound. Science. 2015;348:1027–1030. doi: 10.1126/science.aaa6986. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Sidrauski C, Acosta-Alvear D, Khoutorsky A, Vedantham P, Hearn BR, Li H, Gamache K, Gallagher CM, Ang KK, Wilson C, et al.  Pharmacological brake-release of mRNA translation enhances cognitive memory. eLife. 2013;2:e00498. doi: 10.7554/eLife.00498. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Sidrauski C, Tsai JC, Kampmann M, Hearn BR, Vedantham P, Jaishankar P, Sokabe M, Mendez AS, Newton BW, Tang EL, et al.  Pharmacological dimerization and activation of the exchange factor eIF2B antagonizes the integrated stress response. eLife. 2015;4:e07314. doi: 10.7554/eLife.07314. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Silvera D, Formenti SC, Schneider RJ. Translational control in cancer. Nature reviews Cancer. 2010;10:254–266. doi: 10.1038/nrc2824. [ DOI ] [ PubMed ] [ Google Scholar ]

- Spriggs KA, Bushell M, Willis AE. Translational regulation of gene expression during conditions of cell stress. Molecular cell. 2010;40:228–237. doi: 10.1016/j.molcel.2010.09.028. [ DOI ] [ PubMed ] [ Google Scholar ]

- Starck SR, Green HM, Alberola-Ila J, Roberts RW. A general approach to detect protein expression in vivo using fluorescent puromycin conjugates. Chemistry & biology. 2004;11:999–1008. doi: 10.1016/j.chembiol.2004.05.011. [ DOI ] [ PubMed ] [ Google Scholar ]

- Sutton MA, Schuman EM. Dendritic protein synthesis, synaptic plasticity, and memory. Cell. 2006;127:49–58. doi: 10.1016/j.cell.2006.09.014. [ DOI ] [ PubMed ] [ Google Scholar ]

- Tanenbaum ME, Gilbert LA, Qi LS, Weissman JS, Vale RD. A protein-tagging system for signal amplification in gene expression and fluorescence imaging. Cell. 2014;159:635–646. doi: 10.1016/j.cell.2014.09.039. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Tinoco I, Jr, Gonzalez RL., Jr Biological mechanisms, one molecule at a time. Genes & development. 2011;25:1205–1231. doi: 10.1101/gad.2050011. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Trcek T, Larson DR, Moldon A, Query CC, Singer RH. Single-molecule mRNA decay measurements reveal promoter-regulated mRNA stability in yeast. Cell. 2011;147:1484–1497. doi: 10.1016/j.cell.2011.11.051. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Vattem KM, Wek RC. Reinitiation involving upstream ORFs regulates ATF4 mRNA translation in mammalian cells. Proceedings of the National Academy of Sciences of the United States of America. 2004;101:11269–11274. doi: 10.1073/pnas.0400541101. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Wright AV, Nunez JK, Doudna JA. Biology and Applications of CRISPR Systems: Harnessing Nature's Toolbox for Genome Engineering. Cell. 2016;164:29–44. doi: 10.1016/j.cell.2015.12.035. [ DOI ] [ PubMed ] [ Google Scholar ]

- Wu B, Buxbaum AR, Katz ZB, Yoon YJ, Singer RH. Quantifying Protein-mRNA Interactions in Single Live Cells. Cell. 2015;162:211–220. doi: 10.1016/j.cell.2015.05.054. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Wu B, Chao JA, Singer RH. Fluorescence fluctuation spectroscopy enables quantitative imaging of single mRNAs in living cells. Biophysical journal. 2012;102:2936–2944. doi: 10.1016/j.bpj.2012.05.017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Yan X, Hoek Tim A, Vale Ronald D, Tanenbaum Marvin E. Dynamics of translation of single mRNA molecules in vivo. Cell. 2016 doi: 10.1016/j.cell.2016.04.034. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Yu J, Xiao J, Ren X, Lao K, Xie XS. Probing gene expression in live cells, one protein molecule at a time. Science. 2006;311:1600–1603. doi: 10.1126/science.1119623. [ DOI ] [ PubMed ] [ Google Scholar ]

- Zid BM, O'Shea EK. Promoter sequences direct cytoplasmic localization and translation of mRNAs during starvation in yeast. Nature. 2014;514:117–121. doi: 10.1038/nature13578. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials