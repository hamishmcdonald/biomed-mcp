# Bioelectric Control of Metastasis in Solid Tumors

### Samantha L Payne , PhD

### Michael Levin , PhD

### Madeleine J Oudin , PhD

- Author information

- Article notes

- Copyright and License information

Address correspondence to: Madeleine J. Oudin, PhD, Department of Biomedical Engineering, Tufts University, 200 College Avenue, Medford, MA 02155 madeleine.oudin@tufts.edu

Issue date 2019 Sep 1.

## Abstract

As the leading cause of death in cancer, there is an urgent need to develop treatments to target the dissemination of primary tumor cells to secondary organs, known as metastasis. Bioelectric signaling has emerged in the last century as an important controller of cell growth, and with the development of current molecular tools we are now beginning to identify its role in driving cell migration and metastasis in a variety of cancer types. This review summarizes the currently available research for bioelectric signaling in solid tumor metastasis. We review the steps of metastasis and discuss how these can be controlled by bioelectric cues at the level of a cell, a population of cells, and the tissue. The role of ion channel, pump, and exchanger activity and ion flux is discussed, along with the importance of the membrane potential and the relationship between ion flux and membrane potential. We also provide an overview of the evidence for control of metastasis by external electric fields (EFs) and draw from examples in embryogenesis and regeneration to discuss the implications for endogenous EFs. By increasing our understanding of the dynamic properties of bioelectric signaling, we can develop new strategies that target metastasis to be translated into the clinic.

Keywords: migration, ion channels, membrane potential, electric field, cancer

Metastasis is the leading cause of death in patients with solid tumors. Metastasis describes the dissemination of tumor cells from the primary tumor to secondary organs in the body via the lymphatics, vasculature, or cerebrospinal fluid. In this review, we primarily focus on solid cancers, such as prostate, breast, skin, lung, colorectal, and glioblastoma. Progression of these cancers requires cell migration out of the primary tumor into local tissues through various physical barriers, which is driven by components of the local tumor microenvironment and executed by complex signaling pathways in the cell. There is no single dominant pathway that controls metastasis, making it an extremely challenging process to study. There is a critical need to better understand the mechanisms driving metastasis to identify novel strategies to prevent, diagnose, and treat metastatic cancer.

Since Burr first reported the presence of a tumor in vivo using voltage readings in 1941, 1 studies have demonstrated the role of bioelectric signaling in cancer cell proliferation and tumor growth. Here, we focus specifically on the role of bioelectricity in regulating cancer cell metastasis, reviewing the ways in which ion channel expression, membrane potential changes, and external electric fields (EFs) have been implicated in regulating invasion and metastasis. We also highlight the implications of the emerging field of developmental bioelectricity for translation of new biophysical controls of cell behavior to the clinic.

## Metastasis—An Overview

Metastasis is a multistep process that involves the following events: local invasion to surrounding tissues, intravasation into the vasculature or lymphatics, survival and transit in the vessels, and extravasation and colonization in a secondary organ 2 , 3 ( Fig. 1A ).

### FIG. 1.

The metastatic cascade and cancer cell migration. (A) Metastasis involves five main steps: local invasion into surrounding tissue, intravasation into the vasculature or lymphatics, survival and transit in the vessels, extravasation into a secondary tissue, and colonization. (B) Cancer cell migration, which is important for all stages of metastasis, includes but is not limited to focal adhesion assembly at the leading edge/disassembly at the trailing edge, formation of invadopodia, lamellipodia, and filopodia, the EMT process, and protease-driven ECM degradation. ECM, extracellular matrix; EMT, epithelial to mesenchymal transition.

### Invasion

Cancer cell invasion is the first step of metastasis, through which a cell disrupts its basement membrane and invades into the surrounding stroma. Invasion occurs due to tumor cell extrinsic changes in the microenvironment that attract tumor cells into the local tissue, and the activation of signaling pathways within tumor cells at the genetic and protein level that enable cell motility and extracellular matrix (ECM) degradation. Several cues within the tumor microenvironment can promote local invasion. 4 For example, fibronectin, an ECM protein that provides structure and support to tissues, can attract breast cancer tumor cells to the vasculature via haptotaxis (i.e., directional migration in response to substrate-bound cues) to promote dissemination. 5

Soluble cues such as growth factors and cytokines can also attract tumor cells via chemotaxis to promote invasion. 6 Local invasion is driven by signaling pathways that promote cytoskeletal dynamics and promote cell motility, which have been extensively described in other reviews. 7–11 Cells can migrate in different modes: either individually or collectively, as groups of cells held together via cell/cell interactions. Individually, cells can take on mesenchymal cell movement driven by lamellipodial extension, which requires cell-matrix or amoeboid-like movement. Here we focus on lamellipodia-based cell migration, given that all evidence for participation of electric signaling in migration is with this type of migration.

To migrate, a cell first extends actin-rich protrusions such as lamellipodia and filopodia ( Fig. 1B ). Then, focal adhesions will form at the leading edge, which help the cell propel itself forward, eventually retracting the trailing edge via disassembly of focal adhesion, mediated by calpains. Invadopodia are another type of invasive structure used by cancer cells to locally degrade basement membrane and promote migration. Detailed mechanisms of cell migration have also been reviewed elsewhere. The secretion of proteases by invading cells is important for local ECM degradation, enabling cells to move within the ECM. Finally, cancer cell migration can also be facilitated by the epithelial to mesenchymal transition (EMT), a developmental process driven by specific transcription factors to promote a more plastic and invasive phenotype. 3

### Intravasation, vessel survival, and extravasation

Intravasation describes the entry of tumor cells into the vasculature or lymphatics. Macrophages play an important role in attracting tumor cells to the blood vessels and enhancing vessel permeability to enable intravasation. 10 The exact mechanism by which tumor cells enter the vasculature remains unclear. Studies suggest that tumor cells do not entirely disrupt endothelial tight junctions when they intravasate, with others positing that tumor cells can enter vessels via entosis, the invasion of one cell into another. 12 Once they have entered the vasculature or lymphatics, tumor cells are referred to as circulating tumor cells (CTCs), which can be detected for all solid tumors. Here, they exist as both individual and multicellular cells with a combination of both epithelial and mesenchymal traits. 13

### Colonization

While hundreds of thousands of cancer cells can enter the bloodstream, 14 a majority of CTCs do not successfully lead to metastasis formation within a secondary organ. For example, using a mouse model of melanoma, one study demonstrated that only 2% of injected cells will form micrometastases, with less than 0.05% forming secondary tumors. 15 Once tumor cells have entered a foreign tissue, they are called disseminated tumor cells (DTCs). DTCs can remain dormant, exhibiting prolonged survival in a foreign microenvironment, reversible growth arrest, and resistance to therapies. 16 The transition of a tumor cell (DTC) into an overt metastasis is highly dependent on the local microenvironment of this organ. The original “seed and soil” hypothesis by Stephen Paget suggested that tumor cell dissemination was not random, but instead confined to specific organ sites based on favorable interactions between tumor cells and the host environment. 17 The formation of a supportive premetastatic niche, composed of ECM and resident immune cells, is essential to provide nutrients and survival signals that drive DTC survival and outgrowth. 18

While our understanding of the mechanisms that drive the different steps of metastasis has increased, these are yet to be successfully translated into clinical applications. Currently, most metastatic carcinomas are treated with chemotherapeutic drugs, which inhibit cell proliferation and promote cell death by targeting the cell cycle or cell division. More recently, targeted therapies based on the identification of specific driver mutations, which have been facilitated by precision medicine, as well as immunotherapy, have emerged as treatment options for patients with metastatic disease. Steeg and Anderson et al. comprehensively discuss strategies for targeting metastasis. 19 , 20 Most current clinical trials assess growth by the clinical RECIST criteria, which measure tumor size and ignore the ability of new drugs to inhibit cell motility and metastasis. Several strategies are being developed to improve patient outcomes. First, biomarker-based tests such as MammaPrint Dx for breast cancer 21 and Decision-Dx-UM for uveal melanoma 22 have been developed to predict the metastatic potential of a newly diagnosed tumor. Second, it is now clear that tumor cells can become invasive and disseminate early in cancer development, suggesting that targeting the premetastatic niche in secondary organs may provide an alternative approach to preventing metastatic disease. 16 , 18 Finally, there is a renewed focus on the identification of new drugs that specifically target already disseminated disease, rather than only targeting the primary tumor.

The development of effective treatment approaches that target metastatic cancer requires an understanding and exploitation of the signals that normally keep cells operating toward the anatomical needs of tissues and organs—limited growth and tightly orchestrated morphogenesis. In complement to the focus of the field on secreted molecules, other biochemical factors, and proteolysis, here we review the state of the art with respect to an important physical signaling modality: bioelectricity, 23–25 which mediates many of the normal cellular functions that go awry in metastasis.

## Bioelectricity in Cancer

All cells possess an electric potential across their plasma membrane. Although perhaps most familiar in the context of excitable cells such as neurons, nonexcitable cells are also able to generate and receive bioelectric signals. 26 , 27 The combined electrochemical gradients across a membrane produce the membrane potential, or V mem . When the cytoplasm becomes more positively charged relative to the extracellular space, the cell is said to be depolarized and will have a less negative V mem . When the cytoplasm becomes more negatively charged relative to the extracellular space, the cell is said to be hyperpolarized and will have a more negative V mem .

Physiological V mem can range from −90 to −10 mV, depending on the cell type and physiological state 28 , 29 ( Fig. 2A ). The membrane potential is regulated by ion channel expression in cells, ionic composition of the extracellular milieu, and the presence of bioelectric gradients, such as an EF, within a tissue. 30 Bioelectric signaling is recognized to regulate many processes important for cellular homeostasis by establishing biochemical gradients, altering gene expression, and modulating cell signaling. Ion and voltage gradients have been functionally implicated in the control of cell differentiation, migration, and proliferation, with important instructive roles during embryogenesis, regeneration, and remodeling in a wide range of model systems, including human embryos and cells in vitro . 31–33

### FIG. 2.

Bioelectric signaling influences cell behavior at three interrelated levels. (A) The membrane potential ( V mem ) drives the flux of ions, and resting V mem is more depolarized in cancer cells. (B) Ion channel activity mediates the flow of ions and biochemical signaling cascades. (C) EFs generated by a collection of cells form charge-specific domains that influence ion channel activity and V mem . EF, electric field.

Although cells can express each channel type in varying numbers, it is the sum of ion flow, based on activity of the expressed channels, that will establish the overall charge of the cell ( Fig. 2B ). At the tissue level, the bioelectric state of one cell can also influence neighboring cells and EFs are generated by the membrane potential of a collection of cells, propagating throughout the population to form charge-specific domains ( Fig. 2C ). EFs are important instructional cues for cell migration and tissue organization. 34 , 35 They are present in adult tissues such as the breast epithelium and regulate epithelial wound healing and cell migration during embryogenesis and regeneration. 36–38

More than 150 years ago, Emil Du Bois-Reymond reported the presence of EFs in the skin of frog wounds, 39 however, applying the principles of bioelectric signaling to the hallmarks of cancer is a nascent field of study. In 1941, Burr demonstrated that voltage readings can be used to detect the presence of a tumor in vivo , suggesting that the electrical characteristics of a tumor differ from the surrounding normal tissue. 1 Thirty years later, Cone first postulated that mitosis is controlled by changes in membrane potential and ion flux, linking it to malignant states. 40–42 It was not until the 1990s that momentum in this field increased and researchers began to strongly consider the bioelectric properties of cancer cells as a potential avenue for investigation. Since then, evidence has accumulated demonstrating that the bioelectric impedance of cancerous tissue differs from the surrounding tissue and that this may be a potential target for cancer therapy. 43 , 44

Individual cancer cells have a more positive resting membrane potential than other somatic cell types, in the range of −30 to −20 mV, making them more similar to proliferative cell types such as embryonic and stem cells than healthy differentiated cells. 45 , 46 Combined with further observations that ion channels are abnormally expressed in both cancer patient biopsy tissues and cancer cell lines, and that blocking ion channels can inhibit cancer cell proliferation, bioelectrical signaling is emerging as a hallmark of cancer. 47–50 While initial studies provided evidence for the role of bioelectric signaling in cancer cell transformation and proliferation, increasingly it has become recognized that bioelectricity can also control cancer cell metastasis at both cell intrinsic and extrinsic levels, which is discussed in this review.

## Intrinsic Bioelectric Properties of Cancer Cells

It has long been noted that many tumor cells have striking differences in both ion channel expression/activity and V mem when compared with normal cells. 51 These bioelectric properties include expression and activity of ion channels, and changes in V mem . Current evidence suggests that bioelectric properties of a cell influence migration in three main ways: cytoskeleton regulation, changes in cell volume, and pH. Clearly, these properties are important for metastasis, but in many cases, it is not well known how they translate into the biochemical signaling pathways that control cell migration and invasion.

### Ion channels

Ion channels are pore-forming membrane proteins that create ionic concentration gradients by regulating the flow of ions such as Na +, K + , Ca 2+ , and Cl − . At the basic level, they are classified into voltage gated and ligand gated. Molecular techniques have allowed for a more elaborate classification based on the subunit type and gating mechanism: physical (light, temperature, pressure, and tonicity), chemical (pH, pO 2 ), and intracellular factors (ATP, secondary messengers). For a more detailed review of ion channel subtypes and their role in general cell migration, we refer the reader to other reviews. 52–55

It is now understood that there is a host of ion channels whose expression is dysregulated in cancer cells and are associated with a metastatic phenotype. For example, microarray expression profiling of ion channel genes in patient primary tumors of breast cancer, 56 lung adenocarcinoma, 57 and glioma 58 has identified many ion channel genes that are differentially expressed compared with normal tissues. In addition, the availability of public gene expression data sets from patient samples on websites such as cBioPortal or Oncomine, or cell lines from the Broad CCLE portal will be useful in better characterizing the ion channel expression profile of various cancers. It will be important to assess whether the ion channel expression profile of cancer cell lines is similar to that of primary tumors, and whether the primary tumor ion channel expression is similar to that of metastases.

While the expression of many ion channels is linked to a metastatic phenotype, it is the activity of the functional channels expressed that will ultimately dictate the net effect on cell migration and invasion. The main function of ion channels is to maintain cellular homeostasis by regulating the flux of ions in and out of the cell, but they are also higher order regulators of many downstream molecular signaling pathways. There are four main ions that play a role in establishing the resting V mem : Ca 2+ , Na + , K + , and Cl − . Locally different ion concentrations are important for initiating cell migration, 59 , 60 and ion channels can also work in tandem by functionally coupling to provide a positive feedback loop. 61 A summary of the main contributions to metastasis by each channel type is presented in Figure 3 .

#### FIG. 3.

A summary of the main mechanisms driving metastasis for each ion channel type: (A) calcium, (B) sodium, (C) potassium, and (D) chloride.

#### Calcium

The intracellular calcium concentration (Ca 2+ i) is integral for cancer cell metastasis. The level of Ca 2+ i regulates the cell cytoskeletal dynamics, protease activity, cell volume, and pH of the cell, all of which contribute to migration and invasion of cancer cells 62–65 ( Fig. 3A ). In many cases, the activity of other types of ion channels contributes to cancer cell migration through their indirect effect on Ca 2+ i. Calcium is important for cell adhesion turnover and a polarized Ca 2+ i concentration gradient of higher Ca 2+ concentration in the leading edge of the cell and vice versa for the trailing edge is found in many migrating cell types. 66–68 The protease calpain is dependent on Ca 2+ and will inactivate E-cadherin to facilitate the local disassembly of focal adhesions to allow detachment of the rear part of the cell, facilitating migration. 69

Calcium is also involved in promoting EMT pathways and the activity of matrix metalloproteinases (MMPs) to drive ECM degradation and cell invasion. 70 , 71 Many Ca 2+ channel and exchanger genes are overexpressed in solid tumor cancers, although it is worth noting that the Ca 2+ I level, dictated by channel activity, is important in determining which pathways will become activated in the cell. For example, influx of Ca 2+ can promote the activation of cell cycle pathways and migration, but elevated Ca 2+ i can also cause cell apoptosis. 72 , 73

Several channels from the transient receptor potential melastatin (TRPM) cation channel family have been shown to play a role in cancer metastasis. Some, such as TRPM2 and 7, have an inhibitory effect on metastasis. TRPM2 facilitates Ca 2+ entry into cells experiencing oxidative stress to increase cell death, of which cancer cells have adapted mechanisms to overcome. 74–76 TRPM7 responds to extracellular acidification, a common feature of the tumor microenvironment, by increasing the inwardly directed cation conductance, making the channel less selective for Ca 2+ . This leads to a reduced Ca 2+ influx and thus reduced activation of downstream Ca 2+ -dependent migration pathways. 77

The role of other TRP channels is less clear and may involve a metastasis-inducing function. In prostate cancer cell lines, TRPM8 stimulation inhibits migration, 78 and TRPC1 and TRPM8 expression is associated with noninvasive and well-differentiated tumors in breast ductal adenocarcinoma tissue. 65 However, others have reported that overexpression of TRPM8 channels in breast cancer cell lines increases metastatic potential by promoting EMT via the Akt/GSK3β pathway, 79 and that TRPM8 expression in glioblastomas increases cell migration. 80 This suggests that these channels may have cancer or cell type-specific functions.

Finally, TRPV2, which is normally translocated from the endoplasmic reticulum (ER) to the plasma membrane in response to PI3K-activating ligands and mechanical stress, 81 is expressed at higher levels in metastatic tissue compared with the primary tumor. 82 In androgen-resistant prostate cancer cells, it is translocated and constitutively activated to maintain elevated Ca 2+ i to both promote cell migration and the expression of MMP2 and MMP9 for ECM degradation. 82 , 83 Furthermore, TRPV2 was reported to be recruited via PI3K/Akt signaling to the pseudopodia in three different metastatic breast cancer cell lines where it increased Ca 2+ i and cell migration synergistically with the Ca 2+ -activated K + channel K Ca 1.1 to create a positive feedback loop for continued Ca 2+ influx. 84

Another mechanism known to influence metastasis via calcium flux is store-operated Ca 2+ entry (SOCE). This involves two proteins: Orai1, a plasma membrane channel that opens in response to depleted ER Ca 2+ stores, and membrane-localized stromal interaction molecule 1 (STIM1) that acts an intraluminal Ca 2+ sensor and regulates the opening of SOCE channels. 54 Orai1/STIM1-dependent Ca 2+ influx is necessary for the turnover of focal adhesions in breast cancer cells by promoting the activity of calpain. 85 , 86 Another Ca 2+ -activated K + channel, K Ca 2.3 (aka SK3), couples with Orai1 in lipid rafts of breast and colon cancer cells to increase Ca 2+ -dependent protease calpain. 62 The colocalization of Orai1 and K Ca 2.3 was confirmed in breast cancer patient samples and metastasizing transplanted tumors in an animal model of breast cancer. 87

The last major types of ion channel involved in Ca 2+ -driven metastasis is L-type voltage-gated calcium channels (VGCCs) and calcium-permeating Piezo type mechanosensitive ion channel components (Piezo1 and 2). For the former, integrin activation and signaling through Src kinases stimulate VGCCs to increase Ca 2+ i in the filopodia tips of cancer cells. Localized increase of Ca 2+ in filopodia then activates calpain to facilitate directional cell migration via filopodia stabilization and focal adhesion regulation. 63 These VGCCs can be targeted with Ca 2+ -channel antagonists in breast cancer. 88 For mechanosensitive calcium channels, it has been demonstrated in glioma and melanoma cells that Piezo1 and Piezo2 channels can regulate cell motility by sensing physical cues from the microenvironment to generate a calcium signal. 89 , 90 In particular, Piezo1 has been shown to be localized at focal adhesions in glioma cells and regulates their assembly. 91

#### Sodium

Although calcium is a key ion in the main cell migration signaling pathways, many studies have demonstrated that cancer cells can also effectively use Na + flux to indirectly promote a metastatic phenotype ( Fig. 3B ). A change in Na + flux can create localized areas of depolarization that drive the movement of other ions such as Ca 2+ and H + . There is also a link between Na + and Ca 2+ to control the invasion machinery of the cell; mitochondria possess an Na + /Ca 2+ exchanger that can take up excess Na + , resulting in an accumulation of cytosolic Ca. 2+ 92 An increase in intracellular Ca 2+ can then initiate many of the signaling cascades described in the previous calcium section, such as cytoskeletal dynamics. These Na + /Ca 2+ exchangers are also located in the cell plasma membrane where an influx of Na + can also cause efflux of H + ions, resulting in alkalinization of the cytosol and a decrease in perimembrane extracellular pH. This in turn increases the activity of cathepsin proteases to favor ECM degradation and cell invasion, as has been demonstrated in MDA-MB-231 breast cancer cells that overexpress a voltage-gated sodium channel (VGSC). 93

Finally, the activity of some sodium channels in prostate and breast cancer cell lines has been shown to stimulate the expression of the same channel, creating a positive feedback loop of channel activity-induced channel expression that the cells can utilize to dramatically increase ion flux. 94

VGSCs are the principal sodium ion channel type involved in tumor metastasis, although other channel types such as epithelial sodium channels (ENaCs) can also drive sodium flux in cancer. 95 They have a canonical role in generating and propagating action potentials in neurons but are also found in many nonexcitable cells such as glial, endothelial, immune, fibroblasts, osteoblasts, and cancer cell types where they regulate cell fate and homeostasis. 96 When expressed in tumor cells, they are predominantly linked to metastatic cells, and while the mechanism is not fully understood, it has been suggested that they modulate the intracellular pH homeostasis to induce cathepsin-dependent invasion. 60 , 93 This channel type can also generate a persistent current to drive Ca 2+ influx and influence cell migration via Ca 2+ -dependent pathways. 97 There are nine members of Na + -selective VGSCs that are composed of two types of subunit: 1 alpha (Na v 1.1–1.9) and multiple smaller beta (β1–β4), both of which can contribute to metastasis. The alpha subunit forms the Na + -permeable pore, whereas beta subunits are members of the cell adhesion molecule family that modulate the gating of the pore and are also able to function independently of the alpha subunit. 98

The three main VGSCs with evidence of metastatic activity, Na v 1.5, 1.6, and 1.7, are shown to increase cell motility and invasion in breast, prostate, cervical, and lung cancers. Both Na v 1.6 and 1.7 have been found in biopsies from highly invasive cervical cancers and are involved in cervical cancer metastasis. 99 Na v 1.7 has also been shown to increase cell motility and invasion in human and rat prostate cancer cell lines, 100–104 as well as breast, 46 , 50 , 105 cervical, 99 and lung. 106 In prostate cancer cells, the expression of Na v 1.7 is regulated at the transcriptional level by epidermal growth factor (EGF) and EGF receptor (EGFR) via ERK1/2 pathways. 107

Most investigations into the role of VGSCs in metastasis have focused on Na v 1.5, particularly in the context of breast cancer. Interestingly, many breast cancers express a neonatal splice isoform of Na v 1.5 rather than the adult isoform found in normal tissues. This neonatal isoform is correlated in breast cancer with lymph node metastasis 50 and is preferentially expressed by highly metastatic breast cancer cells (MDA-MB-231) over poorly metastatic cell lines (MDA-MB-268) or normal breast epithelial cells (MCF10A). 94 It has been suggested that the biophysical properties of neonatal Na v 1.5 enable greater Na + influx than the adult isoform, which may provide a reason why the cells that abnormally express this isoform are metastatic. 108 Inhibiting Na v 1.5 activity in MDA-MB-231 breast cancer cells by downregulation, knockdown, or pharmacological molecules inhibits cell migration and invasion. 50 , 94 , 109

While the precise signaling pathway of Na v 1.5-mediated metastasis is unclear, two mechanisms have been suggested. First, in colon cancer, Na v 1.5 activity and the resulting depolarization of a cell induce the transcription of invasion-related genes such as PKA, Rap1B, MEK, and ERK1/2. 110 , 111 A Na + current also promotes src family kinase activity and a proinvasive morphology in MDA-MB-231 breast cancer cells. 60 Second, Na v 1.5 function in breast cancer has been linked to changes in intra- and extracellular pH, in turn activating cathepsins and other proteases to promote ECM degradation and invasion. 60 , 93 , 112 In MDA-MB-231 breast cancer cells, Na v 1.5 changes the pH by colocalizing with the Na + /H + exchanger (NHE-1) and calveolin-1 in invadopodia of the cell, causing local acidification and subsequent degradation of the ECM by proteases. 112 The efflux of Na + also causes local changes in V mem , which can be sensed by the cellular actin network. This may modulate F-actin polymerization/depolymerization and invadopodia formation, further promoting a metastatic phenotype. 112 , 113

There is mounting evidence that the β-subunits of Na v 1 channels are also independently involved in cancer cell metastasis. They are known to regulate gating and expression of alpha subunits, which can affect the functions described previously. 55 Indeed, downregulation of the beta subunits by RNAi in poorly metastatic MCF7 breast cancer cells promotes an invasive phenotype, whereas overexpression in highly metastatic MDA-MB-231 cells decreases invasion. 114 Beta subunits are also directly involved in adhesive interactions with plasma membrane integrins, modulating cytoskeleton dynamics and cellular aggregation via trans-homophilic adhesion. 98 The β1 subunit and its gene SCN1B are upregulated in invasive lobular breast carcinoma compared with normal breast tissue, and the β1 protein is upregulated in multiple human breast cancer cell lines. 114 It is also the predominant beta subunit expressed by MCF7 breast cancer cells, and the mRNA expression level correlates with the amount of Na + current and cell adhesiveness. However, SCN1B expression is inversely correlated to transwell migration, suggesting that although it modulates Na v 1.5 activity there may be separate mechanisms at play for adhesion versus migration. 114

Changes in the intracellular Na + concentration can also alter cellular pH. A change of pH in turn can affect intracellular protein charges, causing a change in protein conformation and thus activity. 55 NHE1 is thought to drive the formation of a pH gradient across the membrane in response to regulation by HIF1α in cancer cells early in the transformation process. The resultant pH gradient affects protease-mediated ECM remodeling, such as MMP2, and promotes an invasive phenotype. 115 , 116 As the pH surrounding a tumor decreases, it also can influence cell adhesion via the formation of integrin-mediated focal adhesion contacts. 52 , 115 , 117 NHE1 is crucial for the polarization of migrating cells by modulating the pH at the outer surface of the cell membrane in lamellipodia. 59 Polarization of NHE1 transporters within a cell allows for the development of a gradient of protons increasing from the trailing to the leading edge of lamellipodium in the direction of migration, which then stimulates the assembly/disassembly of focal adhesions and cell migration. 69

#### Potassium

Unlike Ca 2+ and Na + , K + ions predominantly move from the intracellular to extracellular space through their channels, causing cellular hyperpolarization, and are involved in maintaining the steady-state V mem of a cell. The majority of reports suggest a role of K + channels in cancer cell proliferation, 29 , 118–120 but there is also evidence that they can regulate metastasis ( Fig. 3C ). Like Na + , the efflux of K + indirectly affects V mem by driving Ca 2+ entry into the cell, stimulating the Ca 2+ -dependent migration pathways. Efflux of K + can also directly control Ca 2+ influx via the Ca 2+ -activated K + channel K Ca 2.3 (SK3), which is found in MDA-MB-435 breast cancer cells as well as neoplastic patient tissue, but not in nontumor breast tissue. 61 Cells that express SK3 have a high intracellular Ca 2+ concentration, and siRNAs against SK3 can abolish the migration of breast cancer cells. 61

Again we see evidence of a positive feedback loop that is co-opted by cancer cells: SK3 is activated by the rising levels of intracellular Ca 2+ , leading to cell hyperpolarization, which increases the electrochemical driving force for entry of more Ca. 2+ 121 Activation of SK3 in MDA-MB-435 breast cancer cells is coupled to another protein called ionotropic purinergic P2X7 receptor-channel (P2X7R), which is also present in several types of tumors. 122 Interaction of SK3 and P2X7 increased cell migration in MDA-MB-435 cells, and P2X7R alone also increased the invasion of cells via an SK3-independent mechanism linked to cathepsin activation. 123 SK3 also forms a complex with Orai1 in breast and colon cancer, which may then selectively influence Ca 2+ influx. 123 A voltage-gated potassium channel, K v 10.1, has also been implicated in V mem hyperpolarization through Orai1-mediated Ca 2+ entry, and interestingly only affects migration and not cell proliferation; K v 10.1 is functionally expressed in MDA-MB-231 breast cancer cells, and silencing the gene results in cell depolarization, reduced Ca 2+ influx, and reduced cell migration without change in cell proliferation. 123 Another Ca 2+ -activated potassium channel, K Ca 3.1 (IK3), was found to be preferentially expressed in several types of metastasizing tumors: breast, 124 pancreas, 125 and prostate. 119 However, the role of K Ca 3.1 is less clear and appears to be cell-type dependent; in some tumors, expression decreases metastasis whereas in others it leads to an increase. 126

There is also some evidence that K + channels can influence cell adhesion in a Ca 2+ -independent mechanism. The voltage-gated potassium channels K v 1.3 and K v 11.1 interact with β1 integrin to regulate cell adhesion by K + activity. 52 In addition, the ether-a-go-go potassium channel EAG2 is enriched at the trailing edge of migrating medulloblastoma cells and regulates cell volume dynamics to facilitate cell motility independent of Ca 2+ signaling. 127 Overall, the effects of K + on metastasis appear to mainly involve driving Ca 2+ flux but may also include Ca 2+ -independent mechanisms that need to be further explored.

#### Chloride

The main form of anion transport that accompanies the transport of cations Na + /K + /Ca 2+ is chloride. Chloride flux has been predominantly linked to metastasis by way of cell volume regulation, with evidence that Cl − channel activity is required for glioma migration and invasion 128–130 ( Fig. 3D ). To decrease their volume, cells activate K + and Cl − channels that stimulate KCl and water release. To increase cell volume, Na + /K + /2Cl − cotransporters, Na + /H + ion exchangers, and cation channels are activated leading to a net uptake of KCl and water. Polarization of these channel types leads to differences in cell volume across a cell to drive migration. 126 Driven by K + and Cl − ion flow, local changes in cell volume facilitate the invasion of tumor cells through constricted interstitial spaces. 54

This phenomenon has been characterized most extensively in glioblastoma. Glioblastoma cells express NKCC1, an Na + /K + /Cl − cotransporter, and are thought to use high intracellular Cl − concentrations to decrease their cell volume by driving water out of the cell. 131 In addition, local volume increases in lamellipodium can support the outgrowth with concurrent osmotic shrinkage at the trailing edge of the cell. Chloride ion channel-4 (CIC4) is a Cl − /H + exchanger that has been demonstrated to enhance migration, invasion, and metastasis of both glioma and colon cancer cells by this mechanism. 119 To date, the role of Cl − in other aspects of cancer metastasis has not been reported.

### Membrane potential

The importance of ion channel activity and the ions themselves has been established, but the third and key component is changes in V mem that occur as a consequence of ion flux. Due to the thinness of the plasma membrane (5 nm), small changes in V mem can translate into large EFs, which can control the conformation and thereby activity of voltage-gated ion channels, 52 enabling complex positive feedback loops. 132 V mem also sets the electrical driving force for Ca 2+ influx, that is, hyperpolarization will induce an increase in intracellular Ca 2+ , influencing several migration pathways. Additional transduction mechanisms, which convert V mem changes into secondary messenger cascades and changes in transcription in embryogenesis, include the regulation of signaling molecule transporters 133 , 134 and receptor clustering, such as the KRAS family. 135

It is not an easy task to decipher the overlapping effects of V mem , ions, and ion channel activity, as they are inextricably linked bioelectric properties of a cell. 53 However, one way in which roles for V mem have been established in developmental and neoplastic contexts is to show how diverse ion channel functions can lead to the same outcome, as long as the voltage change is the same. 136 , 137 The resting V mem can fluctuate based on open/close kinetics of ion channels, and ion channel conformation, and thus, activity can change based on V mem fluctuations, making it unclear how these properties are modulated to facilitate metastasis in cancer cells. However, to effectively target bioelectric signaling pathways for cancer treatment, it is important to understand their relationship.

It is well known that there is considerable heterogeneity in the resting V mem between, and even within, the same cell type. Proliferative cells such as stem, embryonic, and cancer cells have a more depolarized V mem than other somatic cells of the body. 29 , 138 , 139 Traditionally, an excitable cell is defined by the ability to generate an action potential, and while cancer cells cannot generate action potentials, small steady-state inward currents can be generated by Na v 1 channels in the window of the cancer cell-resting V mem . 108 This current promotes the depolarization of the cell and an increase in intracellular Na + . The “CELEX hypothesis” proposed by Djamgoz suggests that it is the electrically excitable membrane of metastatic cells, due to the combined effect of inward currents generated by VGSCs and a reduction in voltage-gated potassium channel activity, that promotes metastasis. 140 Furthermore, within cancer cells there is variability in the amount of depolarization; a more depolarized V mem is associated with a higher metastatic potential and forced hyperpolarization of cells can reduce their migration and invasiveness. 141–143

Depolarization is thought to have a direct effect on cytoskeletal dynamics through three main pathways. First, direct voltage-dependent activation of ERK, leading to activation of GTP/GDP exchange factor, Rho, then Rho kinase signaling leading to myosin light chain phosphorylation. 52 , 53 Second, depolarization regulates the actin polymerization/depolymerization ratio and thus can control cell stiffness, via direct sensing of transmembrane EFs by the actin network. 113 For example, when V mem hyperpolarizes, hERG1 is activated and interacts with β1 integrins to recruit FAK and Rac1 to the membrane. 144 , 145 Third, V mem affects the cytoskeleton by controlling the activity of voltage-dependent enzymes. The TRP ion channels TRPM2 and TRPM7 both have domains that interact with enzymes: TRPM2 has adapted the ability to bind ADP-ribose, sensing its accumulation in the cell via activation of Na + /Ca 2+ entry through the channel domain, 146 whereas TRPM7 contains an Mg 2+ -regulated protein kinase domain coupled to an Mg 2+ channel, and therefore, the kinase activity responds to local changes in free Mg 2+ , which will be affected by changes in V mem . Finally, in embryogenesis and regeneration, V mem can directly regulate gene expression, for example, by modulating the Hedgehog and Notch signaling. 147 It is unknown if this regulation can occur in cancer but would be an important aspect of cancer cell V mem to investigate.

It has been demonstrated that ion flux regulated by ion channel activity and V mem can mediate metastasis largely through the control of cell migration pathways. Most studies to date focus on a single channel or pathway, however, it is recognized that the flux of one ion influences both other ion types and V mem , and vice versa; thus, it is not necessarily change in one ion channel that produces a metastatic phenotype. There is also the question of cellular compensation. Do cancer cells have an abnormal V mem because of dysregulated ion channel activity compared with normal cells, or do they compensate for changes in V mem by upregulating ion channels or modulating their activity in an effort to re-establish homeostasis?

Evidence shows that cancer cells utilize positive feedback loops to produce bioelectric conditions favorable for metastasis; are cancer cells co-opting strategies used by other cell types for normal functions, or are they simply lacking the regulatory checks and balances of normal cells? For example, neutrophils express proton channels specifically to prevent depolarization of the cell V mem to counterbalance an influx of Ca 2+ produced by other channels for cell migration. 148 Many metastatic cells also have an increase in Ca 2+ influx but may be lacking in the compensatory mechanisms to prevent depolarization. In future studies, it will be important to look at the summation of these changes to create a dynamic bioelectric profile of the cell.

## Extrinsic Bioelectric Properties

A myriad of extrinsic properties of the tumor microenvironment are widely known to regulate the metastatic potential of cancer cells (reviewed elsewhere 4 ). The bioelectric state of a given tissue also represents an important feature of the local microenvironment. Indeed, most organs that are enclosed by a layer of epithelial cells generate an EF known as the transepithelial potential (TEP). 149 A biological EF is defined as the electrical potential difference between two points, measured in volts per distance, and is generated by polarized ion transport and current flow. 37 Endogenous EFs serve as directional cues during wound healing, embryogenesis, sprouting of endothelial cells, and tumor cell migration. 53 The migration of cells in response to an EF is known as electrotaxis. 150

Disruption of the skin TEP during wounding causes a shift in local potential, leading to the migration of keratinocytes as part of the healing process. 150 As with wounding, there are changes in the TEP with tumor formation. For example, in breast tissue, normal epithelial cells have a TEP gradient of +30 mV generated between the apical and basal sides of the lumen. When a tumor forms in the breast epithelium, some cells will divide more rapidly, causing a break in the symmetry of the TEP and localized membrane depolarization 66 , 151 ( Fig. 4 , Box 1). This creates an EF early on in tumor progression that is measurable at the surface of the skin. 43 , 44

### FIG. 4.

A summary of the intrinsic and extrinsic EF-based control of metastasis. Healthy epithelium generates a TEP that becomes disrupted during tumorigenesis, which is believed to contribute to metastasis. Box 1: Changes in ion flux are thought to drive molecular signaling pathways in response to a change in TEP, as demonstrated by in vitro electrotaxis studies. Box 2: It has been suggested that cancer cells can sense the trans-endothelial potential of blood vessels to undergo intra/extravasation. Box 3: Long-range propagation of bioelectric signals occurs in tadpoles through Cl − -induced serotonin (5HT) release in “instructor cells” that causes EMT in distant melanocytes. TEP, transepithelial potential.

Cancer cells also sense the trans-endothelial potential of blood vessels, which may be involved in intra/extravasation 149 , 152 ( Fig. 4 , Box 2). Interestingly, EF signals have been shown to both work synergistically with and even override chemical and other types of microenvironment signals, suggesting that there is a hierarchical arrangement of physical and chemical factors. 151 Consequently, it is essential to understand the impact of EF changes that occurs during tumor initiation on local invasion and metastasis and the response to known prometastatic cues.

### Local changes in EFs

Cell migration is an essential component of the metastatic activity of a tumor. The application of an in vitro EF of strength comparable with the TEP will elicit electrotaxis in a variety of cancer cell types, and an electrotactic response is positively correlated with metastatic potential. 153–155 While exposure to an EF induces polarization of charged species such as sialic acids on the surface of cells, this is not necessary or sufficient to cause motility and an electrotactic response must involve specific changes in cell membrane protein function. 156 One of the key early events in normal cell electrotaxis is a polarized increase of intracellular Ca 2+ ; when Ca 2+ influx is inhibited, cells can no longer detect and respond to an EF, for example, when VGCCs are blocked with Ni 2+ or Sr. 2+154, 157 , 158 Polarization of Ca 2+ within a cell asymmetrically activates several downstream pathways involved in migration such as receptor tyrosine kinases, PI3K, Rho GTPases, and ERK, which then elicit cytoskeletal changes necessary for directed migration. 66–68

The mechanisms known to drive electrotaxis in normal cell types appear to also be involved in electrotactic responses of cancer cells, although the regulation of these mechanisms may differ. Similar to the effects of ion flux, these mechanisms include changes in Ca 2+ concentration leading to actin polymerization/depolymerization and cell adhesion, and growth factor signaling ( Fig. 4 , Box 1). MDA-MB-231 breast cancer and rat mammary adenocarcinoma MTLn3 tumor cells can detect and respond to an EF, undergoing electrotaxis via signaling through the EGFR. 66 EGFR mRNA levels correlate with the electrotactic response, and transfection of weakly metastatic tumor cells with human EGFR was demonstrated to lead to enhanced speed and directedness of electrotaxis. 66 Also in MDA-MB-231 breast cancer cells, Nakajima et al., demonstrated that the potassium channel K ir 4.2 functions to sense EFs by facilitating PIP3 polarization to the leading edge of the migrating cell. 159 Finally, lipid rafts have been suggested to play an important role in localizing membrane proteins such as integrins and will polarize when a cell is exposed to an EF, leading to integrin-mediated downstream signaling through RhoA and PI3K. 67

Interestingly, sodium channels are also able to drive electrotaxis. Rat prostate and human breast cancer cell line electrotaxis is reduced when tetrodotoxin or other blockers of VGSCs are administered. 160 , 161 Although the mechanism of VGSC-driven electrotaxis is not well understood, it may involve an alteration in Ca 2+ concentration, phosphorylation of cytoskeletal components via kinase activation, or direct interaction with the cytoskeleton via the beta subunits as described in previous sections. 149

Although many cancer cell types can undergo electrotaxis, their response varies depending both on the type of cancer and the metastatic potential. In vitro , some cancer cell types undergo electrotaxis toward the anode and others to the cathode, however, the mechanism mediating this is unknown. 66 , 160 , 162 One study investigating electrotaxis in glioblastoma brain tumor-initiating cells observed that they migrate to the anode when cultured on poly-L-ornithine/laminin-coated plastic, and to the cathode when embedded in a 3D hyaluronan/collagen hydrogel. 163 This suggests that the physical cues of the ECM may influence the direction of cells. Other factors dictating electrotaxis direction may include the type of ions and/or ion channels that become polarized when exposed to an EF and which mechanism initiates electrotaxis.

Even within the same cell population, there is variation in the mechanism that cells use to respond to an EF. Li et al. tested the migration of H1975 lung adenocarcinoma cells and an isolated subpopulation of cancer stem cell-like cells in the presence of a direct current EF. 154 They reported that both cell subtypes exhibited cathodal migration accompanied by a transient intracellular Ca 2+ increase that correlated to the metastatic potential of the cells. However, when they probed the mechanism of EF sensing, they found that blocking the activity of stretch-activated cation channels completely inhibited H1975 cell EF-activated intracellular Ca 2+ increase, whereas it only partially inhibited Ca 2+ increase in the cancer stem cell-like population, suggesting that there are different mechanisms at play in their EF response.

An EF can act not only at the single-cell level but also at the level of a population of cells. Gap junctions allow the immediate transfer of bioelectric signals between cells, setting the membrane potential of individual cells and forming bioelectric networks within groups of cells and on a larger tissue scale within the body. The normal breast epithelium cell line MCF10A was demonstrated to respond differently to an EF in vitro depending on if cells were cultured in isolation or partially confluent. 164 Partially confluent or “clustered” cells exhibited electrotaxis with an EF half the strength required to stimulate migration in isolated cells, suggesting that when cells are in contact they are more sensitive to an EF. This effect was shown to be partially dependent on E-cadherin; cell with E-cadherin knockdown exhibited decreased electrotaxis only in the collective group. The study also observed that clustered cells have a higher persistence, likely due to the physical constraints of the neighboring cells, which force a cell to move in the same direction as well as momentum transfer between cells with adhesions.

In light of the ability of bioelectric signals to be propagated by cell/cell contacts, it becomes important to understand how the V mem of one cancer cell can affect the V mem of a neighboring cell, or if a noncancer neighboring cell can affect a cancer cell or vice versa. Gap junctions are composed of proteins called connexins and research has shown that there are changes in connexin expression, such as a decreased expression of connexin43 in breast cancer patient samples and cell lines, linked to cancer. 165 The data on the role of connexins and metastasis are conflicting; a lack of gap junctions, for example, in MDA-MB-435 breast cancer cells, has been correlated with increased metastasis and invasion, 165–167 and also inhibiting gap junctions was reported to lead to reduced migration and invasion in vitro , as well as reduced metastatic burden in the lungs and liver in vivo with MDA-MB-231 breast cancer cells. 168

These differences may arise from variability in cell line, specific connexins tested, whether homocellular or heterocellular communication is targeted, or temporal differences in the role of connexins during metastasis, but regardless, presumably a loss of gap junctions between cancer cells would lead to a lack of electrical coupling between cells, a loss of ion exchange, and a loss of the ability to propagate an EF through a cell population. It is unclear how this might fit in with the currently understood relationship between gap junctions and metastasis but is a potential target of future studies.

### Long-range propagation of oncogenic signals

Colonization is an important step in metastasis and to achieve this, cells must identify and be able to survive in a suitable secondary environment. Recent work suggests that tumor cells may be able to prime the premetastatic site from a distance before colonization to create a favorable niche, for example, through the secretion of exosomes. 169 These observations raise the question of whether bioelectric signaling could be part of this premetastatic niche priming.

One of the remarkable aspects of Burr's prescient work on the bioelectrics of cancer was that he was able to measure the presence of tumors at a considerable distance. 170 Recent molecular work has begun to corroborate this finding with modern tools: bioelectric signals in non-neural tissues propagate long range within the body, carrying information about injury, 171 proliferation/apoptosis, 172 and regulating the ability of oncogene expression to convert cells into tumors. 173 , 174 This is consistent with a view of cancer as a reversion of cells to an ancient unicellular state, in which the cell views the rest of the body as just an external environment, 175 , 176 and the increasingly apparent role of bioelectric signals in mediating the long-range communication that normally harnesses individual cells into a larger whole—the metazoan organism and its target morphology. 23 , 28 , 177 Here, we focus on the spatial aspects of bioelectric cues in metastasis specifically.

Work in a tadpole in vivo model revealed that a temporary depolarization, induced by a variety of means (but most conveniently by targeting chloride channels), could convert normal melanocytes to a melanoma-like phenotype ( Fig. 4 , Box 3). In the absence of any oncogene, mutation, carcinogen, or DNA damage, healthy animals exhibited an extreme hyperpigmentation due to the overproliferation of melanocyte cells, which radically changed the melanocyte morphology and caused invasion into all body regions, including blood vessels, neural tube, brain, and visceral organs. 136 , 178

Two aspects are notable, with respect to common assumptions about cancer. First, there was no primary tumor: every melanocyte in the animal converted. Second, while later these cells expressed markers associated with the EMT (SLUG, etc.), the initial phenotype was driven entirely by physiological change, 179 demonstrating how critical signaling in the cancer process can occur via mechanisms that would be undetectable by genomic, transcriptomic, or proteomic profiling.

The mechanism for this effect involves serotonergic signaling: depolarization alters 5HT-mediated signaling, which triggers proliferation and metastatic behavior, and thus can be effectively suppressed with SERT blockers such as fluoxetine. 136 Indeed, epidemiological studies have suggested that there is a reduction in colon cancer and glioma risk with selective serotonin reuptake inhibitor (SSRI) 180 , 181 and tricyclic antidepressant 182 use, respectively. A key aspect of this is the fact that the signaling is not cell autonomous: the cells in which voltage was changed, to induce change in melanocyte behavior, are not melanocytes themselves, but a different population of cells known as “instructor cells.” 136

This sparse but ubiquitous cell population expresses the glycine-gated chloride channel, which provides a convenient way to regulate their bioelectric state specifically. The means by which they are depolarized does not matter, it is the V mem per se that regulates their ability to trigger conversion in melanocytes via their efflux of serotonin. Remarkably, however, it was found that the depolarization, as well as hyperpolarization that could suppress this process, was not merely noncell autonomous but could occur at very long range. 183 A change in V mem of very few cells at one end of the animal was sufficient to trigger global conversion, including melanocytes at the other end. While the serotonergic mechanism required for this is known, serotonin itself is too small to be fluorescently labeled without changing its transport properties; thus, future advancements in tracking very small signaling molecules in vivo will be necessary to observe the actual propagation of relay signaling across tissue that can trigger distant metastasis. If cancer cells can propagate bioelectric signals to distant sites for metastasis, similarly to what is seen with instructor cells in tadpoles, this raises interesting implications for priming of the premetastatic niche and the mechanism for cancer cell colonization.

## Future Outlook

One of the main barriers to the study of bioelectrical signaling in cancer is adapting the tools for measuring and manipulating V mem and ion channel activity. Many tools were designed for investigation of fast electric changes in excitable cells such as neurons, whereas the changes in nonexcitable cells are often slower and subtler. 184 In addition, because bioelectricity is involved in multiple pathways, it can be difficult to establish a clear mechanism for the link between the physical phenomenon of V mem and biochemical pathways of metastasis. Ion channel gene expression may be a useful biomarker but it does not determine the channel expression or activity, or whether the net effect is due to activity, expression, cross talk between ion channels or other channel types, or a combination of each. Another aspect that makes developing tools to measure bioelectric effects difficult is the temporal fluctuations of V mem and ion channel activity.

The current gold standard to measure V mem is patch clamp, but this method is low throughput, unsuitable for in vivo , disruptive to the cell homeostasis, and cannot provide spatial resolution (Lazzari-Dean JR, Gest AMM, Miller EW. Optical determination of absolute membrane potential. Submitted; under review, 2019). The use of voltage-sensitive dyes can be confounded by artifacts due to dye loading or fluorophore bleaching, and hence, there is currently a push to develop more precise optical tools for V mem visualization. For example, a recent publication demonstrates the use of Voltage-Fluor fluorescence lifetime imaging (VF-FLIM) to record absolute V mem with single-cell resolution (Lazzari-Dean JR, Gest AMM, Miller EW under review, 2019).

This technology is advantageous because depolarization of V mem attenuates the rate of photoinduced electron transfer, providing a measure of the direct relationship between fluorescence and V mem . The researchers demonstrated the utility of VF-FLIM by investigating EGF-induced hyperpolarization of A431 squamous carcinoma cells, finding by blocking K + currents or intercepting cytosolic Ca 2+ and measuring V mem that it is mediated by Ca 2+ -activated K + channel KCa3.1. Continued development and adaptation of the toolkit for cancer cells will help to expand our knowledge of the relationship between bioelectric signaling and metastasis.

The ultimate aim of deciphering bioelectrical control of metastasis is to translate mechanistic studies into clinical strategies. There are two main areas where bioelectric signaling has potential for clinical translation: detection and monitoring of a tumor, and the development of drugs that target the bioelectric state of a tumor cell for treatment. Early detection and consistent monitoring of tumors are an important determinant of patient outcome. Previous work has suggested that it is possible to detect a difference in TEP at the skin surface between malignant and normal tissue in breast cancer 43 , 44 and that bioelectric changes occur before any detectable genetic or molecular changes in the tissue. 174

Electrical impedance spectroscopy, which measures TEP through the skin, is inexpensive and easily implemented clinically as it is already used for applications such as cardiac cycle imaging, gastrointestinal function monitoring, and skin cancer detection. 185–187 Understanding the significance and role of bioelectric changes at the cellular and tissue level can be used to further the development of this technology to detect changes in the breast tissue using electric potential, both earlier and with greater accuracy than current methods.

The drug development pipeline for cancer treatment is both expensive and lengthy, with up to 1 billion dollars spent per drug and 10 or more years needed for development. 188 Due to these hurdles, there has been a shift in focus to the repurposing of existing drugs already approved by regulatory agencies for human use in noncancer treatments. 189 Repurposing drugs can reduce the time for drug development as the drug already has well-understood pharmacokinetics in humans and an established safety profile. Many FDA-approved drugs target ion channels, but have not been tested in cancer, creating an opportunity to investigate their repurposing.

The online database Repurposing Drugs in Oncology (ReDO) is a collection of noncancer drugs that have reported evidence of preclinical or clinical anticancer effects. 190 , 191 Of the 280 drugs listed in the ReDO database, 40 affect ion channel function. For example, one potassium channel, Kir4.1, can be blocked via commonly prescribed SSRI, which has been shown to have antitumor effects in colon 192 and breast 193 cancers.

Serotonin (5-HT) receptors, in particular, have been proposed as a novel target for cancer therapies. The 5-HT3 receptor involves a ligand-gated Na + /K + ion channel, and 5-HT binding causes membrane depolarization. 194 , 195 The 5-HT3 antagonist Y25130 has a proapoptotic and cell cycle arresting effect on colorectal cancer cells in vitro , 196 and the antidepressant drug sertraline was demonstrated to show comparable toxicity with doxorubicin and other chemotherapeutics in colorectal cancer cells in vitro and inhibited tumor growth in vivo . 192 Although an effect directed at metastasis is yet to be reported, the wide variety of drugs that target the serotonin pathway are promising candidates for investigation. Drugs that block VGSCs, such as ranolazine for angina and the antiepileptic drug phenytoin, have also been shown to have an in vivo effect on tumor growth and invasion in a mouse model of breast cancer. 50 , 197 , 198

Understanding how ion channels contribute to tumor progression and metastasis may inform new treatment options using repurposed drugs that can target these channels. The large number of ion channel drugs already approved for human use provides cancer researchers with a powerful toolkit of electroceuticals that can be used, together with simulation platforms, to design therapeutic cocktails. 199 Identification of already approved drugs will allow faster implementation into the clinic for patients with metastatic disease.

One emerging set of tools that will benefit the study of the role of bioelectricity in cancer is in the area of machine learning. It is clear now that cancer is a very complex system-level disease. Thus, it is very likely that soon (if not already) the known signaling pathways will outstrip the ability of human scientists to mentally compose biorealistic models that have a predictive value. Thus, the complexity of the disease, together with the exponentially increasing literature on this topic, requires that we develop machine learning tools to assist human scientists, not merely in analysis of “big data” but also in the formulation of hypotheses and models. 200 , 201 Crucially in this field, it must involve not only genomic data but also physiological data and the results of functional experiments. Parallel efforts in developmental biology are ongoing toward a next-generation “bioinformatics of shape,” 202 of which developments should also be very useful for the cancer field.

Initial efforts in this direction have been made in the context of bioelectrically mediated conversion of melanocytes. It had been observed that various treatments produce a melanoma phenotype with different rates of efficiency (penetrance); however, it was always an all-or-none effect at the level of the animal: any given tadpole converts or does not, with some frequency in the population. The process was stochastic, but the random decision was made coherently by all the melanocytes within each animal. 136 , 179 Seeking to understand this process, a machine learning platform was created, which evolved a model, based on all of the known pathway information relevant to this signaling pathway 179 : the AI-derived model was able to not only reproduce the data from all past functional experiments but could also be interrogated to suggest interventions and predict outcomes.

It was specifically analyzed to suggest a treatment that would break the concordance among melanocyte decision-making—something that was not previously achieved. The system analyzed this evolved network's state space and made a hypothesis about what process enabled melanocytes to make decisions; it suggested a complex intervention—two drugs and a protein misexpression, which when tested at the bench, produced the first discordant tadpoles containing both normal and converted melanocytes. 202 While this work remains to be fully spatialized and integrated with known long-range bioelectric pathways, it represents a roadmap for using machine learning to discover human-understandable models of complex system-level events, make quantitative predictions, and suggest candidate therapeutics that can be tested in vivo .

## Conclusions

There is an urgent need to both understand the mechanism of metastasis and develop new treatment strategies. Bioelectric signaling in cancer and particularly metastasis is a growing field of study, which has demonstrated importance in many of the key mechanisms of metastasis. Most of the data to date focus on the processes of cell migration and invasion, highlighting a lack of insight into the role of bioelectricity in other stages of metastasis such as intra/extravasation and colonization.

At the cellular level, ion flux mediated by ion channels and V mem has been shown to control cell migration cytoskeletal machinery, protease activity, and pH, and cell volume changes. At the tissue level, EFs can alter V mem and ion flux propagated over multiple cells, and even affect cells in other areas of the body, which may provide a new understanding of cell metastasis. These findings suggest that bioelectric signaling pathways may be potential targets for the detection, monitoring, and treatment of metastatic cancer, although more work needs to be done to develop both the tools to study this phenomenon and improve the ways of predicting potential targets. Both ion channel drugs, and channel genes, need to be modeled as components of decision-making at the cellular, tissue, and whole-organism levels—not merely local molecular pathway components. By investigating bioelectric control of cancer metastasis, we can refine our understanding of metastasis, leading to the development of novel treatments for patients with metastatic disease.

## Authors' Contributions

S.L.P. conceived of this topic and designed an outline. S.L.P., M.L., and M.J.O. contributed to the writing and editing of this manuscript. All coauthors have reviewed and approved of the manuscript before submission.

## Disclaimer

This manuscript has been submitted solely to this journal and is not published, in press, or submitted elsewhere.

## Author Disclosure Statement

No competing financial interests exist.

## Funding Information

The authors would like to acknowledge support from the Allen Discovery Center program through The Paul G. Allen Frontiers Group (12171) to ML, NCI Pathway to Independence Award R00-CA207866-04 to MJO, start-up funds from the Tufts University School of Engineering to MJO and a Tufts Collaborates Award to MJO and ML from the Tufts Office of the Provost.

## References

- 1. Burr HS.Changes in the field properties of mice with transplanted tumors. Yale J Biol Med 1941;13:783–788 [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 2. Chitty JL, Filipe EC, Lucas MC, et al. Recent advances in understanding the complexities of metastasis. F1000Res 2018.  [Epub ahead of print]; DOI: 10.12688/f1000research.15064.2 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 3. Lambert AW, Pattabiraman DR, Weinberg RA. Emerging biological principles of metastasis. Cell 2017.  [Epub ahead of print]; DOI: 10.1016/j.cell.2016.11.037 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 4. Oudin MJ, Weaver VM. Physical and chemical gradients in the tumor microenvironment regulate tumor cell invasion, migration, and metastasis. Cold Spring Harb Symp Quant Biol 2016;81:189–205 [ DOI ] [ PubMed ] [ Google Scholar ]

- 5. Oudin MJ, Jonas O, Kosciuk T, et al. Tumor cell-driven extracellular matrix remodeling drives haptotaxis during metastatic progression. Cancer Discov 2016;6:516–531 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 6. Roussos ET, Condeelis JS, Patsialou A. Chemotaxis in cancer. Nat Rev Cancer 2011;11:573–587 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 7. Bear JE, Haugh JM. Directed migration of mesenchymal cells: Where signaling and the cytoskeleton meet. Curr Opin Cell Biol 2014;30:74–82 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 8. Caswell PT, Zech T. Actin-based cell protrusion in a 3D matrix. Trends Cell Biol 2018;28:823–834 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 9. DeMali KA.Coupling membrane protrusion and cell adhesion. J Cell Sci 2003;116:2389–2397 [ DOI ] [ PubMed ] [ Google Scholar ]

- 10. Harney AS, Arwert EN, Entenberg D, et al. Real-time imaging reveals local, transient vascular permeability, and tumor cell intravasation stimulated by TIE2hi macrophage-derived VEGFA. Cancer Discov 2015;5:932–943 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 11. Le Clainche C, Carlier M-F. Regulation of actin assembly associated with protrusion and adhesion in cell migration. Physiol Rev 2008;88:489–513 [ DOI ] [ PubMed ] [ Google Scholar ]

- 12. Overholtzer M, Mailleux AA, Mouneimne G, et al. A nonapoptotic cell death process, entosis, that occurs by cell-in-cell invasion. Cell 2007;131:966–979 [ DOI ] [ PubMed ] [ Google Scholar ]

- 13. Aceto N, Toner M, Maheswaran S, et al. En route to metastasis: Circulating tumor cell clusters and epithelial-to-mesenchymal transition. Trends Cancer 2015;1:44–52 [ DOI ] [ PubMed ] [ Google Scholar ]

- 14. Chang YS, di Tomaso E, McDonald DM, et al. Mosaic blood vessels in tumors: Frequency of cancer cells in contact with flowing blood. Proc Natl Acad Sci U S A 2000;97:14608–14613 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Luzzi KJ, MacDonald IC, Schmidt EE, et al. Multistep nature of metastatic inefficiency. Am J Pathol 1998;153:865–873 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 16. Sosa MS, Bragado P, Aguirre-Ghiso JA. Mechanisms of disseminated cancer cell dormancy: An awakening field. Nat Rev Cancer 2014;14:611–622 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 17. Paget S.The distribution of secondary growths in cancer of the breast. Lancet 1889;133:571–573 [ PubMed ] [ Google Scholar ]

- 18. Ghajar CM.Metastasis prevention by targeting the dormant niche. Nat Rev Cancer 2015;15:238–247 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 19. Anderson RL, Balasas T, Callaghan J, et al. A framework for the development of effective anti-metastatic agents. Nat Rev Clin Oncol 2019;16:185–204 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 20. Steeg PS.Targeting metastasis. Nat Rev Cancer 2016;16:201–218 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 21. van de Vijver MJ, He YD, van't Veer LJ, et al. A gene-expression signature as a predictor of survival in breast cancer. N Engl J Med 2002;347:1999–2009 [ DOI ] [ PubMed ] [ Google Scholar ]

- 22. Harbour JW.A prognostic test to predict the risk of metastasis in uveal melanoma based on a 15-gene expression profile. Methods Mol Biol 2014;1102:427–440 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 23. Bates E.Ion channels in development and cancer. Annu Rev Cell Dev Biol 2015;31:231–247 [ DOI ] [ PubMed ] [ Google Scholar ]

- 24. Mathews J, Levin M. The body electric 2.0: Recent advances in developmental bioelectricity for regenerative and synthetic bioengineering. Curr Opin Biotechnol 2018;52:134–144 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 25. Chernet B, Levin M. Endogenous voltage potentials and the microenvironment: Bioelectric signals that reveal, induce and normalize cancer. J Clin Exp Oncol 2013;Suppl 1:S1–002 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 26. Funk RHW.Endogenous electric fields as guiding cue for cell migration. Front Physiol 2015;6:1–8 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 27. Levin M, Martyniuk CJ. The bioelectric code: An ancient computational medium for dynamic control of growth and form. Biosystems 2018;164:76–93 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 28. Al Ahmad M, Al Natour Z, Mustafa F, et al. Electrical characterization of normal and cancer cells. IEEE Access 2018;6:25979–25986 [ Google Scholar ]

- 29. Blackiston DJ, McLaughlin KA, Levin M. Bioelectric controls of cell proliferation: Ion channels, membrane voltage and the cell cycle. Cell Cycle 2009;8:3527–3536 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 30. Wright SH.Generation of resting membrane potential. Adv Physiol Educ 2004;28:139–142 [ DOI ] [ PubMed ] [ Google Scholar ]

- 31. Levin M.Molecular bioelectricity: How endogenous voltage potentials control cell behavior and instruct pattern regulation in vivo. Mol Biol Cell 2014;25:3835–3850 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 32. McLaughlin KA, Levin M. Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form. Dev Biol 2018;433:177–189 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 33. Sundelacruz S, Levin M, Kaplan DL. Depolarization alters phenotype, maintains plasticity of predifferentiated mesenchymal stem cells. Tissue Eng Part A 2013;19:1889–1908 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Forrester JV, Lois N, Zhao M, et al. The spark of life: The role of electric fields in regulating cell behaviour using the eye as a model system. Ophthalmic Res 2007;39:4–16 [ DOI ] [ PubMed ] [ Google Scholar ]

- 35. McCaig CD, Rajnicek AM, Song B, et al. Controlling cell behavior electrically: Current views and future potential. Physiol Rev 2005;85:943–978 [ DOI ] [ PubMed ] [ Google Scholar ]

- 36. Thrivikraman G, Boda SK, Basu B. Unraveling the mechanistic effects of electric field stimulation towards directing stem cell fate and function: A tissue engineering perspective. Biomaterials 2018;150:60–86 [ DOI ] [ PubMed ] [ Google Scholar ]

- 37. Messerli MA, Graham DM. Extracellular electrical fields direct wound healing and regeneration. Biol Bull 2011;221:79–92 [ DOI ] [ PubMed ] [ Google Scholar ]

- 38. Ren X, Sun H, Liu J, et al. Keratinocyte electrotaxis induced by physiological pulsed direct current electric fields. Bioelectrochemistry 2019;127:113–124 [ DOI ] [ PubMed ] [ Google Scholar ]

- 39. Du Bois-Reymond E.Reden von Emil Du Bois-Reymond (Vol. 1), 1886. Von Veit & Company. Available at: https://books.google.ca/books?hl=en&lr=&id=SSkJAAAAIAAJ&oi=fnd&pg=PA1&dq=Emil+Du+Bois-Reymond+&ots=L3ywQ4WN8-&sig=2X_mme32GzjPIqUzx_xVawl9HlM#v=onepage&q=Emil Du Bois-Reymond&f = false (Last accessed August5, 2019)

- 40. Cone CD .,  Jr.Variation of the transmembrane potential level as a basic mechanism of mitosis control. Oncology 1970;24:438–470 [ DOI ] [ PubMed ] [ Google Scholar ]

- 41. Cone CD.Unified theory on the basic mechanism of normal mitotic control and oncogenesis. J Theor Biol 1971;30:151–181 [ DOI ] [ PubMed ] [ Google Scholar ]

- 42. Cone CD.The role of the surface electrical transmembrane potential in normal and malignant mitogenesis. Ann N Y Acad Sci 1974;238:420–435 [ DOI ] [ PubMed ] [ Google Scholar ]

- 43. Faupel M, Vanel D, Barth V, et al. Electropotential evaluation as a new technique for diagnosing breast lesions. Eur J Radiol 1997;24:33–38 [ DOI ] [ PubMed ] [ Google Scholar ]

- 44. Cuzick J, Holland R, Barth V, et al. Electropotential measurements as a new diagnostic modality for breast cancer. Lancet 1998;352:359–363 [ DOI ] [ PubMed ] [ Google Scholar ]

- 45. Williams S, Bateman A, O'Kelly I. Altered expression of two-pore domain potassium (K2P) channels in cancer. PLoS One 2013;8:e74589. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 46. Roger S, Besson P, Le Guennec J-Y. Involvement of a novel fast inward sodium current in the invasion capacity of a breast cancer cell line. Biochim Biophys Acta 2003;1616:107–111 [ DOI ] [ PubMed ] [ Google Scholar ]

- 47. Prevarskaya N, Skryma R, Shuba Y. Ion channels and the hallmarks of cancer. Trends Mol Med 2010;16:107–121 [ DOI ] [ PubMed ] [ Google Scholar ]

- 48. Ko J-H, Ko EA, Gu W, et al. Expression profiling of ion channel genes predicts clinical outcome in breast cancer. Mol Cancer 2013;12:106. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 49. Isbilen B, Fraser SP, Djamgoz MBA. Docosahexaenoic acid (omega-3) blocks voltage-gated sodium channel activity and migration of MDA-MB-231 human breast cancer cells. Int J Biochem Cell Biol 2006;38:2173–2182 [ DOI ] [ PubMed ] [ Google Scholar ]

- 50. Fraser SP, Diss JKJ, Chioni AM, et al. Voltage-gated sodium channel expression and potentiation of human breast cancer metastasis. Clin Cancer Res 2005;11:5381–5389 [ DOI ] [ PubMed ] [ Google Scholar ]

- 51. Binggeli R, Weinstein RC. Membrane potentials and sodium channels: Hypotheses for growth regulation and cancer formation based on changes in sodium channels and gap junctions. J Theor Biol 1986;123:377–401 [ DOI ] [ PubMed ] [ Google Scholar ]

- 52. Schwab A, Fabian A, Hanley PJ, et al. Role of ion channels and transporters in cell migration. Physiol Rev 2012;92:1865–1913 [ DOI ] [ PubMed ] [ Google Scholar ]

- 53. Stock C, Ludwig FT, Hanley PJ, et al. Roles of ion transport in control of cell motility. Compr Physiol 2013;3:59–119 [ DOI ] [ PubMed ] [ Google Scholar ]

- 54. Prevarskaya N, Skryma R, Shuba Y. Ion channels in cancer: Are cancer hallmarks oncochannelopathies? Physiol Rev 2018;98:559–621 [ DOI ] [ PubMed ] [ Google Scholar ]

- 55. Huber SM.Oncochannels. Cell Calcium 2013;53:241–255 [ DOI ] [ PubMed ] [ Google Scholar ]

- 56. Zhou T, Ko J-H, Bang H, et al. Expression profiling of ion channel genes predicts clinical outcome in breast cancer. Mol Cancer 2013;12:106. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 57. Ko J-H, Gu W, Lim I, et al. Ion channel gene expression in lung adenocarcinoma: Potential role in prognosis and diagnosis. PLoS One 2014;9:e86569. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 58. Wang R, Gurguis CI, Gu W, et al. Ion channel gene expression predicts survival in glioma patients. Sci Rep 2015;5:11593. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 59. Denker SP, Barber DL. Cell migration requires both ion translocation and cytoskeletal anchoring by the Na-H exchanger NHE1. J Cell Biol 2002;159:1087–1096 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 60. Brisson L, Gillet L, Calaghan S, et al. NaV1.5 enhances breast cancer cell invasiveness by increasing NHE1-dependent H+ efflux in caveolae. Oncogene 2011;30:2070–2076 [ DOI ] [ PubMed ] [ Google Scholar ]

- 61. Potier M, Joulin V, Roger S, et al. Identification of SK3 channel as a new mediator of breast cancer cell migration. Mol Cancer Ther 2006;5:2946–2953 [ DOI ] [ PubMed ] [ Google Scholar ]

- 62. Guéguinou M, Harnois T, Crottes D, et al. SK3/TRPC1/Orai1 complex regulates SOCE-dependent colon cancer cell migration: A novel opportunity to modulate anti-EGFR mAb action by the alkyl-lipid Ohmline. Oncotarget 2016;7:36168–36184 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 63. Jacquemet G, Baghirov H, Georgiadou M, et al. L-type calcium channels regulate filopodia stability and cancer cell invasion downstream of integrin signalling. Nat Commun 2016;7:13297. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 64. Hegle AP, Marble DD, Wilson GF. A voltage-driven switch for ion-independent signaling by ether-à-go-go K+ channels. Proc Natl Acad Sci U S A 2006;103:2886–2891 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 65. Ouadid-Ahidouch H, Dhennin-Duthille I, Gautier M, et al. TRP calcium channel and breast cancer: Expression, role and correlation with clinical parameters. Bull Cancer 2012;99:655–664 [ DOI ] [ PubMed ] [ Google Scholar ]

- 66. Pu J, McCaig CD, Cao L, et al. EGF receptor signalling is essential for electric-field-directed migration of breast cancer cells. J Cell Sci 2007;120:3395–3403 [ DOI ] [ PubMed ] [ Google Scholar ]

- 67. Chao L, Tsao S, Chao PG, et al. Lipid rafts sense and direct electric field-induced migration. Proc Natl Acad Sci U S A 2017;114:8568–8573 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 68. Babona-Pilipos R, Liu N, Pritchard-Oh A, et al. Calcium influx differentially regulates migration velocity and directedness in response to electric field application. Exp Cell Res 2018;368:202–214 [ DOI ] [ PubMed ] [ Google Scholar ]

- 69. Stock C, Mueller M, Kraehling H, et al. pH nanoenvironment at the surface of single melanoma cells. Cell Physiol Biochem 2007;20:679–686 [ DOI ] [ PubMed ] [ Google Scholar ]

- 70. Kohn E, Jacobs W, Kim Y, et al. Calcium influx modulates expression of matrix metalloproteinase-2 (72-kDa type IV collagenase, gelatinase A). J Biol Chem 1994;269:21505–21511 [ PubMed ] [ Google Scholar ]

- 71. Davis FM, Azimi I, Faville RA, et al. Induction of epithelial–mesenchymal transition (EMT) in breast cancer cells is calcium signal dependent. Oncogene 2014;33:2307–2316 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 72. Wu TTL, Peters AA, Tan PT, et al. Consequences of activating the calcium-permeable ion channel TRPV1 in breast cancer cells with regulated TRPV1 expression. Cell Calcium 2014;56:59–67 [ DOI ] [ PubMed ] [ Google Scholar ]

- 73. Monteith GR, Prevarskaya N, Roberts-Thomson SJ. The calcium-cancer signalling nexus. Nat Rev Cancer 2017;17:373–380 [ DOI ] [ PubMed ] [ Google Scholar ]

- 74. Perraud A-L, Takanishi CL, Shen B, et al. Accumulation of free ADP-ribose from mitochondria mediates oxidative stress-induced gating of TRPM2 cation channels. J Biol Chem 2005;280:6138–6148 [ DOI ] [ PubMed ] [ Google Scholar ]

- 75. Zeng X, Sikka SC, Huang L, et al. Novel role for the transient receptor potential channel TRPM2 in prostate cancer cell proliferation. Prostate Cancer Prostatic Dis 2010;13:195–201 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 76. Orfanelli U, Wenke A-K, Doglioni C, et al. Identification of novel sense and antisense transcription at the TRPM2 locus in cancer. Cell Res 2008;18:1128–1140 [ DOI ] [ PubMed ] [ Google Scholar ]

- 77. Jiang J, Li M, Yue L. Potentiation of TRPM7 inward currents by protons. J Gen Physiol 2005;126:137–150 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 78. Wang Y, Wang X, Yang Z, et al. Menthol inhibits the proliferation and motility of prostate cancer DU145 cells. Pathol Oncol Res 2012;18:903–910 [ DOI ] [ PubMed ] [ Google Scholar ]

- 79. Liu J, Chen Y, Shuai S, et al. TRPM8 promotes aggressiveness of breast cancer cells by regulating EMT via activating AKT/GSK-3β pathway. Tumor Biol 2014;35:8969–8977 [ DOI ] [ PubMed ] [ Google Scholar ]

- 80. Wondergem R, Ecay TW, Mahieu F, et al. HGF/SF and menthol increase human glioblastoma cell calcium and migration. Biochem Biophys Res Commun 2008;372:210–215 [ DOI ] [ PubMed ] [ Google Scholar ]

- 81. Perálvarez-Marín A, Doñate-Macian P, Gaudet R. What do we know about the transient receptor potential vanilloid 2 (TRPV2) ion channel? FEBS J 2013;280:5471–5487 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 82. Monet M, Lehen'kyi V, Gackiere F, et al. Role of cationic channel TRPV2 in promoting prostate cancer migration and progression to androgen resistance. Cancer Res 2010;70:1225–1235 [ DOI ] [ PubMed ] [ Google Scholar ]

- 83. Monet M, Gkika D, Lehen'kyi V, et al. Lysophospholipids stimulate prostate cancer cell migration via TRPV2 channel activation. Biochim Biophys Acta 2009;1793:528–539 [ DOI ] [ PubMed ] [ Google Scholar ]

- 84. Gambade A, Zreika S, Guéguinou M, et al. Activation of TRPV2 and BKCa channels by the LL-37 enantiomers stimulates calcium entry and migration of cancer cells. Oncotarget 2016;7:23785–23800 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 85. Yang S, Zhang JJ, Huang X-Y. Orai1 and STIM1 are critical for breast tumor cell migration and metastasis. Cancer Cell 2009;15:124–134 [ DOI ] [ PubMed ] [ Google Scholar ]

- 86. Chen Y-F, Chiu W-T, Chen Y-T, et al. Calcium store sensor stromal-interaction molecule 1-dependent signaling plays an important role in cervical cancer growth, migration, and angiogenesis. Proc Natl Acad Sci U S A 2011;108:15225–15230 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 87. Chantome A, Potier-Cartereau M, Clarysse L, et al. Pivotal role of the lipid raft SK3-orai1 complex in human cancer cell migration and bone metastases. Cancer Res 2013;73:4852–4861 [ DOI ] [ PubMed ] [ Google Scholar ]

- 88. Kato Y, Ozawa S, Tsukuda M, et al. Acidic extracellular pH increases calcium influx-triggered phospholipase D activity along with acidic sphingomyelinase activation to induce matrix metalloproteinase-9 expression in mouse metastatic melanoma. FEBS J 2007;274:3171–3183 [ DOI ] [ PubMed ] [ Google Scholar ]

- 89. Hung W-C, Yang JR, Yankaskas CL, et al. Confinement sensing and signal optimization via Piezo1/PKA and myosin II pathways. Cell Rep 2016;15:1430–1441 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 90. Pardo-Pastor C, Rubio-Moscardo F, Vogel-González M, et al. Piezo2 channel regulates RhoA and actin cytoskeleton to promote cell mechanobiological responses. Proc Natl Acad Sci U S A 2018;115:1925–1930 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 91. Chen X, Wanggou S, Bodalia A, et al. A feedforward mechanism mediated by mechanosensitive ion channel PIEZO1 and tissue mechanics promotes glioma aggression. Neuron 2018;100:799–815
.e7 [ DOI ] [ PubMed ] [ Google Scholar ]

- 92. Carrithers MD, Chatterjee G, Carrithers LM, et al. Regulation of podosome formation in macrophages by a splice variant of the sodium channel SCN8A. J Biol Chem 2009;284:8114–8126 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 93. Gillet L, Roger S, Besson P, et al. Voltage-gated sodium channel activity promotes cysteine cathepsin-dependent invasiveness and colony growth of human cancer cells. J Biol Chem 2009;284:8680–8691 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 94. Chioni A-M, Shao D, Grose R, et al. Protein kinase A and regulation of neonatal Nav1.5 expression in human breast cancer cells: Activity-dependent positive feedback and cellular migration. Int J Biochem Cell Biol 2010;42:346–358 [ DOI ] [ PubMed ] [ Google Scholar ]

- 95. Xu S, Liu C, Ma Y, et al. Potential roles of amiloride-sensitive sodium channels in cancer development. Biomed Res Int 2016;2016:2190216. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 96. Black JA, Waxman SG. Noncanonical roles of voltage-gated sodium channels. Neuron 2013;80:280–291 [ DOI ] [ PubMed ] [ Google Scholar ]

- 97. Rizaner N, Onkal R, Fraser SP, et al. Intracellular calcium oscillations in strongly metastatic human breast and prostate cancer cells: Control by voltage-gated sodium channel activity. Eur Biophys J 2016;45:735–748 [ DOI ] [ PubMed ] [ Google Scholar ]

- 98. Nelson M, Millican-Slater R, Forrest LC, et al. The sodium channel β1 subunit mediates outgrowth of neurite-like processes on breast cancer cells and promotes tumour growth and metastasis. Int J Cancer 2014;135:2338–2351 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 99. Hernandez-Plata E, Ortiz CS, Marquina-Castillo B, et al. Overexpression of NaV1.6 channels is associated with the invasion capacity of human cervical cancer. Int J Cancer 2012;130:2013–2023 [ DOI ] [ PubMed ] [ Google Scholar ]

- 100. Ding Y, Brackenbury WJ, Onganer PU, et al. Epidermal growth factor upregulates motility of Mat-LyLu rat prostate cancer cells partially via voltage-gated Na + channel activity. J Cell Physiol 2008;215:77–81 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 101. Abdul M, Hoosein N. Voltage-gated sodium ion channels in prostate cancer: Expression and activity. Anticancer Res 2002;22:1727–1730 [ PubMed ] [ Google Scholar ]

- 102. Brackenbury WJ, Djamgoz MBA. Activity-dependent regulation of voltage-gated Na + channel expression in Mat-LyLu rat prostate cancer cell line. J Physiol 2006;573:343–356 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 103. Brackenbury WJ, Djamgoz MBA. Nerve growth factor enhances voltage-gated Na+ channel activity and Transwell migration in Mat-LyLu rat prostate cancer cell line. J Cell Physiol 2007;210:602–608 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 104. Diss JKJ, Archer SN, Hirano J, et al. Expression profiles of voltage-gated Na+ channel?-subunit genes in rat and human prostate cancer cell lines. Prostate 2001;48:165–178 [ DOI ] [ PubMed ] [ Google Scholar ]

- 105. Kaya H, Yamaci RF, Foster CS, et al. Neonatal Nav1.5 protein expression in normal adult human tissues and breast cancer. Pathol Res Pract 2017;213:900–907 [ DOI ] [ PubMed ] [ Google Scholar ]

- 106. Roger S, Rollin J, Barascu A, et al. Voltage-gated sodium channels potentiate the invasive capacities of human non-small-cell lung cancer cell lines. Int J Biochem Cell Biol 2007;39:774–786 [ DOI ] [ PubMed ] [ Google Scholar ]

- 107. Campbell TM, Main MJ, Fitzgerald EM. Functional expression of the voltage-gated Na + -channel Nav1.7 is necessary for EGF-mediated invasion in human non-small cell lung cancer cells. J Cell Sci 2013;126:4939–4949 [ DOI ] [ PubMed ] [ Google Scholar ]

- 108. Onkal R, Mattis JH, Fraser SP, et al. Alternative splicing of Nav1.5: An electrophysiological comparison of “neonatal” and “adult” isoforms and critical involvement of a lysine residue. J Cell Physiol 2008;216:716–726 [ DOI ] [ PubMed ] [ Google Scholar ]

- 109. Brackenbury WJ, Chioni A-M, Diss JKJ, et al. The neonatal splice variant of Nav1.5 potentiates in vitro invasive behaviour of MDA-MB-231 human breast cancer cells. Breast Cancer Res Treat 2007;101:149–160 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 110. Cameron IL, Smith NK, Pool TB, et al. Intracellular concentration of sodium and other elements as related to mitogenesis and oncogenesis in vivo. Cancer Res 1980;40:1493–1500 [ PubMed ] [ Google Scholar ]

- 111. House CD, Wang B-D, Ceniccola K, et al. Voltage-gated Na+ channel activity increases colon cancer transcriptional activity and invasion via persistent MAPK signaling. Sci Rep 2015;5:11541. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 112. Oser M, Mader CC, Gil-Henn H, et al. Specific tyrosine phosphorylation sites on cortactin regulate Nck1-dependent actin polymerization in invadopodia. J Cell Sci 2010;123:3662–3673 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 113. Callies C, Fels J, Liashkovich I, et al. Membrane potential depolarization decreases the stiffness of vascular endothelial cells. J Cell Sci 2011;124:1936–1942 [ DOI ] [ PubMed ] [ Google Scholar ]

- 114. Chioni A-M, Brackenbury WJ, Calhoun JD, et al. A novel adhesion molecule in human breast cancer cells: Voltage-gated Na+ channel β1 subunit. Int J Biochem Cell Biol 2009;41:1216–1227 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 115. Cardone RA, Casavola V, Reshkin SJ. The role of disturbed pH dynamics and the Na+/H+ exchanger in metastasis. Nat Rev Cancer 2005;5:786–795 [ DOI ] [ PubMed ] [ Google Scholar ]

- 116. Shimoda LA, Fallon M, Pisarcik S, et al. HIF-1 regulates hypoxic induction of NHE1 expression and alkalinization of intracellular pH in pulmonary arterial myocytes. Am J Physiol Cell Mol Physiol 2006;291:L941–L949 [ DOI ] [ PubMed ] [ Google Scholar ]

- 117. Kaverina I, Krylyshkina O, Small JV. Regulation of substrate adhesion dynamics during cell motility. Int J Biochem Cell Biol 2002;34:746–761 [ DOI ] [ PubMed ] [ Google Scholar ]

- 118. Fukushiro-Lopes DF, Hegel AD, Rao V, et al. Preclinical study of a Kv11.1 potassium channel activator as antineoplastic approach for breast cancer. Oncotarget 2018;9:3321–3337 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 119. Lallet-Daher H, Roudbaraki M, Bavencoffe A, et al. Intermediate-conductance Ca 2+ -activated K + channels (IK Ca1 ) regulate human prostate cancer cell proliferation through a close control of calcium entry. Oncogene 2009;28:1792. [ DOI ] [ PubMed ] [ Google Scholar ]

- 120. Zhang P, Yang X, Yin Q, et al. Inhibition of SK4 potassium channels suppresses cell proliferation, migration and the epithelial-mesenchymal transition in triple-negative breast cancer cells. PLoS One 2016;11:1–17 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 121. Kamouchi M, Droogmans G, Nilius B. 1999. Membrane potential as a modulator of the free intracellular Ca 2+ concentration in agonist-activated endothelial cells. Available at: www.gpb.sav.sk/1999/1999_02_199.pdf (Last accessed May8, 2019) [ PubMed ]

- 122. Roger S, Jelassi B, Couillin I, et al. Understanding the roles of the P2X7 receptor in solid tumour progression and therapeutic perspectives. Biochim Biophys Acta 2015;1848:2584–2602 [ DOI ] [ PubMed ] [ Google Scholar ]

- 123. Chantome A, Girault A, Potier M, et al. KCa2.3 channel-dependent hyperpolarization increases melanoma cell motility. Exp Cell Res 2009;315:3620–3630 [ DOI ] [ PubMed ] [ Google Scholar ]

- 124. Haren N, Khorsi H, Faouzi M, et al. Intermediate conductance Ca2+ activated K+ channels are expressed and functional in breast adenocarcinomas: Correlation with tumour grade and metastasis status. Histol Histopathol 2010;25:1247–1255 [ DOI ] [ PubMed ] [ Google Scholar ]

- 125. Jäger H, Dreker T, Buck A, et al. Blockage of intermediate-conductance Ca2+-activated K+ channels inhibit human pancreatic cancer cell growth in vitro. Mol Pharmacol 2004;65:630–638 [ DOI ] [ PubMed ] [ Google Scholar ]

- 126. Pedersen SF, Stock C. Ion channels and transporters in cancer: Pathophysiology, regulation, and clinical potential. Cancer Res 2013;73:1658–1661 [ DOI ] [ PubMed ] [ Google Scholar ]

- 127. Huang X, He Y, Dubuc AM, et al. EAG2 potassium channel with evolutionarily conserved function as a brain tumor target. Nat Neurosci 2015;18:1236–1246 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 128. Cuddapah VA, Sontheimer H. Molecular interaction and functional regulation of ClC-3 by Ca2+/calmodulin-dependent protein kinase II (CaMKII) in human malignant glioma. J Biol Chem 2010;285:11188–11196 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 129. Ransom CB, O'Neal JT, Sontheimer H. Volume-activated chloride currents contribute to the resting conductance and invasive migration of human glioma cells. J Neurosci 2001;21:7674–7683 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 130. Soroceanu L, Manning TJ, Sontheimer H. Modulation of glioma cell migration and invasion using Cl − and K + ion channel blockers. J Neurosci 1999;19:5942–5954 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 131. Watkins S, Sontheimer H. Hydrodynamic cellular volume changes enable glioma cell invasion. J Neurosci 2011;31:17250–17259 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 132. Pietak A, Levin M. Bioelectric gene and reaction networks: Computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation. J R Soc Interface 2017;14:20170425. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 133. Tseng A-S, Levin M. Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration. Anat Rec (Hoboken) 2012;295:1541–1551 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 134. Fukumoto T, Blakely R, Levin M. Serotonin transporter function is an early step in left-right patterning in chick and frog embryos. Dev Neurosci 2005;27:349–363 [ DOI ] [ PubMed ] [ Google Scholar ]

- 135. Zhou Y, Wong C-O, Cho KJ, et al. Membrane potential modulates plasma membrane phospholipid dynamics and K-Ras signaling. Science 2015;349:873–876 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 136. Blackiston D, Adams DS, Lemire JM, et al. Transmembrane potential of GlyCl-expressing instructor cells induces a neoplastic-like conversion of melanocytes via a serotonergic pathway. Dis Model Mech 2010;4:67–85 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 137. Pai VP, Aw S, Shomrat T, et al. Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis. Development 2012;139:313–323 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 138. Woodfork KA, Wonderlin WF, Peterson VA, et al. Inhibition of ATP-sensitive potassium channels causes reversible cell-cycle arrest of human breast cancer cells in tissue culture. J Cell Physiol 1995;162:163–171 [ DOI ] [ PubMed ] [ Google Scholar ]

- 139. Strobl JS, Cather C, Wang S, et al. Evidence for an early G1 ionic event necessary for cell cycle progression and survival in the MCF-7 human breast carcinoma cell line. J Cell Physiol 2002;176:456–464 [ DOI ] [ PubMed ] [ Google Scholar ]

- 140. Djamgoz M.Biophysics of cancer: Cellular excitability (&quot;CELEX&quot;) hypothesis of metastasis. J Clin Exp Oncol 2014.  [Epub ahead of print]; DOI: 10.4172/2324-9110.S1-005 [ DOI ] [ Google Scholar ]

- 141. Chernet BT, Levin M. Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model. Dis Model Mech 2013;6:595–607 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 142. Chernet B, Levin M. Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range. Oncotarget 2014;5:3287–3306 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 143. Chernet BT, Adams DS, Lobikin M, et al. Use of genetically encoded, light-gated ion translocators to control tumorigenesis. Oncotarget 2016;7:19575–19588 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 144. Pillozzi S, Arcangeli A.Physical and functional interaction between integrins and hERG1 channels in cancer cells. New York, NY: Springer, 2010:55–67 [ DOI ] [ PubMed ] [ Google Scholar ]

- 145. Becchetti A, Crescioli S, Zanieri F, et al. The conformational state of hERG1 channels determines integrin association, downstream signaling, and cancer progression. Sci Signal 2017;10:eaaf3236. [ DOI ] [ PubMed ] [ Google Scholar ]

- 146. Scharenberg AM.TRPM2 and TRPM7: Channel/enzyme fusions to generate novel intracellular sensors. Pflügers Arch 2005;451:220–227 [ DOI ] [ PubMed ] [ Google Scholar ]

- 147. Pai VP, Martyniuk CJ, Echeverri K, et al. Genome-wide analysis reveals conserved transcriptional responses downstream of resting potential change in Xenopus embryos, axolotl regeneration, and human mesenchymal cell differentiation. Regeneration 2016;3:3–25 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 148. El Chemaly A, Okochi Y, Sasaki M, et al. VSOP/Hv1 proton channels sustain calcium entry, neutrophil migration, and superoxide production by limiting cell depolarization and acidification. J Exp Med 2010;207:129–139 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 149. Mycielska ME, Djamgoz MBA. Cellular mechanisms of direct-current electric field effects: Galvanotaxis and metastatic disease. J Cell Sci 2004;117:1631–1639 [ DOI ] [ PubMed ] [ Google Scholar ]

- 150. Zhao M.Electrical fields in wound healing-An overriding signal that directs cell migration. Semin Cell Dev Biol 2009;20:674–682 [ DOI ] [ PubMed ] [ Google Scholar ]

- 151. Zhao M, Song B, Pu J, et al. Electrical signals control wound healing through phosphatidylinositol-3-OH kinase-γ and PTEN. Nature 2006;442:457–460 [ DOI ] [ PubMed ] [ Google Scholar ]

- 152. Wirtz D, Konstantopoulos K, Searson PC. The physics of cancer: The role of physical interactions and mechanical forces in metastasis. Nat Rev Cancer 2011;11:512–522 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 153. Wu D, Ma X, Lin F. DC electric fields direct breast cancer cell migration, induce EGFR polarization, and increase the intracellular level of calcium ions. Cell Biochem Biophys 2013;67:1115–1125 [ DOI ] [ PubMed ] [ Google Scholar ]

- 154. Li Y, Yu WK, Chen L, et al. Electrotaxis of tumor-initiating cells of H1975 lung adenocarcinoma cells is associated with both activation of stretch-activated cation channels (SACCs) and internal calcium release. Bioelectrochemistry 2018;124:80–92 [ DOI ] [ PubMed ] [ Google Scholar ]

- 155. Borys P.On the biophysics of cathodal galvanotaxis in rat prostate cancer cells: Poisson-Nernst-Planck equation approach. Eur Biophys J 2012;41:527–534 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 156. Finkelstein EI, Chao PG, Hung CT, et al. Electric field-induced polarization of charged cell surface proteins does not determine the direction of galvanotaxis. Cell Motil Cytoskeleton 2007;64:833–846 [ DOI ] [ PubMed ] [ Google Scholar ]

- 157. Fang KS, Farboud B, Nuccitelli R, et al. Migration of human keratinocytes in electric fields requires growth factors and extracellular calcium. J Invest Dermatol 1998;111:751–756 [ DOI ] [ PubMed ] [ Google Scholar ]

- 158. Trollinger DR, Rivkah Isseroff R, Nuccitelli R. Calcium channel blockers inhibit galvanotaxis in human keratinocytes. J Cell Physiol 2002;193:1–9 [ DOI ] [ PubMed ] [ Google Scholar ]

- 159. Nakajima K, Penninger JM, Zhu K, et al. KCNJ15/Kir4.2 couples with polyamines to sense weak extracellular electric fields in galvanotaxis. Nat Commun 2015;6:1–10 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 160. Djamgoz MBA, Mycielska M, Madeja Z, et al. Directional movement of rat prostate cancer cells in direct-current electric field: involvement of voltagegated Na+ channel activity. J Cell Sci 2001;114(Pt 14):2697–2705 [ DOI ] [ PubMed ] [ Google Scholar ]

- 161. Dutta S, Lopez Charcas O, Tanner S, et al. Discovery and evaluation of nNav1.5 sodium channel blockers with potent cell invasion inhibitory activity in breast cancer cells. Bioorganic Med Chem 2018;26:2428–2436 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 162. Fraser SP, Grimes JA, Diss JKJ, et al. Predominant expression of Kv1.3 voltage-gated K+ channel subunit in rat prostate cancer cell lines: Electrophysiological, pharmacological and molecular characterisation. Pflugers Arch Eur J Physiol 2003;446:559–571 [ DOI ] [ PubMed ] [ Google Scholar ]

- 163. Huang Y-J, Hoffmann G, Wheeler B, et al. Cellular microenvironment modulates the galvanotaxis of brain tumor initiating cells. Sci Rep 2016;6:21583. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 164. Lalli ML, Asthagiri AR. Investigating electrotaxis of the non-transformed MCF-10A mammary epithelial cell line. Proc IEEE Annu Northeast Bioeng Conf NEBEC 2014; 2014-Decem:1–2 [ Google Scholar ]

- 165. Laird DW, Fistouris P, Batist G, et al. 1999. Deficiency of Connexin43 gap junctions is an independent marker for breast tumors 1. Available at: http://cancerres.aacrjournals.org/content/59/16/4104.full-text.pdf (Last accessed May16, 2019) [ PubMed ]

- 166. Eghbali B, Kessler JA, Reid LM, et al. 1991. Involvement of gap junctions in tumorigenesis: Transfection of tumor cells with connexin 32 cDNA retards growth in vivo (growth control/mRNA/intercelfular communicaon/ion channels/electrical coupling). Available at: https://www.pnas.org/content/pnas/88/23/10701.full.pdf (Last accessed May16, 2019) [ DOI ] [ PMC free article ] [ PubMed ]

- 167. Saunders MM, Seraj MJ, Li Z, et al. Breast cancer metastatic potential correlates with a breakdown in homospecific and heterospecific gap junctional intercellular communication. Cancer Res 2001;61:1765–1767 [ PubMed ] [ Google Scholar ]

- 168. Zibara K, Awada Z, Dib L, et al. Anti-angiogenesis therapy and gap junction inhibition reduce MDA-MB-231 breast cancer cell invasion and metastasis in vitro and in vivo. Sci Rep 2015;5:12598. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 169. Wortzel I, Dror S, Kenific CM, et al. Exosome-mediated metastasis: Communication from a distance. Dev Cell 2019;49:347–360 [ DOI ] [ PubMed ] [ Google Scholar ]

- 170. Burr HS, Strong LC, Smith GM. Bio-electric correlates of methylcolanthrene-induced tumors in mice. Yale J Biol Med 1938;10:539–544 [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 171. Busse SM, McMillen PT, Levin M. Cross-limb communication during Xenopus hindlimb regenerative response: Non-local bioelectric injury signals. Development 2018;145:dev164210. [ DOI ] [ PubMed ] [ Google Scholar ]

- 172. Pai VP, Lemire JM, Chen Y, et al. Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS. Int J Dev Biol 2015;59:327–340 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 173. Chernet BT, Fields C, Levin M. Long-range gap junctional signaling controls oncogene-mediated tumorigenesis in Xenopus laevis embryos. Front Physiol 2015;6:1–15 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 174. Chernet BT, Levin M. Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range. Oncotarget 2014;5:3287–3306 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 175. Moore D, Walker SI, Levin M. Cancer as a disorder of patterning information: Computational and biophysical perspectives on the cancer problem. Converg Sci Phys Oncol 2017;3:043001 [ Google Scholar ]

- 176. Davila AF, Zamorano P. Cancer tumors as Metazoa 1.0: Tapping genes of ancient ancestors. Phys Biol 2011;8:015001. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 177. Levin M, Pezzulo G, Finkelstein JM. Endogenous bioelectric signaling networks: Exploiting voltage gradients for control of growth and form. Annu Rev Biomed Eng 2017;19:353–387 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 178. Morokuma J, Blackiston D, Adams DS, et al. Modulation of potassium channel function confers a hyperproliferative invasive phenotype on embryonic stem cells. Proc Natl Acad Sci U S A 2008;105:16608–16613 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 179. Lobikin M, Lobo D, Blackiston DJ, et al. Serotonergic regulation of melanocyte conversion: A bioelectrically regulated network for stochastic all-or-none hyperpigmentation. Sci Signal 2015;8:34–38 [ DOI ] [ PubMed ] [ Google Scholar ]

- 180. Coogan PF, Strom BL, Rosenberg L. Antidepressant use and colorectal cancer risk. Pharmacoepidemiol Drug Saf 2009;18:1111–1114 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 181. Chubak J, Boudreau DM, Rulyak SJ, et al. Colorectal cancer risk in relation to antidepressant medication use. Int J Cancer 2011;128:227–232 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 182. Walker AJ, Card T, Bates TE, et al. Tricyclic antidepressants and the incidence of certain cancers: A study using the GPRD. Br J Cancer 2011;104:193–197 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 183. Lobikin M, Chernet B, Lobo D, et al. Resting potential, oncogene-induced tumorigenesis, and metastasis: The bioelectric basis of cancer in vivo . Phys Biol 2012;9:065002. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 184. Inagaki S, Tsutsui H, Suzuki K, et al. Genetically encoded bioluminescent voltage indicator for multi-purpose use in wide range of bioimaging. Sci Rep 2017;7:1–11 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 185. Schopf A, Boehler C, Asplund M. Analytical methods to determine electrochemical factors in electrotaxis setups and their implications for experimental design. Bioelectrochemistry 2016;109:41–48 [ DOI ] [ PubMed ] [ Google Scholar ]

- 186. Muszynski C, Dupont E, Vaysse B, et al. The impact of using electrical impedance spectroscopy (ZedScan) on the performance of colposcopy in diagnosing high grade squamous lesions of the cervix. J Gynecol Obstet Hum Reprod 2017;46:669–673 [ DOI ] [ PubMed ] [ Google Scholar ]

- 187. Svoboda RM, Franco AI, Rigel DS. Electrical Impedance Spectroscopy Versus Clinical Inspection Approaches: Melanoma Efficacy Detection Comparison. SKIN 2018;2:162–168 [ Google Scholar ]

- 188. Plenge RM.Disciplined approach to drug discovery and early development. Sci Transl Med 2016;8:349ps15. [ DOI ] [ PubMed ] [ Google Scholar ]

- 189. Arcangeli A, Becchetti A, Arcangeli A, et al. New trends in cancer therapy: Targeting ion channels and transporters. Pharmaceuticals 2010;3:1202–1224 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 190. Pantziarka P, Bouche G, Meheus L, et al. The Repurposing Drugs in Oncology (ReDO) project. Ecancermedicalscience 2014;8:442. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 191. Pantziarka P, Verbaanderd C, Sukhatme V, et al. Redo_DB: The repurposing drugs in oncology database. Ecancermedicalscience 2018;12:1–19 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 192. Gil-Ad I, Zolokov A, Lomnitski L, et al. Evaluation of the potential anti-cancer activity of the antidepressant sertraline in human colon cancer cell lines and in colorectal cancer-xenografted mice. Int J Oncol 2008;33:277–286 [ PubMed ] [ Google Scholar ]

- 193. Gwynne WD, Hallett RM, Girgis-Gabardo A, et al. Serotonergic system antagonists target breast tumor initiating cells and synergize with chemotherapy to shrink human breast tumor xenografts. Oncotarget 2017;8:32101–32116 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 194. Derkach V, Surprenant A, North RA. 5-HT3 receptors are membrane ion channels. Nature 1989;339:706–709 [ DOI ] [ PubMed ] [ Google Scholar ]

- 195. Peters JA, Malone HM, Lambert JJ. Recent advances in the electrophysiological characterization of 5-HT3 receptors. Trends Pharmacol Sci 1992;13:391–397 [ DOI ] [ PubMed ] [ Google Scholar ]

- 196. Ataee R, Ajdary S, Zarrindast M, et al. Y25130 hydrochloride, a selective 5HT3 receptor antagonist has potent antimitogenic and apoptotic effect on HT29 colorectal cancer cell line. Eur J Cancer Prev 2010;19:138–143 [ DOI ] [ PubMed ] [ Google Scholar ]

- 197. Yang M, Kozminski DJ, Wold LA, et al. Therapeutic potential for phenytoin: Targeting Nav1.5 sodium channels to reduce migration and invasion in metastatic breast cancer. Breast Cancer Res Treat 2012;134:603–615 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 198. Yang M, Dowle AA, Thomas JR, et al. The sodium channel-blocking antiepileptic drug phenytoin inhibits breast tumour growth and metastasis. Mol Cancer 2015;14:13. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 199. Churchill CDM, Winter P, Tuszynski JA, et al. EDEn–electroceutical design environment: Ion channel tissue expression database with small molecule modulators. iScience 2019;11:42–56 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 200. Sparkes A, Aubrey W, Byrne E, et al. Towards robot scientists for autonomous scientific discovery. Autom Exp 2010;2:1. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 201. Lobo D, Levin M. Inferring regulatory networks from experimental morphological phenotypes: A computational method reverse-engineers planarian regeneration. PLoS Comput Biol 2015;11:e1004295. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 202. Lobo D, Malone TJ, Levin M. Towards a bioinformatics of patterning: A computational approach to understanding regulative morphogenesis. Biol Open 2013;2:156–169 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]