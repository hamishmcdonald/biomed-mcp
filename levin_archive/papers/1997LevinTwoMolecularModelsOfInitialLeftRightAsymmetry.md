# Epigenome-wide association analysis of prenatal organophosphate ester flame retardant exposure in maternal blood implicates maternal immune and neuronal epigenetic alterations

### Wanyi Tang

### Helen Foley

### Xiaoran Yang

### Sahra Mohazzab-Hosseinian

### Tingyu Yang

### Ixel Hernandez-Castro

### Kurunthachalam Kannan

### Yijin Xiang

### Huaiyu Mi

### Joseph Wiemels

### Juan Pablo Lewinger

### Kimberly Siegmund

### Theresa Bastain

### Carrie Breton

### Chang Shu

- Author information

- Article notes

- Copyright and License information

Contributed equally.

Corresponding author at: Division of Environmental Health, Department of Population and Public Health Sciences, Keck School of Medicine, University of Southern California, Los Angeles, CA, USA. breton@wustl.edu (C. Breton)

Corresponding author at: Center for Genetic Epidemiology, Division of Epidemiology and Genetics, Department of Population and Public Health Sciences, Keck School of Medicine, University of Southern California, Los Angeles, CA, USA. april.shu@usc.edu (C. Shu).

Issue date 2026 Aug.

This is an open access article under the CC BY-NC license ( https://creativecommons.org/licenses/by-nc/4.0/ ).

## Abstract

### Background:

Organophosphate esters (OPEs) are widely used flame retardants and plasticizers prevalent in indoor air, dust, and water. Studies suggest prenatal OPE exposure is linked to adverse maternal and infant outcomes, but the biological mechanisms remain unclear.

### Methods:

We examined associations between nine urinary OPE metabolites measured in the third trimester and DNA methylation in maternal blood from 175 pregnant women in the MADRES cohort. 837,856 CpGs were profiled using the Illumina EPIC array. We assessed the effect of each OPE (in tertile or detection status) and the joint effect of OPE mixtures using quantile g-computation models on DNA methylation sites, regions, and epigenetic age acceleration (EAA). Functional enrichment analyses were performed for suggestive CpGs and DMRs.

### Results:

We identified cg09294299 (P = 2.33 × 10 −8 ) and cg13756168 (P = 3.94 × 10 −8 ; ALS2 ) as epigenome-wide significant CpGs associated with BCEP and BDCIPP, respectively. Mixtures of OPEs also had joint effects on these two CpGs and three additional CpGs near PPP1R12A, AZI1 and ZDHHC11 (P < 0.05). We identified six differentially methylated regions (DMRs) associated with OPEs: BBOEP and BMPP were both associated with a DMR near RP11–661A12.5 , BBOEP with a DMR near NNAT/BLCAP (P = 4.80 × 10 −28 ), BDCIPP with DMRs near SLFN12 (P = 4.63 × 10 −14 ) and ZDHHC11 (P = 1.42 × 10 −12 ), and BEHP with DMRs near POU5F1 (P = 2.74 × 10 −20 ) and PLA2G1B (P = 4.26 × 10 −14 ). OPE mixtures showed a suggestive association with one DMR near POU5F1 (P adj = 0.1193). Functional enrichment analyses implicated neurogenesis, immune signaling, and stress response pathways at the CpG site level, with shared transcription factor enrichment at DMRs across multiple OPEs, including EZH2 , EHMT2 , and POLR2A . Higher BCEP levels were associated with accelerated aging by DunedinPACE, whereas higher BMPP and BEHP were associated with epigenetic age deceleration by Horvath and Levine clocks, respectively; no significant association with epigenetic age acceleration was found for the OPE mixture.

### Conclusions:

Prenatal OPE exposure is associated with altered maternal DNA methylation and epigenetic aging, highlighting immune, inflammatory, and neurodevelopmental pathways.

## 1. Introduction

Organophosphate esters (OPEs) have become the dominant class of flame retardants, with global production surging from 186,000 tons in 2001 to approximately one million tons per year by 2018 ( Fu et al., 2023 ). OPEs are pervasive in daily life and have been detected in indoor air, household dust, water, sediment and soil ( Wang et al., 2019 ). Due to the absence of covalent bonding within the products they incorporated, OPEs are prone to leaching into the surrounding environment. Therefore, humans are continuously exposed through multiple pathways including ingestion, inhalation, and absorption through the skin ( Chen et al., 2024 ; Mäkinen et al., 2009 ). After exposure, OPEs are metabolized into their corresponding monoesters or diesters, which are primarily excreted in the urine ( Hou et al., 2016 ; Cooper et al., 2011 ; Van den Eede et al., 2013 ; Wang et al., 2016 ). Multiple studies have detected OPEs in human biospecimens in the United States, Canada, Sweden, China, Japan, the Philippines and Vietnam ( Zhang et al., 2018 ; Kim et al., 2014 ; Sundkvist et al., 2010 ; Yang et al., 2019 ; Ospina et al., 2018 ; Hoffman et al., 2017 ; Foster et al., 2024 ). Over 80% of individuals in the United States have measurable levels of at least four OPE metabolites in urine, reported by the National Health and Nutrition Examination Survey (NHANES) ( Ospina et al., 2018 ).

OPEs pose potential risks to maternal health, with mounting evidence implicating immune, inflammatory, and neurodevelopment-related adverse outcomes. Mechanistically, OPE exposure induces oxidative stress and DNA damage in human systems, which may activate pregnancy-relevant immune dysregulation and inflammatory signalling ( Chen et al., 2015 ; Chen et al., 2019 ). Consistent with these mechanisms, mid-gestation cohort data have reported associations between flame retardant exposures and maternal inflammatory biomarkers ( Nguyen et al., 2025 ). A cohort study of pregnant women in Puerto Rico reported positive associations between urinary OPE metabolites and oxidative-stress biomarkers ( Ingle et al., 2020 ). Neurotoxic pathways have also been implicated. Several OPEs can access and disrupt the central nervous system in animal models: triphenyl phosphate (TPP/TPHP) triggers neuronal injury, including apoptosis, whereas tris(1,3-dichloro-2-propyl) phosphate (TDCIPP/TDCPP) alters hippocampal synaptic and oxidative-stress–related protein networks, leading to measurable cognitive deficits in adult rodents ( Liu et al., 2020 ; Zou et al., 2024 ). These findings in animal models were consistent with epidemiological studies in humans. Higher urinary OPE metabolites were associated with greater depressive symptoms during the prenatal period, and a similar study found that higher OPE concentrations in household dust were associated with elevated maternal depressive symptoms, collectively suggesting maternal neurobehavioral sensitivity to OPEs ( Foster et al., 2024 ; Hernandez-Castro et al., 2024). Moreover, prenatal OPE exposure has been associated with adverse offspring neurodevelopmental outcomes. Emerging human evidence suggests that prenatal OPE exposure may impair early motor development, with greater vulnerability observed among female infants (Hernandez-Castro et al., 2024). A recent birth cohort reported that higher prenatal exposure to OPEs was associated with increased autistic traits and greater odds of autism diagnosis in children ( Ames et al., 2025 ). Other studies in children have similarly linked prenatal OPE exposure to poorer cognitive performance and attention deficits ( Yao et al., 2021 ; Vuong et al., 2024 ; Hall et al., 2023 ). Consistent associations between OPE exposure and cognitive impairment in elderly populations further support the neurotoxicity of these compounds ( Zhao et al., 2022 ).

Prenatal exposure to OPEs has also been associated with multiple maternal physiological systems, including endocrine, reproductive, vascular and metabolic functions ( Yao et al., 2021 ; Vuong et al., 2024 ; Hall et al., 2023 ; Glazer et al., 2018 ; Hawkey et al., 2023 ; Chupeau et al., 2025 ; Yu et al., 2024 ). Evidence from human studies indicates that higher concentrations of OPE metabolites are related to thyroid hormone disruption, with positive associations between specific metabolites and maternal thyroid-stimulating hormone levels ( Percy et al., 2021 ; Tao et al., 2021 ). An analysis of women undergoing assisted reproductive treatments like in vitro fertilization (IVF) observed an inverse relationship between maternal OPE levels and assisted pregnancy success ( Li et al., 2021 ; Li et al., 2025 ). These findings aligned with evidence in animal studies that OPEs caused reproductive and endocrine toxicity in zebrafish and rats, including hormone imbalance and reduced fertility ( Xu et al., 2017 ; Li et al., 2025 ). OPEs may also impact vascularization processes in pregnancy, with some studies examining associations with preeclampsia and blood pressure changes, though results remain mixed ( Lueth et al., 2024 ). OPE exposure has further been linked to metabolic disorders, with epidemiologic studies reporting higher risks of diabetes, non-alcoholic fatty liver disease, metabolic syndrome, and hyperglycemia ( Doherty et al., 2019 ; Aimuzi et al., 2023 ; Luo et al., 2020 ; Lin, et al., 2024 ; Nan et al., 2024 ), which was consistently supported by an in vitro study showing that several OPEs impair liver cell function and may disrupt lipid homeostasis in HepG2 cell lines ( Yu et al., 2024 ).

Although the adverse effects of OPE exposure on health have been observed in human and animal studies, the underlying biological mechanisms, particularly maternal epigenetic effects during pregnancy, remain underexplored ( Genomic and Epigenomic Biomarkers of Toxicology and Disease, 2022 ). An animal study showed increased DNA methylation levels at promoter regions of selected key genes associated with prenatal OPE exposure in zebrafish embryos ( Li et al., 2020 ), while a human study suggested that prenatal OPE exposure may alter placental DNA methylation in the peroxisome proliferator-activated receptors (PPARs) signaling pathway ( Chen et al., 2024 ). Evidence from two recent birth cohorts indicates that prenatal OPE exposure is associated with altered DNA methylation in cord blood, suggesting possible maternal epigenetic involvement ( Schrot et al.t, 2025 ; Mendy et al., 2025 ). To address the knowledge gap about the effect of OPE exposure on maternal health, our study conducted an epigenome-wide study (EWAS) examining the relationship between prenatal OPE exposure and DNA methylation (DNAm) in maternal blood among 175 pregnant women during the third trimester. To our knowledge, this is one of the first studies to examine OPE-related DNA methylation changes across the maternal epigenome. Here, we aimed to identify differentially methylated CpG sites, regions and biological pathways associated with individual urinary OPE metabolites and their combined mixture.

## 2. Methods

### 2.1. Study population

The study population is a subset of the Maternal And Developmental Risks from Environmental and Social Stressors (MADRES) cohort, a prospective pregnancy cohort study in Los Angeles, California as previously described in Bastain et al. ( Bastain et al., 2019 ). Between 2015 and 2023, pregnant participants were recruited from three partner community clinics, an obstetrics and gynecology practice, and self-referrals via local outreach. Participants enrolled at either <20 weeks or 20–30 weeks of gestation, with detailed demographic and clinical data, along with biospecimens, collected up to three times across pregnancy. Postpartum annual follow-up assessments collected longitudinal data on maternal and child health outcomes. Eligible participants were at least 18 years old and fluent in English or Spanish. Exclusion criteria included current incarceration, inability to consent due to mental or physical conditions, multiple gestation or HIV-positive status. All participants provided written informed consent at study recruitment. The study protocol was approved by the University of Southern California’s Institutional Review Board.

### 2.2. Measurement of OPEs in maternal urine samples

As previously described (Hernandez-Castro et al., 2024), third-trimester urine and blood samples were collected during study visits at an average gestational age of 31.5 weeks (SD = 2.0). Urine samples were obtained using 90 mL sterile containers, and urine specific gravity was assessed on-site with a handheld refractometer (ATAGO PAL-10S). Specimens were then stored at −80 °C until batch shipment to the Human Health Exposure Analysis Resource at the Wadsworth Center for laboratory analysis.

Nine urinary OPE metabolites were quantified in 426 third-trimester urine samples, one per participant, using established protocols. Methylation data were available for 175 of these participants, who comprised our study sample. OPE metabolites include bis(butoxyethyl) phosphate (BBOEP), bis(2-chloroethyl) phosphate (BCEP), bis(1-chloro-2-propyl) phosphate (BCIPP), bis(1,3-dichloro-2-propyl) phosphate (BDCIPP), bis(2-ethylhexyl) phosphate (BEHP), bis(2-methylphenyl) phosphate (BMPP), di-n-butyl phosphate (DNBP), di-isobutyl phosphate (DIBP), diphenyl phosphate (DPHP), and dipropyl phosphate (DPRP). Measurements were conducted via solid-phase extraction and high-performance liquid chromatography (HPLC; ExionLC ™ system, SCIEX, Redwood City, CA) with tandem mass spectrometry (QTRAP 5500+, AB SCIEX, Foster City, CA). Due to co-elution, DNBP and DIBP were reported as combined values. Values below the limit of detection (LOD) were imputed as LOD/√2, and urinary OPE metabolite concentrations were then standardized for specific gravity to account for urine dilution using a previously described formula (Hernandez-Castro et al., 2024; Romano et al., 2017 ).

Given that most OPE urine metabolites were not normally distributed ( Fig. S1 ), we categorized them into tertiles or a binary indicator for detected vs. non-detected using a previously established approach that accounts for detection rates (Hernandez-Castro et al., 2024). To enhance comparability with prior studies, exposure categories were defined using reference-based cut-points derived from the full cohort sample (Hernandez-Castro et al., 2024). Metabolites detected in more than 80% of samples (DPHP, DNBP + DIBP, BDCIPP) were classified into tertiles (Hernandez-Castro et al., 2024). For those with detection rates between 50% and 80% (BCEP, BBOEP, BCIPP), concentrations were grouped as ≤ limit of detection (LOD), below the median, and ≥median (Hernandez-Castro et al., 2024). Metabolites detected in fewer than 50% of participants (BMPP, BEHP, DPRP) were dichotomized as non-detected and detected (Hernandez-Castro et al., 2024).

### 2.3. DNA methylation measurement and quality control pipeline

Peripheral blood samples (10 mL) were collected in EDTA tubes (BD# 366643) during the third trimester as previously described ( Mohazzab-Hosseinian et al., 2024 ; Mohazzab-Hosseinian et al., 2023 ). Samples were transported on ice to MADRES laboratory within the Norris Cancer Center, processed within one hour of collection, and centrifuged to separate plasma. DNA was extracted from peripheral blood cells using the AllPrep DNA kit (Qiagen), and plasma aliquots were stored at −20 °C. Bisulfite conversions were performed using the EZ DNAm Kit (Zymo Research) in batches, and DNAm was profiled using the Illumina Infinium HumanMethylationEPIC (850 K) assay according to the manufacturer’s protocol (N = 175).

We followed a standard DNAm preprocessing and quality control protocol as illustrated in Fig. S2 using minfi (version 3.2.1) ( Aryee et al., 2014 ). Initial sample and probe quality were evaluated using detection P-values calculated by the detectionP function ( Aryee et al., 2014 ). A total of 1596 probes with detection P-values >0.01 were removed from the dataset ( Fig. S2 ). Additionally, 26,407 probes identified with cross-reactive mapping issues were excluded based on the list published by Zhou et al while other probes near SNPs were flagged ( Zhou et al., 2017 ). At the sample level, we checked and flagged samples with low median methylated signal intensity, and conducted sex discrepancy checks ( Aryee et al., 2014 ). A total of 837,856 probes and 175 samples were included in the following quality control and downstream analysis ( Fig. S2 ). Background correction and dye-bias normalization were accomplished using preprocessNoob ( Triche et al., 2013 ). To account for population structure and cell heterogeneity, genetic ancestry principal components (PCs) were inferred from DNAm data using EPISTRUCTURE ( Rahmani et al., 2017 ) and cell composition was estimated via ReFACTor ( Rahmani et al., 2016 ) using the GLINT (version 1.03) ( Rahmani et al., 2017 ). Surrogate variable analysis (SVA), a statistical method used to account for hidden and unmeasured sources of variation in high-dimensional data, was applied to identify and estimate batch effect surrogate variables and other unknown sources of variation ( Leek et al., 2012 ) using the same model as EWAS. All downstream analyses were conducted using DNAm M–values, adjusting for ancestry principal components (PC1–6), cell composition principal components (PC1–2), and surrogate variables (SV1–6). The selected ancestry and cell composition PCs were chosen to capture the major sources of variation in population structure and estimated cell composition, respectively, with PC1–6 explaining approximately 76% of the variance in ancestry and PC1–2 explaining approximately 81% of the variance in cell composition ( Fig. S3 ). Surrogate variables were estimated using the sva method with the ancestry PCs, cell composition PCs, and other covariates included as adjustment covariates to capture residual unmeasured variation. The number of SVs was estimated in a data-driven manner using the sva method ( Leek et al., 2012 ).

### 2.4. Sociodemographic and clinical variables

Sociodemographic and clinical data were obtained from interviewer-administered questionnaires throughout pregnancy and prenatal medical records abstracted after childbirth. Confounders were selected based on previous literature and a Directed Acyclic Graph (DAG) (Hernandez-Castro et al., 2024). The DAG used in the present study is provided in the Supplementary Materials ( Fig. S4 ). Maternal age (continuous years), household income (<$30,000 vs. ≥$30,000), and smoking during pregnancy were collected from prenatal questionnaires. Season of sample collection and gestational age at sample collection (weeks) were derived from sampling dates. Pre-pregnancy BMI (kg/m 2 ) was calculated using self-reported pre-pregnancy weight and measured height at a study visit. Pregnancy complications such as hypertensive disorders of pregnancy were extracted from medical records.

### 2.5. Statistical analyses

The analytical pipeline included single-site EWAS, differentially methylated region (DMR) analysis, functional enrichment, methylation age acceleration analysis and mixture analyses. Primary association analyses were conducted using linear regression models. Models were adjusted for maternal age, gestational age, study site, smoking during pregnancy, household income, season of sample collection, pre-pregnancy BMI, hypertensive disorders of pregnancy, ancestry principal components (PC1–6) (see Methods 2.3 ), cell composition principal components (PC1–2) (see Methods 2.3 ), and surrogate variables (SV1–6) (see Methods 2.3 ), where applicable, as informed by a DAG ( Fig. S4 ). Multiple testing was controlled using Bonferroni correction. Suggestive EWAS hits were defined as CpG sites with P-values < 1 × 10 −6 . Suggestive DMRs were defined as regions meeting an FDR < 0.05 threshold and were used exclusively for pathway enrichment analyses.

#### 2.5.1. Epigenome-wide association studies (EWASes) for each of the nine OPE metabolites

EWASes were independently conducted to identify significant CpG sites associated with each of the nine OPE metabolites. Models were adjusted for the covariates described above (see Methods 2.5 ). Genomic inflation was evaluated and corrected using the Bayesian Adjustment for Confounding and Overdispersion (BACON) method ( van Iterson et al., 2017 ), which estimates the empirical null distribution to correct for both bias and inflation. To correct for multiple testing, we applied the Bonferroni threshold (0.05/837,856 = 5.97 × 10 −8 ) for significance and sites with P-values below 1 × 10 −6 were discussed as suggestive. Gene annotations and genomic region annotations (CpG island, shore, shelf, and open sea) were obtained using IlluminaHumanMethylationEPICanno.ilm10b2.hg19 ( Hansen, 2016 ) in the minfi package ( Aryee et al., 2014 ). Gene annotations were based on the Illumina EPIC array manifest, which maps CpG sites to genes within 1500 bp (TSS1500) or 200 bp (TSS200) upstream of the transcription start site, the 5′UTR, first exon, gene body, or 3′UTR. CpG islands were defined as regions with high CpG density, with shores defined as ±2 kb flanking CpG islands and shelves as 2–4 kb from islands. Sensitivity analyses were also conducted by excluding hypertensive disorders of pregnancy from all primary EWAS models to assess the potential for overadjustment. Trend across OPE tertiles was assessed for significant CpGs using linear regression with the exposure tertile modeled as an ordered factor, and the p-value for the linear term was used to evaluate linear trends.

Gene ontology (GO) pathway enrichment analyses were performed using ebGSEA ( Dong et al., 2019 ), which integrates EWAS summary statistics across genomic regions to identify enriched biological pathways while accounting for the correlation structure of CpG sites. Gene sets were obtained from the MSigDB GO Biological Process collections ( Liberzon, 2015 ), and pathways with at least five genes were retained. Statistical significance was determined using a Bonferroni-corrected threshold (P < 6.59 × 10 −6 ).

#### 2.5.2. Differentially methylated regions (DMRs) for each of the nine OPE metabolites

DMRs associated with each of the nine OPE metabolites were identified using DMRcate ( Peters, 2015 ) and validated with dmrff ( Suderman, 2018 ). Significant DMRs were first identified by DMRcate as regions containing at least two CpGs within 1,000 base pairs and meeting the Bonferroni threshold (P < 5.97 × 10 −8 ). To ensure robustness, these DMRs were then cross validated against dmrff results using the same significance threshold, and only regions significant in both methods were retained for further interpretation. Suggestive DMRs were defined as regions identified by DMRcate using FDR < 0.05, and were similarly compared with dmrff outputs with FDR < 0.05. Suggestive DMRs are presented in Table S2 and were only used for pathway enrichment analyses.

To explore biological relevance of suggestive DMRs, transcription factor binding site (TFBS) enrichment analysis ( Lee et al., 2012 ; Lee et al., 2015 ) was performed using ENCODE ChIP-seq binding site annotations ( ENCODE Project Consortium, 2012 ; ENCODE Project Consortium, 2011 ). Transcription factor (TF) binding sites were defined based on UCSC encRegTfbsClustered data ( ENCODE Project Consortium, 2011 ) and restricted to high-confidence regions (score = 1000 and source count ≥2). Enrichment was evaluated by assessing whether DMRs overlapped TF binding sites and by comparing their frequencies to a genomic background defined by all EPIC array loci using Fisher’s exact test ( Lee et al., 2012 ; Lee et al., 2015 ). Statistical significance was determined using a Bonferroni-corrected threshold (P < 2.48 × 10 −4 ).

#### 2.5.3. Methylation age acceleration associated with prenatal OPE exposures

To explore the potential epigenetic aging effects of OPE exposure, we examined associations between urinary concentrations of OPE metabolites and four DNA methylation clocks: Horvath ( Horvath, 2013 ), Hannum ( Hannum et al., 2013 ), Levine PhenoAge ( Levine et al., 2018 ), and DunedinPACE ( Belsky, 2022 ). Epigenetic age acceleration was defined as the difference between DNAm age and chronological age, capturing age acceleration or deceleration, while the DunedinPACE score directly quantifies rate of aging using machine learning models ( Belsky et al., 2022 ). Models were adjusted for the covariates described above (see Methods 2.5 ).

#### 2.5.4. The effect of OPE mixtures on differentially methylated CpG sites, regions and epigenetic age using quantile g-computation

To estimate the effect of combined mixtures of nine OPEs on epigenome and epigenetic age, we used the quantile g-computation ( qgcomp ) ( Keil et al., 2020 ). This method estimates the expected change in the epigenome associated with a one-quantile increase in all OPE exposures, and the proportional contribution of each OPE to the overall effect ( Keil et al., 2020 ). Continuous OPE concentrations were used as inputs, as qgcomp internally assigns exposures into quantiles (q = 4 in our analysis). Due to computational limitations, the OPE mixture analyses were restricted to significant and suggestive CpG sites (P < 1 × 10 −6 ) and significant DMRs (P < 5.97 × 10 −8 ) identified in the previous section.

For each selected CpG site, we fit qgcomp models (q = 4) adjusting for the same covariates as in the EWAS (see Methods 2.5 ). The scaled positive or negative partial effect sizes of each OPE exposure on the epigenome were estimated, which sum to the overall mixture effect ( Keil et al., 2020 ). Confidence intervals of the scaled effect size were estimated by 1,000 bootstrap samples. To estimate the OPE mixture effects on DMRs, qgcomp ( Keil et al., 2020 ) was applied to individual CpG sites for significant DMRs (P < 5.97 × 10 −8 ). Then, we used dmrff ( Suderman et al., 2018 ) to obtain region-level OPE mixture effect estimates by combining CpG-specific mixture effects from qgcomp within each DMR (see Table S3 ), while accounting for the correlation structure among CpGs. Lastly, we also estimated the OPE mixture effect on four different epigenetic aging biomarkers by qgcomp ( Keil et al., 2020 ), adjusting for the same covariates as the epigenetic age analysis.

## 3. Results

### 3.1. Study sample characteristics

Table 1 summarizes the characteristics of the pregnant women in MADRES in the analysis (N = 175, all samples passed QC). The study sample had a mean maternal age of 28.9 years (SD = 6.0), with an average gestational age of 31.7 weeks (SD = 1.9) and an average pre-pregnancy BMI of 28.7 kg/m 2 (SD = 7.1) at sample collection. Nearly half of participants reported an annual household income of less than $30,000 (47.4%), while 23.4% earned $30,000 or more. Most participants did not smoke during pregnancy (98.3%) and 5.7% had a hypertensive disorder of pregnancy. The distribution of quantiles for each OPE is shown in Table 1 . Detection frequencies and distributions of urinary OPE metabolites are presented in Table S1 .

#### Table 1.

Participant characteristics and OPE metabolite distributions (N = 175).

### 3.2. Epigenome-wide associations of each OPE

Given the low correlations among OPE metabolites (r = ~0.2, Fig. S5 ) in the MADRES cohort reported by Hernandez-Castro I et al. (2024) (Hernandez-Castro et al., 2024), we first conducted separate analyses for each OPE and further evaluated their joint effects ( Methods 2.5.4 ). The Q-Q plots for each OPE EWAS showed that lambda values were consistently below 1.08 both before and after BACON adjustment, indicating no inflation for all OPE EWASes ( Fig. S6 ). We also conducted sensitivity analyses excluding hypertensive disorders of pregnancy from all primary EWAS models to address the possibility of overadjustment. Results were highly consistent with the main analyses, and CpG sites meeting our significance threshold remained significant ( Tables S4 – 12 ).

We identified two epigenome-wide significant and four suggestive CpG sites associated with several OPE metabolites during pregnancy after adjusting for confounders including demographics, pregnancy complications, cell types, genetic ancestry and batch effects (see Methods 2.3 ) ( Table 2 , top 100 hits for each OPE are reported in Tables S13 – S21 ). cg09294299 was significantly associated with BCEP exposure (coef = 0.08, P = 2.33 × 10 −8 ; BACON-adjusted P = 1.00 × 10 −9 , Fig. 1 ). Another CpG site, cg13756168 ( ALS2 , which is involved in motor neuron function), showed an epigenome-wide significant association with BDCIPP (coef = 0.14, P = 3.94 × 10 −8 ; BACON-adjusted P = 2.44 × 10 −8 , Fig. 1 ). The methylation intensity at cg13756168 ( ALS2 ) increased with higher urinary BDCIPP levels ( Fig. 2A ; trend-test P = 4.2 × 10 −6 ), and became more pronounced after adjusting for confounders ( Fig. 2B ; trend-test P = 3.3 × 10 −7 ). Although unadjusted methylation intensity at cg09294299 showed no clear association with BCEP, the adjusted methylation levels at cg09294299 revealed a significant positive association with increasing BCEP levels ( Fig. 2C – D ; trend-test P = 6.1 × 10 −8 ).

#### Table 2.

Epigenome-wide significant (Bonferroni-corrected threshold: P < 5.97 × 10 −8 ) and suggestive CpGs (P < 1.0 × 10 −6 ) associated with nine OPE metabolites, and corresponding results from OPE mixture analysis using quantile g-computation. For each CpG, the table reports the exposure (OPE metabolite), chromosome, genomic position (hg19), effect estimate (logFC), raw and BACON-adjusted P-values, genomic context (relation to CpG island), and nearest gene. Mixture model results are based on quantile g-computation across all OPEs. The mixture effect estimate ( Ψ ^ ) represents the overall change in methylation associated with a one-quantile increase in the joint OPE mixture. Due to computational limits, mixture analyses were conducted for the six CpGs reaching epigenome-wide significance or suggestive thresholds. Bold indicates significant results.

#### Fig. 1.

Epigenome-wide association study (EWAS) results for two OPE metabolites in urine (BCEP and BDCIPP). Manhattan plots displaying adjusted (top) and BACON-adjusted P-values (bottom) from the EWAS of BCEP (A) and BDCIPP (B). Each dot represents an individual CpG site, plotted by chromosomal position along the x-axis and −log10(P-value) of EWAS along the y-axis. The top panels show the adjusted P-values, while the mirrored bottom panels show BACON-adjusted P-values to account for inflation. Epigenome-wide significance thresholds (P < 5.97 × 10 −8 ) are marked by horizontal red lines. Notably, cg09294299 and cg13756168 (ALS2) reached epigenome-wide significance in association with BCEP and BDCIPP, respectively. (For interpretation of the references to colour in this figure legend, the reader is referred to the web version of this article.)

#### Fig. 2.

The methylation levels of two epigenome-wide significant CpG sites were linearly associated with levels of the corresponding OPE metabolites. (A–B) Methylation levels at cg13756168 and corresponding BDCIPP metabolites level in urine; (C–D) methylation levels at cg09294299 and corresponding BCEP metabolites level in urine. Panels A and C show unadjusted and covariate-adjusted (Panels B and D) methylation beta values at two significant CpG sites by tertiles of OPE metabolites. P-values reflect overall group differences using trend tests. A clearer exposure-dependent trend is observed after covariate adjustment.

CpGs were also suggestively associated (P < 1.0 × 10 −6 ) with BDCIPP (cg19012384 in PPP1R12A, which is involved in cytoskeletal organization and cell contractility; cg16999677 in ZDHHC11 , which is involved in immune signaling), BBOEP (cg07965110 in RCAN3, which regulates inflammation), DNBP + DIBP (cg04166638 in AZI1 , which is related to cilia function and immunity) ( Table 2 ). Most of these associations became statistically stronger after BACON adjustment ( Table 2 ); for example, the P-value for cg04166638 (DNBP + DIBP) improved from 4.82 × 10 −7 to 8.71 × 10 −8 , approaching the epigenome-wide significance threshold (P < 5.97 × 10 −8 ) ( Table 2 ).

To explore the biological relevance of OPE-associated CpG sites, we performed gene set enrichment analyses (GSEA) on EWAS results for each OPE metabolite ( Table S22 ). Neurogenesis was the most consistently enriched pathway, reaching significance for five of the nine OPE metabolites (BBOEP, BCEP, BEHP, DNBP + DIBP, and DPHP; all P < 5.50 × 10 −6 ). Related neurodevelopmental terms, including generation of neurons (BCEP, BEHP, DNBP + DIBP, DPHP; all P < 3.24 × 10 −6 ), central nervous system development (BCEP, DNBP + DIBP; both P < 3.16 × 10 −6 ), neuron migration (BCEP; P = 4.84 × 10 −6 ), and neuron development (DPHP; P = 1.29 × 10 −7 ), were also significantly enriched. Beyond neurodevelopment, GSEA results implicated pathways related to cell survival and stress response. Apoptotic process was enriched across BCEP, DNBP + DIBP, and DPRP (all P < 5.28 × 10 −7 ), and regulation of programmed cell death was shared between DNBP + DIBP and DPRP (both P < 1.75 × 10 −7 ). Cellular response to stress was enriched for both BDCIPP and DNBP + DIBP (both P < 3.27 × 10 −7 ), while response to oxygen-containing compound (P = 6.77 × 10 −7 ) and response to hormone (P = 3.64 × 10 −7 ) were also enriched for DNBP + DIBP, pointing to potential oxidative stress and endocrine-related mechanisms. Transcriptional regulation was another shared theme: negative regulation of nucleobase-containing compound metabolic process was enriched for BCEP, BDCIPP, DNBP + DIBP, and DPRP (all P < 4.68 × 10 −6 ).

### 3.3. Joint effect of OPE mixtures on top CpG sites

We further evaluated the joint effect of OPE mixtures ( Table 2 , Fig. 3 ) on these six CpG sites (P < 1.0 × 10 −6 ) by using quantile g-computation ( qgcomp ) ( Keil, 2020 ). Notably, five CpG sites were statistically significant in the mixture analysis. A one-quantile increase in all OPE metabolites was associated with a 0.07 unit increase in methylation M–value (ψ = 0.07, P < 0.01) at cg09294299, which was also significant in the BCEP single-exposure model. Similarly, increases of 0.12 (ψ = 0.12, P < 0.01) and 0.06 (ψ = 0.06, P = 0.0381) in methylation M–values were observed at cg13756168 ( ALS2 ) and cg19012384 ( PPP1R12A ), respectively, both associated with BDCIPP. In contrast, a one-quantile increase in all OPE metabolites was associated with a 0.38 decrease in methylation M–value (ψ = −0.38, P < 0.01) at cg04166638 ( AZI1 ), which was also borderline significant in the DNBP + DIBP model, and a 0.36 decrease was found (ψ = −0.36, P = 0.0237) at cg16999677 ( ZDHHC11 , associated with BDCIPP), corresponding to hypomethylation. The directions of these effects were consistent with those observed in the corresponding single-exposure models ( Table 2 ).

#### Fig. 3.

OPE mixture–significant CpGs and component-specific contributions. Panel A: Six mixture models corresponding to CpG sites that were epigenome-wide significant or suggestive (P < 1 × 10 −6 ) in single-exposure EWAS analyses. Each model shows the association between methylation m-values and prenatal exposure to the mixture of all OPE metabolites. The mixture effect estimate represents the percent change in methylation m-value per one-quantile increase in all OPEs, derived from quantile g-computation (qgcomp). Positive estimates indicate hypermethylation, whereas negative estimates indicate hypomethylation associated with OPE mixture exposure. Panel B: The scaled effect size of each OPE to significant CpG sites in the methylation-OPE mixture analysis. 95% confidence intervals (CIs) obtained from 1,000 bootstrap iterations.

We estimated the contribution of each OPE on the joint effect of all OPEs to these CpG sites by qgcomp ( Keil, 2020 ). As expected, BCEP contributed most (scaled effect size = 0.05, P < 0.01) among all OPEs to the hypermethylation of cg09294299, while BCIPP also showed borderline-significant contribution (scaled effect size = 0.02, P = 0.0634, Fig. 3B ). The joint effect of OPE mixtures on the hypermethylation of cg13756168 ( ALS2 ) was mostly driven by BDCIPP, consistent with the single OPE EWAS analyses. A similar pattern was observed at cg16999677 ( ZDHHC11 ), mostly driven by BDCIPP ( Fig. 3B ). Interestingly, BDCIPP (scaled effect size = 0.05, P < 0.01) and BMPP (scaled effect size = − 0.03, P = 0.0465) exhibited opposing contributions to the hypermethylation of cg19012384 ( PPP1R12A ), while both DNBP + DIBP (scaled effect size = − 0.22, P < 0.01) and BCEP (scaled effect size = − 0.13, P = 0.0274) were significant contributors to the hypomethylation of cg04166638 ( AZI1 ) ( Fig. 3B ). While these results are mostly aligned with single-exposure EWAS analyses, the OPE mixture analysis suggests that some OPEs synergistically work together on the epigenome.

### 3.4. Differentially methylated regions of each OPE

Six DMRs were identified by both DMRcate and dmrff at the Bonferroni-corrected significance threshold. One of the six overlapping DMRs was associated with both BBOEP and BMPP exposures corresponding to a shared region on chromosome 8 annotated to RP11–661A12.5 (a non-coding RNA) ( Table 3 , Fig. 4A ). For BBOEP, an overlapping DMR was annotated to NNAT / BLCAP (neural development) on chromosome 20 with 42 CpGs, showing hypermethylation (P = 4.80 × 10 −28 , Table 3 , Fig. 4B ). Two DMRs were significantly associated with BDCIPP. One was located on chromosome 17 and mapped to the SLFN12 (epithelial differentiation), containing 14 CpG sites (P = 4.63 × 10 −14 ). Another DMR, annotated to ZDHHC11 (immune signaling) on chromosome 5, included 4 CpG sites (P = 1.42 × 10 −12 , Table 3 ). Notably, ZDHHC11 was also identified in BDCIPP EWAS results. Among the other overlapping DMRs, a region on chromosome 6 annotated to POU5F1 (stem cell pluripotency) exhibited hypomethylation in association with BEHP (meanDiff = −0.0384, P = 2.74 × 10 −20 ), while another BEHP-associated region on chromosome 12 was annotated to PLA2G1B (lipid metabolism and inflammation) showing the opposing hypermethylation pattern (meanDiff = 0.0220, P = 4.26 × 10 −14 , Table 3 , Fig. 4 ).

#### Table 3.

Differentially methylated regions (DMRs) associated with nine OPE metabolites identified by DMRcate and validated by dmrff (Bonferroni significant). The table presents DMRs detected using DMRcate that surpassed the Bonferroni threshold (P < 5.97 × 10 −8 ) and were also significant in dmrff analysis, ensuring robust detection. For each DMR, results include genomic location (chromosome, start, end, width), number of CpGs, Fisher-adjusted P-value, maximum and mean methylation differences, and nearest gene(s).

#### Fig. 4.

Significant DMRs Associated with Prenatal OPE Exposure Identified by DMRcate and dmrff . Each plot displays chromosomal location, annotated genes (orange boxes), CpG sites (green ticks), and methylation patterns across exposure groups. Purple bars indicate the DMRs. Lines represent covariate-adjusted methylation beta-values across CpGs by exposure categories (e.g., ≤LOD, medium, high). These regions illustrate coordinated methylation changes linked to BBOEP, BMPP, BDCIPP, and BEHP exposures. (For interpretation of the references to colour in this figure legend, the reader is referred to the web version of this article.)

The biological relevance of DMRs was further supported by TF enrichment analysis ( Fig. 5 , Table S23 ). DMRs with FDR < 0.05 were included for each OPE: 24 for BBOEP, 16 for BCEP, 27 for BCIPP, 38 for BDCIPP, 20 for BEHP, 15 for BMPP, 17 for DNBP + DIBP, 18 for DPHP, and 31 for DPRP ( Table S2 ). TFBS enrichment analysis identified 83 unique TFs whose binding sites were significantly overrepresented among suggestive DMRs across nine OPE metabolites (P < 2.48 × 10 −4 ; Table S23 ). BDCIPP was associated with the most enriched TFs (31), followed by BCIPP (27), BCEP (22), and DNBP + DIBP (16), while BEHP and BMPP had the fewest (4 each). Eleven TFs were shared across three or more OPEs ( Fig. 5 ). POLR2A that encodes core RNA polymerase II subunit, was the most broadly shared (BBOEP, BCEP, BDCIPP, DPHP, DNBP + DIBP; all P < 1.75 × 10 −5 ). EZH2 that encodes a histone H3K27 methyltransferase (BCEP, BCIPP, DPHP, BEHP; all P <9.51 × 10 −7 ), and CHD1 encoding chromatin remodeling factor (BCEP, BCIPP, BMPP, DPRP; all P < 7.08 × 10 −6 ), were each shared across four OPEs. BCEP and BCIPP showed the strongest co-enrichment, sharing histone-modifying enzymes encoded by EHMT2 (H3K9 methyltransferase; also shared with BDCIPP; all P < 3.13 × 10 −9 ), which had the highest fold enrichment of all TFs (43.4 for BCEP), FOXK2 , and ATF7 (both also shared with DPRP). RNF2 (Polycomb-associated ubiquitin ligase; BCIPP, BEHP, DNBP + DIBP; all P < 5.30 × 10 −7 ) and TRIM28 (epigenetic corepressor; BCEP, BCIPP, DNBP + DIBP; all P < 4.99 × 10 −6 ) were also shared across multiple OPEs. Stress-responsive ATF / CREB family members ATF7 (BCEP, BCIPP, DPRP; all P < 4.42 × 10 −11 ) and ATF3 (BDCIPP, BCIPP, DPRP; all P < 6.92 × 10 −5 ) were also enriched. Several of the most broadly shared TFs have established roles in neurodevelopmental epigenetic regulation and inflammatory signaling, as discussed below.

#### Fig. 5.

Significant Transcription Factor Enrichment at Suggestive DMRs across OPEs. Only TFs that were significantly enriched (Bonferroni-corrected threshold P < 2.48 × 10 − 4 ) in at least three OPEs are shown. TFs are ordered by the number of OPEs in which they are significantly enriched (frequency), and secondarily by enrichment strength. Each row represents a TF and each column represents an OPE. Dot size indicates fold enrichment, and color represents P-value.

### 3.5. Joint effect of OPE mixtures on top DMRs

We further investigated the joint effect of OPE mixtures on the six significant DMRs identified in the previous section (P < 5.97 × 10 −8 , Fig. 6 ). We first evaluated the OPE mixture effect on each CpG site within the significant DMRs, and then applied dmrff ( Suderman, 2018 ) to obtain region-level mixture effect estimates (see Methods 2.5 ). As shown in Fig. 6 , most CpG sites across the six DMRs did not show statistically significant mixture effects at the individual-site level, and consequently, no significant region-level mixture effects were detected for these DMRs. However, within DMR5 ( POU5F1 ; chr6:31148332–31148748, 16 CpGs), dmrff identified a sub-region of 9 contiguous CpGs (chr6:31148463–31148657) with a suggestive region-weighted mixture effect estimate of − 2.33 (P = 0.016, adjusted P = 0.119, Fig. 6 ), indicating that a one-quantile increase in overall OPE exposure was associated with coordinated hypomethylation across this sub-region. Consistent negative mixture effect estimates were also observed at most individual CpG sites within DMR5 ( Fig. 6 ). This sub-region was located near the downstream end of POU5F1 and overlapped the 3′ end of PSORS1C3 .

#### Fig. 6.

CpG-level mixture effect trend plots within previously identified DMRs, showing the estimated mixture effect size ( Ψ ^ ) and 95% confidence intervals for each CpG site within each region. The highlighted region on chromosome 6 (chr6:31148332–31148748) exhibited a borderline significant DMR-level mixture effect, with several CpGs showing consistent negative estimates. The embedded table summarizes the region-wide statistics for this DMR, including the number of CpGs, region-wide effect size of OPE mixture on DMR, standard error (SE), Z-score, and P-values.

### 3.6. Methylation age acceleration by OPEs and their mixtures

Higher BCEP levels were significantly associated with increased DunedinPACE age acceleration (coef = 0.02, P = 0.027, Table 4 ). As shown in Fig. S7 , participants with higher BCEP exposure (0.04–1.05 ng/mL or ≥1.05 ng/mL) had significantly higher adjusted DunedinPACE scores compared to those with levels below the limit of detection. Detectable BMPP levels were significantly associated with lower Horvath methylation age acceleration (coef = − 1.76, P = 0.010, Table 4 ) while negative associations were also observed for Levine PhenoAge age acceleration measure (coef = − 1.55, P = 0.0679) and DunedinPACE age acceleration score (coef = − 0.02, P = 0.0779) with borderline associations. Detectable BEHP levels were significantly associated with lower Levine PhenoAge acceleration (coef = − 2.08, P = 0.0186). No significant relationships were observed for the remaining OPEs and methylation age acceleration measures.

#### Table 4.

Adjusted multiple linear regression coefficient estimates and P-values for associations of selected OPE metabolites and OPE mixture with four epigenetic age acceleration measures in maternal blood at the third trimester. The table presents results from adjusted multiple linear regression models examining the associations of significant OPE metabolites (BCEP, BEHP, BMPP) and the OPE mixture (quantile g-computation) with four DNA methylation age acceleration measures (Horvath, Hannum, Levine PhenoAge, and DunedinPACE). Models were adjusted for the same covariates as the main models. Only OPE metabolites with at least one significant association (P < 0.05) are shown.

None of the overall effects of OPE mixtures on methylation age acceleration scores reached statistical significance ( Table 4 ). The lack of significance may reflect the heterogeneous directions of individual OPE associations with different epigenetic clocks. For example, BCEP was positively associated with age acceleration using DunedinPACE score, while the negative associations were found between BEHP and Levine methylation age acceleration score, and between BMPP and Horvath methylation age acceleration score ( Table 4 ).

### 3.7. Comparison of OPE EWASes between maternal blood and offspring’s cord blood

Two recent studies also examined prenatal OPE exposure in relation to cord-blood DNA methylation ( Schrott et al., 2025 ; Mendy et al., 2025 ). Mendy et al. conducted an OPE EWAS on cord blood using the EPIC array among 252 pregnant women in the Health Outcomes and Measures of Environment (HOME) Study. They quantified four OPEs in house dust and three urinary OPE metabolites (BCEP, BDCIPP, and DPHP) during the second trimester. They identified a DMR (chr6: 31148332–31148748) near POU5F1 associated with prenatal BDCIPP exposure ( Mendy, 2025 ). Notably, we also found this exact DMR near POU5F1 in maternal blood associated with BEHP and suggestively associated with the overall OPE mixture ( Table 3 ; Fig. 4 ), suggesting a potentially inherited methylated region in response to prenatal OPE exposure. Mendy et al. identified a differentially methylated site at cg12796841 associated with tris(1,3-dichloroisopropyl) phosphate (TDCIPP) measured in dust, but not with its main metabolite in urine, BDCIPP ( Mendy, 2025 ). cg12796841 was not epigenome-wide significant in our analysis of OPE metabolites in urine (MADRES P = 0.1127, ECHO FDR P = 0.01). The full list of CpG sites of the OPE EWAS in cord blood is not available ( Mendy, 2025 ). Schrott et al. conducted the study within the Environmental influences on Child Health Outcomes (ECHO) Cohort, including 736 samples from seven sites. Their study measured five OPE biomarkers in maternal urine during the second and third trimester and assessed DNA methylation in cord blood, primarily using 450 K array ( Schrott, 2025 ). No epigenome-wide significant CpGs were identified in their study. We compared the overlapping CpG sites in Tables S24 – S28 . Since the CpG coverage differed substantially between EPIC and 450 K arrays, we could not find some of our top CpG sites in their results. Comparing the BCEP EWAS results in our maternal blood samples in MADRES and cord blood samples in ECHO, the highest-ranked overlapping CpG (cg17239923) showed a P-value of 1.32 × 10 −5 in our analysis, but a P-value of 0.4596 in ECHO; for BDCIPP EWAS, the top overlapping significant CpG (cg05711842) appeared at P = 1.52 × 10 −6 in our analysis and 0.7833 in ECHO. Only one suggestive CpG for BBOEP EWAS in MADRES (cg07965110) was presented in ECHO’s dataset and it was not significant (ECHO P = 0.8562). Furthermore, no DMRs were shared between the two cohorts.

## 4. Discussion

In this study, we examined associations between prenatal exposure to OPE flame retardants and maternal DNA methylation during pregnancy using both single-metabolite and mixture-based approaches. We identified CpG sites and DMRs associated with multiple urinary OPE metabolites and their mixtures. Annotated genes were involved in neuronal maintenance, immune regulation, and cellular signaling, and these associations were further supported by pathway enrichment evidence.

Our mixture analyses revealed synergistic effects of multiple OPEs on CpG sites and DMRs identified in single-exposure analyses. As expected, results from single OPE analyses were largely consistent with those from the OPE mixtures. The epigenome-wide significant signals in single metabolite analyses, cg09294299 (associated with BCEP exposure) and cg13756168 ( ALS2 , associated with BDCIPP exposure), also remained significant in the mixture models, with the mixture effects at these two sites primarily driven by BCEP and BDCIPP, respectively. The exposure to BDCIPP was also reported to be associated with global hypomethylation in cord blood, although no specific genes were identified ( Schrott et al., 2025 ). ALS2 plays a key role in motor neuron maintenance and is implicated in neurodegenerative diseases. The CpG site cg04166638 exhibited hypomethylation in response to combined OPE exposures, primarily driven by both DNBP + DIBP and BCEP, while the association between cg04166638 and DNBP + DIBP approached epigenome-wide significance ( AZI1, P = 8.71 × 10 −8 ). AZI1 encodes a centrosomal protein involved in ciliogenesis and innate immune signaling through the STING–TBK1 pathway. Its role in ciliary and Hedgehog signaling also connects AZI1 to neurodevelopmental and neuroinflammatory regulation ( Renaud et al., 2023 ; Silva et al., 2016 ).

Additional suggestively associated CpG sites further support immune and inflammatory biological pathways, mapping to genes such as ZDHHC11 (BDCIPP), PPP1R12A (BDCIPP), RCAN3 (BBOEP). Among them, CpG annotated to ZDHHC11 and PPP1R12A also show significant association with OPE mixture. Notably, ZDHHC11 , which is also annotated to significant DMRs, encodes a palmitoyltransferase essential for immune signaling. Given that related family members like ZDHHC13 regulate mitochondrial function and liver metabolism, altered expression or activity of ZDHHC11 may also contribute to hepatic responses to toxicant exposure ( Shen et al., 2017 ). Supporting this, OPE exposure has been shown to alter liver cell phenotype and function in human HepG2 ( Yu et al., 2024 ). PPP1R12A , which encodes a myosin phosphatase subunit involved in cytoskeletal regulation, has also been linked to neurodevelopmental processes and brain malformations ( Hughes et al., 2020 ; Alkhunaizi and Chitayat, 1993 ). RCAN3 (BBOEP) modulates calcineurin-dependent inflammatory pathways and may respond to oxidative stress regulation, a key mechanism underlying OPE toxicity ( Chen et al., 2019 ; Yao et al., 2021 ).

GSEA of single-site EWAS results provided pathway-level evidence that complements the above findings. Neurogenesis pathway was enriched for five of the nine OPE metabolites in GSEA, making it the most recurrent signal. This finding is consistent with our EWAS results showing hits at neurodevelopment-related genes such as ALS2 , AZI1 , and PPP1R12A . It also aligns with experimental evidence that multiple OPEs can disrupt neural cell proliferation, differentiation, and neurotransmitter signaling in rodent and zebrafish models ( Hogberg et al., 2021 ; Dishaw et al., 2014 ). Enrichment of apoptotic process, cellular response to stress, and response to oxygen-containing compound across multiple OPEs is consistent with in vitro findings that OPEs induce oxidative stress and apoptosis via mitochondrial dysfunction and p53-dependent cascades, and with epidemiological evidence linking prenatal OPE exposure to oxidative damage and endocrine disruption ( Yao et al., 2021 ; Meng et al., 2022 ; An et al., 2016 ). These stress and apoptotic pathways are closely tied to inflammatory and immune signaling, aligning with the immune-modulatory genes identified in EWAS, including ZDHHC11 , RCAN3 , and AZI1 .

DMR analyses provided further support for the involvement of neurodegeneration and immune-related pathways associated with prenatal OPE exposure, consistent with the known endocrine-disrupting and neurotoxic potential of OPEs ( Meeker and Stapleton, 2010 ; Vuong et al., 2020 ; Rojas et al., 2025 ; Dishaw et al., 2014 ). Identified regions included BEHP-associated hypomethylation at POU5F1 , a pluripotency regulator critical for stem-cell maintenance and neural differentiation, and previously implicated in pollutant-induced epithelial-mesenchymal transition (EMT) processes ( Martín-Leyva et al., 2024 ). Evidence for this region was also shown in our OPE mixture analysis. The HOME study also reported a DMR near POU5F1 in association with BDCIPP ( Mendy et al., 2025 ). As a key regulator of early development, this locus may be sensitive to prenatal OPE exposure. Hypermethylation at PLA2G1B (BEHP) may reflect alterations in lipid metabolism and immune response. Regions annotated to NNAT/BLCAP (BBOEP), which are involved in neuronal growth and apoptosis have shown sensitivity to chemical-induced developmental toxicity ( Joshi et al., 2013 ) and could plausibly contribute to the association between OPE exposure and neurodegeneration ( Rojas et al., 2025 ; Zhao et al., 2022 ). RP11–661A12.5 (associated with BMPP and BBOEP), is a non-coding RNA locus potentially linked to the rate of decline in a cognitive function test called CDR-SB ( _ , Li et al., 2021 ). SLFN12 and ZDHHC11 (BDCIPP) are both connected to immune modulation. SLFN12 has been identified as a potential immunoepigenetic responder, with exon 1 hypermethylation observed in T cells from multiple sclerosis patients ( Rhead et al., 2018 ). Additional evidence from allergen exposure studies also highlights its sensitivity to external immunologic stress ( Tilmisani et al., 2024 ). Given OPE-induced oxidative and immune stress, similar epigenetic modulation of SLFN12 may plausibly occur following prenatal exposure. ZDHHC11 , also identified in single-site EWAS analysis, was independently validated through regional DMR approaches, reinforcing its biological importance.

TF enrichment analysis further emphasizes potential neurological and immune consequences. Among the shared TFs, EZH2 binding sites were enriched in DMRs from four OPEs. EZH2 is the catalytic component of Polycomb repressive complex 2 and a critical regulator of neurogenesis, and studies have shown its loss in neural progenitor cells disrupts the balance between self-renewal and differentiation in the cerebral cortex, impairs neuronal migration and morphogenesis, and reduces adult neurogenesis ( Pereira et al., 2010 ; Zhang et al., 2023 ; Hwang et al., 2014 ). EHMT2 , which showed the highest fold enrichment of all TFs, mediates H3K9 methylation to maintain transcriptional silencing during neural development ( Park et al., 2022 ). The shared enrichment of stress-responsive ATF7 and ATF3 points to a connection between OPE-associated DMRs and inflammatory signaling. ATF7 suppresses innate immunity genes in macrophages, and its disruption establishes long-term epigenetic changes in innate immunological memory ( Yoshida et al., 2015 ). ATF3 functions as a hub of the cellular stress-response network, linking oxidative stress, Toll-like receptor (TLR) signaling, and NF-κB-mediated inflammatory cytokine production, and has been implicated in neuroinflammatory responses following acute brain injury ( Hai et al., 2010 ; Liu et al., 2024 ; Li et al., 2023 ).

We found that individual OPE metabolites exhibited heterogeneous associations with DNA methylation age acceleration across the four clocks examined. Higher BCEP levels were significantly associated with increased DunedinPACE acceleration, whereas detectable BMPP levels were linked to lower Horvath age acceleration and detectable BEHP levels were also significantly associated with lower Levine PhenoAge acceleration, indicating epigenetic age deceleration. Similar inverse associations have been reported for prenatal DEHP exposure, including decreased Horvath age acceleration in children ( Khodasevich et al., 2023 ) and in infant girls ( Merrill et al., 2024 ). While accelerated epigenetic age is typically linked to higher morbidity and mortality ( Faul et al., 2023 ; Yusupov et al., 2023 ), lower epigenetic age acceleration in early life has been interpreted as either developmental deceleration or a younger epigenetic profile ( Merrill et al., 2024 ; Roubinov et al., 2021 ), and our findings extend this pattern to pregnant women, raising the possibility of transplacental implications for offspring. The null results in the OPE mixture analysis for methylation age acceleration likely reflect the offsetting influence of individual metabolites with opposing directions of association, like the conflicts between BCEP, BMPP and BEHP shown in Table 4 , a phenomenon also observed for other chemical classes such as heavy metals ( Dutta et al., 2023 ).

To contextualize our findings, we compared them with OPE EWASes in cord blood ( Schrott et al., 2025 ; Mendy et al., 2025 ). The lack of consistent signals across these studies is not unexpected, given substantive methodological and biological differences between maternal whole blood and newborn cord blood. These tissues differ markedly in cellular composition and methylation architecture, and cross-tissue concordance for environmentally responsive CpG sites is generally low ( Bakulski et al., 2016 ; Jones et al., 2025 ; Kang et al., 2017 ). Second, CpG coverage varied greatly across studies, as ECHO conducted a meta -analysis across 27 K, 450 K and EPIC arrays, whereas our analyses used the EPIC platform exclusively. Many of our leading CpG sites were not included in the ECHO testing set ( Supplemental File 1 ). In addition, biological factors also likely play a role. Recent evidence indicates that only a small proportion of CpG sites show parent-offspring resemblance independent of genetic variants, and most intergenerational methylation patterns do not follow classical Mendelian transmission ( Zhang and Sirard, 2021 ; Díez-Villanueva et al., 2023 ). These non-Mendelian inheritance features, together with the difference in the exposure to the outcome window (pregnancy versus birth), provide a biological basis for the discrepancies observed across cohorts.

To the best of our knowledge, this study is one of the first comprehensive epigenetic studies to investigate the association between prenatal OPE exposure and maternal DNA methylation, extending prior work that focused mainly on fetal epigenetic changes ( Chen et al., 2024 ; Schrott et al., 2025 ). We comprehensively assessed the associations of nine OPE metabolites and their overall mixture effects at both the CpG-site and region levels across the epigenome, and further assessed the underlying biological pathways and their effect on the DNA methylation age acceleration. We adopted several methods to enhance reliability of our findings, including the use of BACON to adjust for inflation in EWAS, and the use of both DMRcate and dmrff to validate DMR results. We also used quantile-based g-computation for OPE mixture effects to enhance the robustness and interpretation of our findings. The direct measurement of OPE metabolites in urine samples instead of house dust also makes the results more directly reflect human exposure and health ( Foster et al., 2024 ). Importantly, our study involved a predominantly Hispanic, low-income population – a highly vulnerable group that faces elevated environmental hazards but is underrepresented in research.

We acknowledge several limitations in our study. Our study sample size is relatively small (N = 175), which limits the statistical power to detect differences in methylation or methylation age acceleration ( Mansell et al., 2019 ). The measurement of DNA methylation in blood and OPE metabolites in urine only during the third trimester may not represent the full trajectory of epigenetic changes across the prenatal period. We also acknowledge that categorizing OPE concentrations instead of continuous measures may result in some loss of information, though this approach was particularly important for metabolites with low detection frequencies to reduce measurement error (Hernandez-Castro et al., 2024). Future studies with larger cohorts are needed to confirm these associations, and longitudinal designs with repeated measurements across pregnancy would help identify critical windows of epigenetic vulnerability.

In summary, these findings suggest that prenatal OPE exposure is associated with epigenomic changes in maternal blood. Differential DNA methylation can lead to differences in gene expression and downstream biological pathways related to neuronal degeneration, inflammation, immune response and cell signaling. Larger studies need to be conducted to replicate our findings, to disentangle the biological mechanisms of OPEs and to investigate whether these will lead to adverse pregnancy and birth outcomes.

## Supplementary Material

## Acknowledgements

We sincerely thank the participating families, as well as the nurses, midwives, physicians, and staff at each study site, for their invaluable contributions to the MADRES Study (IRB number: HS-15–00498).

### Funding sources

This research was supported by NIH grants P50MD015705, P50ES026086, UH3OD023287, P30ES007048, and the Environmental Protection Agency Grant (83615801). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript.

## Appendix A. Supplementary data

The supplementary data includes additional tables describing urinary OPE metabolite distributions, DMR and mixture analysis results, EWAS sensitivity analyses, top EWAS CpG sites for each OPE metabolite, pathway and transcription factor enrichment analyses, and cross-study comparisons with prior cord-blood OPE EWAS findings.

Supplementary data to this article can be found online at https://doi.org/10.1016/j.envint.2026.110393 .

## Footnotes

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

CRediT authorship contribution statement

Wanyi Tang: Writing – review & editing, Writing – original draft, Visualization, Formal analysis, Data curation. Helen Foley: Resources, Investigation, Data curation. Xiaoran Yang: Data curation. Sahra Mohazzab-Hosseinian: Investigation, Data curation. Tingyu Yang: Investigation, Data curation. Ixel Hernandez-Castro: Data curation. Kurunthachalam Kannan: Investigation. Yijin Xiang: Methodology, Formal analysis. Huaiyu Mi: Methodology, Conceptualization. Joseph Wiemels: Writing – review & editing. Juan Pablo Lewinger: Methodology. Kimberly Siegmund: Writing – review & editing, Methodology. Theresa Bastain: Writing – review & editing, Conceptualization. Carrie Breton: Writing – review & editing, Supervision, Conceptualization. Chang Shu: Writing – review & editing, Supervision, Methodology, Conceptualization.

## Data availability

The data that has been used is confidential.

## References

- Aimuzi R, Xie Z, Qu Y, Jiang Y, Luo K, 2023. Associations of urinary organophosphate esters metabolites and diet quality with nonalcoholic/metabolic dysfunction-associated fatty liver diseases in adults. Ecotoxicol. Environ. Saf. 254, 114720. [ DOI ] [ PubMed ] [ Google Scholar ]

- Alkhunaizi E, Chitayat D, 1993. PPP1R12A-related urogenital and/or brain malformation syndrome. GeneReviews( ® ). University of Washington, Seattle, Seattle (WA). [ PubMed ] [ Google Scholar ]

- Ames JL, et al. , 2025. Exposure to organophosphate ester flame retardants and plasticizers during pregnancy and autism-related outcomes in the ECHO Cohort. Environ. Health Perspect. 10.1289/EHP16177. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- An J, et al. , 2016. The cytotoxicity of organophosphate flame retardants on HepG2, A549 and Caco-2 cells. J. Environ. Sci. Health A Tox. Hazard. Subst. Environ. Eng
51, 980–988. [ DOI ] [ PubMed ] [ Google Scholar ]

- Aryee MJ, et al. , 2014. Minfi: a flexible and comprehensive bioconductor package for the analysis of Infinium DNA methylation microarrays. Bioinformatics
30, 1363–1369. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Bakulski KM, et al. , 2016. DNA methylation of cord blood cell types: applications for mixed cell birth studies. Epigenetics
11, 354–362. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Bastain TM, et al. , 2019. Study design, protocol and profile of the maternal and developmental risks from environmental and social stressors (MADRES) pregnancy cohort: a prospective cohort study in predominantly low-income hispanic women in urban Los Angeles. BMC Pregnancy Childbirth
19, 189. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Belsky DW, et al. , 2022. DunedinPACE, a DNA methylation biomarker of the pace of aging. Elife
11. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Chen Y, et al. , 2024. Gestational organophosphate esters (OPEs) exposure in association with placental DNA methylation levels of peroxisome proliferator-activated receptors (PPARs) signaling pathway-related genes. Sci. Total Environ. 947, 174569. [ DOI ] [ PubMed ] [ Google Scholar ]

- Chen R, Hou R, Hong X, Yan S, Zha J, 2019. Organophosphate flame retardants (OPFRs) induce genotoxicity in vivo: a survey on apoptosis, DNA methylation, DNA oxidative damage, liver metabolites, and transcriptomics. Environ. Int
130, 104914. [ DOI ] [ PubMed ] [ Google Scholar ]

- Chen G, Jin Y, Wu Y, Liu L, Fu Z, 2015. Exposure of male mice to two kinds of organophosphate flame retardants (OPFRs) induced oxidative stress and endocrine disruption. Environ. Toxicol. Pharmacol. 40, 310–318. [ DOI ] [ PubMed ] [ Google Scholar ]

- Chupeau Z, et al. , 2025. Early-life exposure to organophosphate esters and child neurodevelopment in the French national birth cohort. Environ. Int. 200, 109558. [ DOI ] [ PubMed ] [ Google Scholar ]

- Cooper E, Covaci A, Van Nuijs A, 2011. Analysis of the flame retardant metabolites bis (1, 3-dichloro-2-propyl) phosphate (BDCPP) and diphenyl phosphate (DPP) in urine using liquid chromatography-tandem mass spectrometry. Anal. Bioanal. Chem. 401, 2123–2132. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Díez-Villanueva A, Martín B, Moratalla-Navarro F, et al. , 2023. Identification of intergenerational epigenetic inheritance by whole genome DNA methylation analysis in trios. Sci. Rep. 13. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Dishaw LV, Hunter DL, Padnos B, Padilla S, Stapleton HM, 2014. Developmental exposure to organophosphate flame retardants elicits overt toxicity and alters behavior in early life stage zebrafish (Danio rerio). Toxicol. Sci. 142, 445–454. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Dishaw LV, Macaulay LJ, Roberts SC, Stapleton HM, 2014. Exposures, mechanisms, and impacts of endocrine-active flame retardants. Curr. Opin. Pharmacol. 19, 125–133. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Doherty BT, Hammel SC, Daniels JL, Stapleton HM, Hoffman K, 2019. Organophosphate esters: are these flame retardants and plasticizers affecting children’s health?
Curr. Environ. Health Rep. 6, 201–213. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Dong D, Tian Y, Zheng SC, Teschendorff AE, 2019. ebGSEA: an improved gene set enrichment analysis method for epigenome-wide-association studies. Bioinformatics
35, 3514–3516. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Dutta S, Goodrich JM, Dolinoy DC, Ruden DM, 2023. Biological aging acceleration due to environmental exposures: an exciting new direction in toxicogenomics research. Genes (Basel)
15. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- ENCODE Project Consortium, 2011. A user’s guide to the encyclopedia of DNA elements (ENCODE). PLoS Biol. 9, e1001046. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- ENCODE Project Consortium, 2012. An integrated encyclopedia of DNA elements in the human genome. Nature
489, 57–74. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Faul JD, et al. , 2023. Epigenetic-based age acceleration in a representative sample of older Americans: Associations with aging-related morbidity and mortality. PNAS
120, e2215840120. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Foster SA, et al. , 2024. Organophosphate ester flame retardants and plasticizers in house dust and mental health outcomes among Canadian mothers: a nested prospective cohort study in CHILD. Environ. Res. 240, 117451. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Fu J, et al. , 2023. Source identification of organophosphate esters through the profiles in proglacial and ocean sediments from NY-Ålesund, the Arctic. Environ. Sci. Technol. 57, 1919–1929. [ DOI ] [ PubMed ] [ Google Scholar ]

- Genomic and Epigenomic Biomarkers of Toxicology and Disease. (John Wiley & Sons, Nashville, TN, 2022). doi: 10.1002/9781119807704. [ DOI ] [ Google Scholar ]

- Glazer L, et al. , 2018. Developmental exposure to low concentrations of organophosphate flame retardants causes life-long behavioral alterations in zebrafish. Toxicol. Sci. 165, 487–498. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hai T, Wolford CC, Chang Y-S, 2010. ATF3, a hub of the cellular adaptive-response network, in the pathogenesis of diseases: is modulation of inflammation a unifying component?
Gene Expr. 15, 1–11. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hall AM, et al. , 2023. Gestational organophosphate ester exposure and preschool attention-deficit/hyperactivity disorder in the Norwegian Mother, Father, and Child cohort study. Int. J. Hyg. Environ. Health
248, 114078. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hannum G, et al. , 2013. Genome-wide methylation profiles reveal quantitative views of human aging rates. Mol. Cell
49, 359–367. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hansen KD, 2016. IlluminaHumanMethylationEPICanno.ilm10b2.hg19: Annotation for Illumina’s EPIC Methylation Arrays. [ Google Scholar ]

- Hawkey AB, et al. , 2023. Developmental exposure to the flame retardant, triphenyl phosphate, causes long-lasting neurobehavioral and neurochemical dysfunction. Birth Defects Res. 115, 357–370. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hernandez-Castro I, et al. , 2024. Prenatal exposures to organophosphate ester metabolites and early motor development in the MADRES cohort. Environ. Pollut. 342, 123131. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hernandez-Castro I, et al. , 2024. Organophosphate ester flame retardant chemicals and maternal depression during pregnancy. Environ. Res. 259, 119581. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hoffman K, et al. , 2017. Temporal trends in exposure to organophosphate flame retardants in the United States. Environ. Sci. Technol. Lett
4, 112–118. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hogberg HT, et al. , 2021. Organophosphorus flame retardants are developmental neurotoxicants in a rat primary brainsphere in vitro model. Arch. Toxicol. 95, 207–228. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Horvath S, 2013. DNA methylation age of human tissues and cell types. Genome Biol. 14, R115. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hou R, Xu Y, Wang Z, 2016. Review of OPFRs in animals and humans: Absorption, bioaccumulation, metabolism, and internal exposure research. Chemosphere
153, 78–90. [ DOI ] [ PubMed ] [ Google Scholar ]

- Hughes JJ, et al. , 2020. Loss-of-function variants in PPP1R12A: from isolated sex reversal to holoprosencephaly spectrum and urogenital malformations. Am. J. Hum. Genet. 106, 121–128. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Hwang WW, et al. , 2014. Distinct and separable roles for EZH2 in neurogenic astroglia. eLife
3, e02439. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ingle ME, et al. , 2020. An exploratory analysis of urinary organophosphate ester metabolites and oxidative stress among pregnant women in Puerto Rico. Sci. Total Environ. 703, 134798. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Jones MJ, et al. , 2025. DNA methylation differences between cord and adult white blood cells reflect postnatal immune cell maturation. Commun. Biol. 8, 237. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Joshi N, et al. , 2013. Developmental abnormalities in chicken embryos exposed to N-nitrosoatrazine. J. Toxicol. Environ. Health Part A
76, 1015–1022. [ DOI ] [ PubMed ] [ Google Scholar ]

- Kang J, Lee C-N, Li H-Y, Hsu K-H, Lin S-Y, 2017. Genome-wide DNA methylation variation in maternal and cord blood of gestational diabetes population. Diabetes Res. Clin. Pract. 132, 127–136. [ DOI ] [ PubMed ] [ Google Scholar ]

- Keil AP, et al. , 2020. A quantile-based g-computation approach to addressing the effects of exposure mixtures. Environ. Health Perspect. 128, 47004. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Khodasevich D, et al. , 2023. Associations between prenatal phthalate exposure and childhood epigenetic age acceleration. Environ. Res. 231, 116067. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Kim J-W, et al. , 2014. Organophosphorus flame retardants (PFRs) in human breast milk from several Asian countries. Chemosphere
116, 91–97. [ DOI ] [ PubMed ] [ Google Scholar ]

- Lee S-T, et al. , 2012. A global DNA methylation and gene expression analysis of early human B-cell development reveals a demethylation signature and transcription factor network. Nucleic Acids Res. 40, 11339–11351. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Lee S-T, et al. , 2015. Epigenetic remodeling in B-cell acute lymphoblastic leukemia occurs in two tracks and employs embryonic stem cell-like signatures. Nucleic Acids Res. 43, 2590–2602. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Leek JT, Johnson WE, Parker HS, Jaffe AE, Storey JD, 2012. The sva package for removing batch effects and other unwanted variation in high-throughput experiments. Bioinformatics
28, 882–883. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Levine ME, et al. , 2018. An epigenetic biomarker of aging for lifespan and healthspan. Aging (Albany NY)
10, 573–591. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li R, et al. , 2020. Early-life exposure to the organophosphorus flame-retardant tris (1,3-dichloro-2-propyl) phosphate induces delayed neurotoxicity associated with DNA methylation in adult zebrafish. Environ. Int. 134, 105293. [ DOI ] [ PubMed ] [ Google Scholar ]

- Li QS, et al. , 2021. Association of peripheral blood DNA methylation level with Alzheimer’s disease progression. Clin. Epigenetics
13, 191. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li Y, et al. , 2023. The multifaceted roles of activating transcription factor 3 (ATF3) in inflammatory responses - potential target to regulate neuroinflammation in acute brain injury. J. Cereb. Blood Flow Metab. 43, 8–17. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li Y, et al. , 2025. Adverse effects of aryl organophosphate esters on reproduction. Environ. Sci. Technol. 59, 10122–10135. [ DOI ] [ PubMed ] [ Google Scholar ]

- Li L, Lv L, Zhang G, Zhang H, 2021. Associations between the exposure to organophosphate flame retardants during early pregnancy and the risk of spontaneous abortion based on metabolomics combined with tandem mass spectrometry. Ann. Transl. Med. 9, 1305. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li X, Qiu J, Gan Z, Li S, Zeng X, 2025. Associations between organophosphate flame retardants metabolites in follicular fluid and reproductive outcomes among women undergoing IVF/ICSI treatment in Southwest China. Reprod. Biol. Endocrinol. 23, 54. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Liberzon A, et al. , 2015. The Molecular Signatures Database (MSigDB) hallmark gene set collection. Cell Syst. 1, 417–425. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Lin Y, et al. , 2024. Association between urinary organophosphate ester metabolite exposure and thyroid disease risk among US adults: national health and nutrition examination survey 2011–2014. Front. Endocrinol. (Lausanne)
15, 1329247. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Liu X, et al. , 2020. Triphenyl phosphate permeates the blood brain barrier and induces neurotoxicity in mouse brain. Chemosphere
252, 126470. [ DOI ] [ PubMed ] [ Google Scholar ]

- Liu S, et al. , 2024. The dual roles of activating transcription factor 3 (ATF3) in inflammation, apoptosis, ferroptosis, and pathogen infection responses. Int. J. Mol. Sci. 25, 824. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Lueth AJ, et al. , 2024. Exposure to organophosphate ester flame retardants and plasticizers and associations with preeclampsia and blood pressure in pregnancy. Environ. Res. 262, 119910. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Luo K, et al. , 2020. Exposure to Organophosphate esters and metabolic syndrome in adults. Environ. Int. 143, 105941. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mäkinen MSE, et al. , 2009. Respiratory and dermal exposure to organophosphorus flame retardants and tetrabromobisphenol a at five work environments. Environ. Sci. Technol. 43, 941–947. [ DOI ] [ PubMed ] [ Google Scholar ]

- Mansell G, et al. , 2019. Guidance for DNA methylation studies: statistical insights from the Illumina EPIC array. BMC Genomics
20, 366. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Martín-Leyva A, et al. , 2024. Environmental exposure to persistent organic pollutants and its association with endometriosis risk: Implications in the epithelial-mesenchymal transition process. Int. J. Mol. Sci. 25. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Meeker JD, Stapleton HM, 2010. House dust concentrations of organophosphate flame retardants in relation to hormone levels and semen quality parameters. Environ. Health Perspect. 118, 318–323. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mendy A, et al. , 2025. Epigenome-wide association study of gestational exposure to organophosphate esters and replacement brominated flame retardants with newborn DNA methylation. Sci. Total Environ. 995, 180079. [ DOI ] [ PubMed ] [ Google Scholar ]

- Meng Y, et al. , 2022. Organophosphate flame retardants induce oxidative stress and Chop/Caspase 3-related apoptosis via Sod1/p53/Map3k6/Fkbp5 in NCI-1975 cells. Sci. Total Environ. 819, 153160. [ DOI ] [ PubMed ] [ Google Scholar ]

- Merrill SM, et al. , 2024. Sex-specific associations between prenatal exposure to Di(2-ethylhexyl) phthalate, epigenetic age acceleration, and susceptibility to early childhood upper respiratory infections. Epigenomes
8, 3. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mohazzab-Hosseinian S, et al. , 2023. Effect of parental adverse childhood experiences on intergenerational DNA methylation signatures. Res. Sq. 10.21203/rs.3.rs-2977515/v1. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mohazzab-Hosseinian S, et al. , 2024. Effect of parental adverse childhood experiences on intergenerational DNA methylation signatures from peripheral blood mononuclear cells and buccal mucosa. Transl. Psychiatry
14, 89. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Nan W, Peng Z, Yi T, Ouyang M, Hu J, 2024. Association between exposure to organophosphate esters metabolites and sarcopenia prevalence: a cross-sectional study using NHANES data. Ecotoxicol. Environ. Saf. 285, 117041. [ DOI ] [ PubMed ] [ Google Scholar ]

- Nguyen V, et al. , 2025. Associations between brominated and organophosphate flame retardant levels and inflammatory biomarkers in maternal blood, cord blood, and placental tissue at mid-gestation. Sci. Total Environ. 1001, 180501. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ospina M, Jayatilaka NK, Wong L-Y, Restrepo P, Calafat AM, 2018. Exposure to organophosphate flame retardant chemicals in the U.S. general population: data from the 2013–2014 National Health and Nutrition Examination Survey. Environ. Int. 110, 32–41. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Park J, Lee K, Kim K, Yi S-J, 2022. The role of histone modifications: from neurodevelopment to neurodiseases. Signal Transduct. Target. Ther. 7, 217. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Percy Z, et al. , 2021. Maternal urinary organophosphate esters and alterations in maternal and neonatal thyroid hormones. Am. J. Epidemiol. 190, 1793–1802. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Pereira JD, et al. , 2010. Ezh2, the histone methyltransferase of PRC2, regulates the balance between self-renewal and differentiation in the cerebral cortex. PNAS
107, 15957–15962. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Peters TJ, et al. , 2015. De novo identification of differentially methylated regions in the human genome. Epigenetics Chromatin
8, 6. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rahmani E, et al. , 2016. Sparse PCA corrects for cell type heterogeneity in epigenome-wide association studies. Nat. Methods
13, 443–445. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rahmani E, et al. , 2017. Genome-wide methylation data mirror ancestry information. Epigenetics Chromatin
10, 1. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rahmani E, et al. , 2017. GLINT: a user-friendly toolset for the analysis of high-throughput DNA-methylation array data. Bioinformatics
33, 1870–1872. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Renaud CCN, et al. , 2023. The centrosomal protein 131 participates in the regulation of mitochondrial apoptosis. Commun. Biol. 6, 1271. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rhead B, et al. , 2018. Increased DNA methylation of SLFN12 in CD4+ and CD8+ T cells from multiple sclerosis patients. PLoS One
13, e0206511. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rojas CM, Wiersielis KR, Roepke TA, 2025. Mechanisms of flame retardant toxicity and their impacts on anxiety and cognition in the brain. Endocrinology
166. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Romano ME, et al. , 2017. Variability and predictors of urinary concentrations of organophosphate flame retardant metabolites among pregnant women in Rhode Island. Environ. Health
16, 40. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Roubinov D, Meaney MJ, Boyce WT, 2021. Change of pace: how developmental tempo varies to accommodate failed provision of early needs. Neurosci. Biobehav. Rev. 131, 120–134. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Schrott R, et al. , 2025. Prenatal organophosphate ester exposure and epigenetic changes at birth: a characterization of the methylome in the ECHO cohort. Environ. Int, 109908
10.1016/j.envint.2025.109908. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Shen L-F, et al. , 2017. Role of S-palmitoylation by ZDHHC13 in mitochondrial function and metabolism in liver. Sci. Rep. 7, 2182. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Silva E, et al. , 2016. Ccdc11 is a novel centriolar satellite protein essential for ciliogenesis and establishment of left-right asymmetry. Mol. Biol. Cell
27, 48–63. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Suderman M, et al. , 2018. Dmrff: Identifying differentially methylated regions efficiently with power and control. bioRxiv. 10.1101/508556. [ DOI ] [ Google Scholar ]

- Sundkvist AM, Olofsson U, Haglund P, 2010. Organophosphorus flame retardants and plasticizers in marine and fresh water biota and in human milk. J. Environ. Monit. 12, 943–951. [ DOI ] [ PubMed ] [ Google Scholar ]

- Tao Y, et al. , 2021. Prenatal exposure to organophosphate esters and neonatal thyroid-stimulating hormone levels: a birth cohort study in Wuhan, China. Environ. Int. 156, 106640. [ DOI ] [ PubMed ] [ Google Scholar ]

- Tilmisani M, Alhazmi S, ALnajashi H, Alyoubi R, 2024. Overview of structural and functional insights of SLFN12 associated with different diseases. Cureus
16, e59515. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Triche TJ, Weisenberger DJ, Van Den Berg D, 2013. PW laird and KD siegmund low-level processing of illumina infinium DNA methylation BeadArrays. Nucleic Acids Res. 41, e90. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Van den Eede N, Maho W, Erratico C, Neels H, Covaci A, 2013. First insights in the metabolism of phosphate flame retardants and plasticizers using human liver fractions. Toxicol. Lett. 223, 9–15. [ DOI ] [ PubMed ] [ Google Scholar ]

- van Iterson M, van Zwet EW, BIOS Consortium & Heijmans, B.T., 2017. Controlling bias and inflation in epigenome- and transcriptome-wide association studies using the empirical null distribution. Genome Biol. 18, 19. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Vuong AM, et al. , 2020. Flame retardants and neurodevelopment: an updated review of epidemiological literature. Curr. Epidemiol. Rep. 7, 220–236. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Vuong AM, et al. , 2024. Gestational organophosphate esters (OPEs) and executive function in adolescence: the HOME Study. Environ. Res. 263, 120239. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Wang G, et al. , 2016. Tissue-specific accumulation, depuration, and transformation of triphenyl phosphate (TPHP) in adult zebrafish (Danio rerio). Environ. Sci. Technol. 50, 13555–13564. [ DOI ] [ PubMed ] [ Google Scholar ]

- Wang Y, Kannan P, Halden RU, Kannan K, 2019. A nationwide survey of 31 organophosphate esters in sewage sludge from the United States. Sci. Total Environ. 655, 446–453. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Xu Q, et al. , 2017. Reproduction impairment and endocrine disruption in adult zebrafish (Danio rerio) after waterborne exposure to TBOEP. Aquat. Toxicol. 182, 163–171. [ DOI ] [ PubMed ] [ Google Scholar ]

- Yang C, et al. , 2019. Are cell phones an indicator of personal exposure to organophosphate flame retardants and plasticizers?
Environ. Int
122, 104–116. [ DOI ] [ PubMed ] [ Google Scholar ]

- Yao Y, et al. , 2021. Exposure to organophosphate ester flame retardants and plasticizers during pregnancy: thyroid endocrine disruption and mediation role of oxidative stress. Environ. Int. 146, 106215. [ DOI ] [ PubMed ] [ Google Scholar ]

- Yao C, Yang H, Li Y, 2021. A review on organophosphate flame retardants in the environment: occurrence, accumulation, metabolism and toxicity. Sci. Total Environ. 795, 148837. [ DOI ] [ PubMed ] [ Google Scholar ]

- Yoshida K, et al. , 2015. The transcription factor ATF7 mediates lipopolysaccharide-induced epigenetic changes in macrophages involved in innate immunological memory. Nat. Immunol. 16, 1034–1043. [ DOI ] [ PubMed ] [ Google Scholar ]

- Yu D, Hales BF, Robaire B, 2024. Organophosphate ester flame retardants and plasticizers affect the phenotype and function of HepG2 liver cells. Toxicol. Sci. 199, 261–275. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Yusupov N, et al. , 2023. Transdiagnostic evaluation of epigenetic age acceleration and burden of psychiatric disorders. Neuropsychopharmacology
48, 1409–1417. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zhang B, et al. , 2018. Urinary metabolites of organophosphate flame retardants in 0–5-year-old children: potential exposure risk for inpatients and home-stay infants. Environ. Pollut. 243, 318–325. [ DOI ] [ PubMed ] [ Google Scholar ]

- Zhang M, et al. , 2023. Neuronal histone methyltransferase EZH2 regulates neuronal morphogenesis, synaptic plasticity, and cognitive behavior in mice. Neurosci. Bull. 39, 1512–1532. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zhang Y, Sirard M-A, 2021. Epigenetic inheritance of acquired traits through DNA methylation. Anim. Front. 11, 19–27. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zhao J-Y, et al. , 2022. A systematic scoping review of epidemiological studies on the association between organophosphate flame retardants and neurotoxicity. Ecotoxicol. Environ. Saf. 243, 113973. [ DOI ] [ PubMed ] [ Google Scholar ]

- Zhao Y, et al. , 2022. Association between organophosphorus flame retardants exposure and cognitive impairment among elderly population in southern China. Sci. Total Environ. 848, 157763. [ DOI ] [ PubMed ] [ Google Scholar ]

- Zhou W, Laird PW, Shen H, 2017. Comprehensive characterization, annotation and innovative use of Infinium DNA methylation BeadChip probes. Nucleic Acids Res. 45, e22. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zou C, et al. , 2024. A quantitative proteomic study reveals oxidative stress and synapse-related proteins contributed to TDCIPP exposure induced neurotoxicity. Ecotoxicol. Environ. Saf. 271, 116005. [ DOI ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials

### Data Availability Statement

The data that has been used is confidential.