---
title: "The narrowing of dendrite branches across nodes follows a well-defined scaling law"
year: "2021"
doi: "10.1073/pnas.2022395118"
source_format: "xml"
source_path: "levin_archive/papers/2021MaijiaTheNarrowingOfDendriteBranchesAcrossNodesFollows.xml"
quality: "ok"
quality_reasons: ""
---

# The narrowing of dendrite branches across nodes follows a well-defined scaling law

## Abstract

To study the systematic variation of dendrite diameters, we established a superresolution method that allows us to resolve dendrite diameters in Drosophila class IV dendritic arborization neurons, a model cell for studying branching morphogenesis. Interestingly, the diameters do not follow any of the known scaling laws. We propose a different scaling law that follows from two concepts: Terminal branches have the smallest diameters, whose average is about 230 nm, and there is an incremental increase in cross-sectional area needed to support each additional terminal branch. The law is consistent with the growing dendritic tips making the primary metabolic demand, which is supplied by microtubule-based transport. If the law generalizes to other neurons, it may facilitate segmentation in connectomic studies.

Branched networks are ubiquitous in nature, ranging in size from watercourses and trees to cellular organelles and the cytoskeleton ({{cite key="r1" label="1." text="1."}}–{{cite key="r6" doi="10.1038/20144" pmid="10335841" label="6." text="6."}}). Often, branch diameters change systematically throughout the network, with proximal branches thicker than distal ones. This variation is usually interpreted as an adaptation to, or consequence of, the flow of materials and/or information through the network ({{cite key="r7" doi="10.1073/pnas.12.3.207" pmid="16576980" label="7." text="7."}}, {{cite key="r8" label="8." text="8."}}). To describe the changes in diameter over branch points, allometric (or scaling) relations of the form

[1]dmp=dd1p+dd2p,have been proposed, based mainly on theoretical arguments (see below), where *d*m(*d*d1,
*d*d2) is the mother (daughters) diameter (definitions in *SI Appendix*, Fig. S1) and *p* is the exponent. Among the most well-known laws are da Vinci’s rule for trees (*p* = 2) ({{cite key="r9" label="9." text="9."}}), Murray’s law for vascular and pulmonary systems (*p* = 3) ({{cite key="r7" doi="10.1073/pnas.12.3.207" pmid="16576980" label="7." text="7."}}), and Rall’s law for neuronal processes (*p* = 3/2) ({{cite key="r10" doi="10.1016/0014-4886(59)90046-9" pmid="14435979" label="10." text="10."}}). In this work, we ask whether neuronal dendrites obey these or other scaling laws.

Scaling laws have been derived theoretically using optimality arguments. For example, Murray’s law for the vasculature minimizes the frictional dissipation associated with moving fluid through pipes, given a fixed volume of blood ({{cite key="r7" doi="10.1073/pnas.12.3.207" pmid="16576980" label="7." text="7."}}). Rall’s law minimizes the propagation time of action potentials ({{cite key="r11" doi="10.1186/1471-2202-4-18" pmid="12946281" label="11." text="11."}}) and the decrement of graded electrical signals across dendrite branch points ({{cite key="r12" doi="10.1152/jn.00280.2007" pmid="18305091" label="12." text="12."}}) (*SI Appendix*); it assumes that the density of ion channels is constant, and the cost of building or maintaining the surface area of the dendrite is minimized. Da Vinci’s law has been reformulated as the “pipe model” for plants, in which a fixed cross-section of stems and branches is required to support each unit amount of leaves ({{cite key="r13" label="13." text="13."}}). Experimental support for scaling laws, however, is scarce because of the difficulties of imaging entire branched networks and because intrinsic anatomical variability may obscure precise laws ({{cite key="r14" doi="10.7554/eLife.22352" pmid="28177286" label="14." text="14."}}). Thus, it is an open question whether scaling laws such as Eq. **1** apply in biological systems.

To quantitatively test diameter-scaling laws in neurons, it is necessary to study cells in which all the dendrite diameters can be measured. This criterion is satisfied by *Drosophila* larval class IV dendrite arborization neurons, which serve as a model system for studying dendrite morphogenesis ({{cite key="r15" doi="10.1038/nrn2836" pmid="20404840" label="15." text="15."}}). These neurons, which have up to 2,000 branches, form an approximately planar network array ({{cite key="r16" doi="10.1016/j.neuron.2011.10.036" pmid="22243747" label="16." text="16."}}) that tiles the external surface of the larvae like chain mail ({{cite key="r17" doi="10.1242/dev.129.12.2867" pmid="12050135" label="17." text="17."}}) (Fig. 1 *A* and *B*) and function as sensory receptors of nociceptive ({{cite key="r18" doi="10.1016/j.cub.2007.11.029" pmid="18060782" label="18." text="18."}}) and proprioceptive ({{cite key="r19" doi="10.1073/pnas.0700895104" pmid="17360325" label="19." text="19."}}) inputs. They can be marked with a GFP-tagged membrane protein expressed under a cell-specific promoter ({{cite key="r20" doi="10.1242/dev.02666" pmid="17164414" label="20." text="20."}}). We developed a superresolution method to measure even the finest dendrite diameters in these cells and have discovered a diameter-scaling law that differs from Eq. **1** and that holds throughout development.

## Results

## Dendrite Branch Diameters Are Precisely Measured Using a Superresolution Method.

To test scaling laws, accurate measurements of dendrite branch diameters in class IV dendrites are essential. Conventional image-analysis techniques based on thresholding techniques ({{cite key="r14" doi="10.7554/eLife.22352" pmid="28177286" label="14." text="14."}}, {{cite key="r21" doi="10.1007/BF02368296" pmid="7762878" label="21." text="21."}}, {{cite key="r22" doi="10.1085/jgp.79.3.353" pmid="7077288" label="22." text="22."}}) cannot resolve the diameters of the finest dendrites (<300 nm). To accurately measure dendrite diameters, we developed a superresolution method that uses Monte Carlo (MC) optimization to fit simulated images (*SI Appendix*, Fig. S2 and *Materials and Methods*) to experimental images obtained by spinning-disk confocal (SDC) microscopy (Fig. 1 *C* and *D*). The simulated images are model dendrites (hollow cylinders with uniformly distributed fluorophores on their surfaces) convolved with the point-spread function (PSF) of the confocal microscope. The experimental images are *z* stacks. The principle behind the method is that even for the thinnest dendrites, a best fit to the experimental data is obtained by using a cylinder of nonzero diameter (i.e., the cylinder gives a better fit to the data than a line). Even though the lateral resolution for the confocal microscope is ∼200 nm (full-width at half-maximum [FWHM] ≈ 0.5λ/numerical aperture [NA], where NA = 1.2 is the NA of the water-immersion objective and λ ≈ 520 nm is the emission wavelength), the method can resolve the diameters of synthetic images (simulated images with added noise; *SI Appendix*, Fig. S2) below 150 nm (Table 1), which is less than the diameter of the finest dendrites in these cells.

Our simulations provide good fits to the intensity profiles of thick class IV dendrites (Fig. 1*C*), which have two peaks with a dip in the middle. This shows that a cylinder is a good model for the dendrite. Further validation of the model comes from the inferred FWHM of the PSF (Fig. 1*E*, right), which is in good agreement with that measured by using tetra-speck beads (Fig. 1*F*). Thus, the thicker dendrites serve as an in vivo calibration of the PSF. The profiles of the terminal dendrites do not show a dip (Fig. 1*D*). Nevertheless, the fitting gave an optimal FWHM of the PSF that was in good agreement with that of the thicker dendrites (Fig. 1*E*). This shows that the fitting procedure is robust and that the inferred diameters are reliable.

## Dendrite Branch Diameters Do Not Obey Known Scaling Laws.

Before testing scaling laws, we first confirmed that dendrite branches have well-defined diameters. We imaged one to three arbors of dendritic trees from six fully developed third-instar larvae (∼132 h after the time the egg was laid; egg lay was defined as time zero). We measured diameters using the superresolution method at three positions along 306 branches from the six larvae, avoiding locations where the membrane bulged due to the presence of membrane-bounded organelles. We measured the normalized diameter and the normalized displacement along the branch, where zero displacement is toward the cell body (definitions in Fig. 2*A*). The diameter decreased only slightly along the length: the slope was −2.3%, much smaller than the average diameter change from the proximal, mother branch (−18%) and to the distal, daughter branches (−11%) (Fig. 2*B*). Thus, branch segments do not taper appreciably, and diameters change primarily across branch nodes.

To test the scaling law of Eq. **1**, we calculated the exponents, *p*, for 253 branch points in six cells from the six 132-h larvae that were used in Fig. 2*B*. These branch points sampled the full range of branch orders. The mean exponent of 7.2 (Fig. 2*C*) does not support any of the aforementioned scaling laws (i.e., Rall, da Vinci, and Murray). Furthermore, the wide range of exponents (SD = 8.8) is not consistent with any specific scaling law. Alternative allometric relations are therefore required.

## The Systematic Change of Dendrite Diameters Can Be Described by an Alternative Scaling Law.

Among a wide range of allometric relations that we tested, we discovered an approximately linear relationship between the leaf number, *n*, of a branch (*n* is defined as the number of tips that the branch supports; Fig. 3*A* and *SI Appendix*, Fig. S3) and the branch’s cross-sectional area (*A*): *A* = *βn* + *A*0, where *β* is the slope and *A*0 is the *y* intercept (Fig. 3*B*). Because the leaf number in a bifurcating network satisfies the simple allometric relation *n*m = *n*d1 + *n*d2, where *n*m (*n*d1, *n*d2) is the leaf numbers of the mother (daughters), the linear relationship implies an alternative allometric scaling law:

[2]dm2+d02=dd12+dd22,where d02=4A0/π (see *SI Appendix* for derivation). A nonzero intercept *A*0 implies that there is a minimum dendrite diameter: The terminal branch with one tip has a diameter d1=(d02+4β/π)1/2.

To test whether the exponent equals two, which corresponds to cross-sectional area, is the most appropriate, we fit the experimental data from the six 132-h larvae to dp=β¯n+d0p. This scaling law provided a good fit (Fig. 3*C*), and the exponent *p* was narrowly distributed with an average of 1.97, close to that for the cross-sectional area (Fig. 3*D*). Thus, our modified scaling law with a minimum diameter and an area dependence provides a good description of diameter scaling in class IV dendrites.

## Minimum Diameter.

A minimum diameter is well supported by the data. First, the *y* intercept in Fig. 3*B* is significantly greater than zero (*p* ≪ 0.005, Student’s *t* test using the mean and SE in the Fig. 3 legend). And second, the intensities of the terminal branches are similar to those of their mothers (Fig. 3 *E* and *F*), consistent with terminal branches (leaf no. 1) having similar diameters to their mothers (leaf no. 2). If there were no minimum diameter and the scaling law with exponent two continued across the most distal branch point, we would expect the daughter intensity to be 1/√2≅70% that of the mother (dashed line in Fig. 3*F*). However, the measured intensities of the terminal branches are close to those of their mothers: 93% ± 13% (mean ± SD, *n* = 20; Fig. 3*F*). Note that if there were less transport of fluorescent protein into the distal branch, we would expect a further reduction in intensity below 70%, contrary to what was observed. Thus, the minimum diameter in the scaling law is well supported experimentally. The small scatter in the diameter measurements from the SDC images, with a coefficient of variation of 0.14 ≅ 0.13/0.9, confirms that the precision of the diameter measurement using this method is high.

The minimum diameter deduced by using our superresolution method from the SDC images was 231 ± 29 nm (mean ± SD, *n* = 81). To provide an independent estimate of dendrite diameters, we imaged third-instar larvae using structured illumination microscopy (SIM; *Materials and Methods*). Because SIM has roughly twice the resolution of the SDC, the edges of the dendrites are resolved, even for some terminal ones (Fig. 1 *G* and *H*). The average diameters of the terminal dendrites in third-instar class IV cells inferred from the SIM images (*Materials and Methods* and *SI Appendix*, Fig. S4) were 195 ± 38 nm (mean ± SD, *n* = 17), similar to those measured from the SDC images (231 ± 29 nm, mean ± SD, *n* = 81). The terminal diameters ranged from 158 to 297 nm (SDC) and 140 to 287 nm (SIM) (*SI Appendix*, Fig. S5). This agreement validates our SDC superresolution method and shows that the average terminal diameter is on the order of 200 nm.

## Scaling Is Invariant over Development.

Class IV neurons grow throughout larval development from a cell breadth of ∼60 μm at 24 h to ∼400 μm at 132 h (*SI Appendix*, Fig. S6). To complete the description of allometric scaling, we applied our scaling relation dp=β¯n+d0p over all stages of development. Fig. 4 shows that the scaling parameters are roughly constant throughout development. The average value over developmental time of the exponent *p* is 2.40 ± 0.80, (mean ± SD, 31 larvae), corresponding approximately to area scaling (Fig. 4*A*). The average value over developmental time of the cross-sectional area per leaf is 1,980 ± 685 nm2 (± SD, 31 larvae) (Fig. 4*B*). The average value of the terminal diameter (d1=(d0p+β¯)1/p) is 235 ± 14 nm (± SD, 31 larvae) (Fig. 4*C*) and is independent of developmental time (*SI Appendix*, Fig. S7). Thus, the scaling law holds throughout the development of class IV cells. While there is substantial variability in the exponent over larval development, the exponent is more tightly centered around *p* = 2 in the older larvae (Fig. 4*A*); this tightening of the distribution is evidence for a maturation process that adjusts diameters over development.

## Discussion

Our data show that scaling laws of the form Eq. **1**, which includes Rall’s law, do not hold for *Drosophila* class IV neurons: There is no one exponent that accounts for diameter changes across all bifurcations. The reason for the variability in exponents is that the branches in class IV cells have a minimum diameter, according to Eq. **2**, so that the daughters in more distal branches have similar diameters to their mothers. Equal mother–daughter diameters correspond to an infinite exponent. For more proximal dendrites, by contrast, we found that the exponent approaches two. As a consequence, there is a broad range of exponents, the great majority of which exceed the Rall exponent of 3/2. This finding agrees with studies in crustacean somatogastric ganglion neurons ({{cite key="r14" doi="10.7554/eLife.22352" pmid="28177286" label="14." text="14."}}) and mammalian dendrites and axons ({{cite key="r11" doi="10.1186/1471-2202-4-18" pmid="12946281" label="11." text="11."}}, {{cite key="r23" doi="10.1103/physreve.59.6001" pmid="11969583" label="23." text="23."}}), in which the exponents varied from 0.5 to 4 (95% range), with medians between 2 and 3.

The deviation from Rall’s law has potential functional consequences. If we assume that electrical signals propagate passively in the dendrites of class IV cells and that the decrement in signal amplitude across each branch point is minimized ({{cite key="r12" doi="10.1152/jn.00280.2007" pmid="18305091" label="12." text="12."}}), then the larger diameters of daughters than predicted by Rall’s law must be compensated for by an increase in membrane conductance (i.e., higher ion-channel density) in the daughters (*SI Appendix*). If electrical signals propagate actively and the propagation time across branch points is minimized, a similar compensation is required. Thus, the failure of the earlier scaling laws, and, in particular, Rall’s law, suggests that there may be a trade-off between cell geometry and molecular localization.

The class IV diameter data fit the modified scaling law (Eq. **2** with *p* ≅ 2): The area increases in proportion to the increase in the number of dendrite tips, and there is a minimum diameter of terminal branches. The extra cross-sectional area per tip is 2,000 nm2. The average terminal diameter is 230 nm, measured by SDC microscopy, and 195 nm by SIM. These values are similar to those obtained by electron microscopy, where the finest dendrites ranged in diameter from 130 to 240 nm [figure 2 in Han et al. ({{cite key="r16" doi="10.1016/j.neuron.2011.10.036" pmid="22243747" label="16." text="16."}})], though chemical fixation can lead to shrinkage of ∼20%.

We hypothesize that our modified scaling law arises from cell biological and developmental constraints. The increase in cross-sectional area (*p* = 2) with dendritic tip number is consistent with dendritic tips making the major nutritional and energetic demands on the dendrite, as expected if the primary mechanism by which dendrites grow is through tip extension ({{cite key="r24" doi="10.1101/gad.13.19.2549" pmid="10521399" label="24." text="24."}}). If nutrient demand is proportional to the number of tips, and the velocity of intracellular transport is independent of dendrite diameter, as expected if motor-driven transport has a constant speed, then the nutrient supply would be proportional to the cross-sectional area. The very small amount of tapering observed over branch lengths is also consistent with the branches themselves having a low metabolic demand. The extra cross-sectional area per tip of 2,000 nm2 is similar to the area occupied by one microtubule and a 30-nm vesicle carried along it by a motor protein (an ellipsoid with axes 35 and 70 nm) (Fig. 5). A similar calculation estimates the minimum diameter of axons ({{cite key="r25" doi="10.1016/j.cub.2005.05.056" pmid="15964281" label="25." text="25."}}). Thus, our measured area increment is consistent with the requirement that each additional tip be served by a microtubule.

A proportionality between cross-section area and number of synapses was found for foveal cone axons of adult monkey and bipolar axons in cat retina ({{cite key="r26" doi="10.1016/s0042-6989(97)00370-2" pmid="12116702" label="26." text="26."}}), suggesting that an additional microtubule may be required to convey materials toward and away from each synapse in photoreceptors. Sensory dendrites of class IV cells have no synapses. Instead input comes from the environment. In this case, the growing dendrite tips, which are highly dynamic structures that alternate between growing and shrinking phases, may constitute the primary metabolic demand. Thus, diameter scaling may be a consequence of the metabolic needs of the cells, supporting the view that energetics is an important design consideration in the nervous system ({{cite key="r27" label="27." text="27."}}).

One way to interpret the minimum cross-sectional area is that each branch requires this minimum area for “housekeeping” functions. Such functions include reinforcement of the plasma membrane by the submembranous cortex, which contains actin and other proteins and can be ∼100-nm thick ({{cite key="r28" doi="10.1242/jcs.186254" pmid="30026344" label="28." text="28."}}). Only the cross-sectional area above this minimum area is available to supply the dendritic tips. In the wide, proximal dendrites, the minimum area is small compared to the total area, whereas in the narrow, terminal dendrites, most of the cross-section is taken up by this minimum area.

An interesting consequence of terminal dendrites having a minimum diameter is that it sets a lower bound on the force required for dendrite growth. To extend a tube of membrane from a low-curvature bilayer, a force, *f*, is required to bend the membrane into a cylinder: *f* = 4πκ/*d*, where κ is the bending stiffness and *d* is the cylinder’s diameter ({{cite key="r29" doi="10.1103/PhysRevLett.88.238101" pmid="12059401" label="29." text="29."}}). Therefore, the smaller the diameter, the larger the force. For a membrane stiffness of 40 pN/nm ({{cite key="r30" doi="10.1073/pnas.0907354106" pmid="20080790" label="30." text="30."}}), extension of a tip with an average diameter of 230 nm requires a force of ∼2 pN. A terminal diameter of 180 nm, at the lower end of the measured diameters, would require a force of 3 pN. The force will be even higher if other structures, such as internal membranes or cytoskeleton, also resist dendrite extension. This extension force is similar to the force generated by a single growing microtubule ({{cite key="r31" doi="10.1126/science.278.5339.856" pmid="9346483" label="31." text="31."}}) or a single microtubule-based motor ({{cite key="r32" label="32." text="32."}}), which could drive microtubule sliding ({{cite key="r33" doi="10.1016/j.cub.2013.04.050" pmid="23707427" label="33." text="33."}}). While terminal dendrites in class IV cells can contain microtubules, as evidenced by EB1 comets ({{cite key="r34" doi="10.1016/j.neuron.2012.10.008" pmid="23217741" label="34." text="34."}}), there are examples of narrow terminal dendrites that contain no microtubules, both in class IV cells and in the fly central nervous system ({{cite key="r35" doi="10.1016/j.isci.2020.101865" pmid="33319182" label="35." text="35."}}, {{cite key="r36" doi="10.7554/eLife.12059" pmid="26990779" label="36." text="36."}}). Therefore, extension may be driven by other processes, such as actin polymerization ({{cite key="r37" doi="10.1083/jcb.201711136" pmid="30042190" label="37." text="37."}}). Dendrites have similar diameters to actin-rich filopodia ({{cite key="r38" doi="10.1038/nrm2406" pmid="18464790" label="38." text="38."}}), which can generate protrusive forces up to a few piconewtons ({{cite key="r39" doi="10.1371/journal.pone.0001072" pmid="17957254" label="39." text="39."}}). Thus, dendrite formation could be driven by microtubules or actin filaments, or their associated motor proteins. Irrespective of the molecular mechanism, terminal dendrites with the observed diameters are easier to build than narrower ones: They could be extended by a single motor or filament, whereas much narrower dendrites would require the concerted action of multiple motors and/or filaments.

Although these arguments are conjectural, they demonstrate the plausibility that dendrite geometry is limited by cell biological constraints. This is consistent with the argument of ref. {{cite key="r26" doi="10.1016/s0042-6989(97)00370-2" pmid="12116702" label="26." text="26."}} that the higher calibers of cone axons compared to rod axons are not to minimize the decrement of graded signals or to quicken their electrotonic spread, but, rather, to support the larger number of microtubules that service the larger number of synapses in the cones. In class IV dendrites, we propose that the scaling of cross-sectional areas supports microtubules that service the growing dendritic tips by providing the materials and possibly forces necessary for dendrite growth ({{cite key="r40" doi="10.1002/cm.21286" pmid="26887570" label="40." text="40."}}, {{cite key="r41" doi="10.1016/j.neuron.2015.05.046" pmid="26247859" label="41." text="41."}}). Taken together, our data and analysis support Cajal’s conjecture that “all of the morphological features displayed by neurons appear to obey precise rules (e.g. scaling laws) that are accompanied by useful consequences (e.g. optimizing transport required for growth)” ({{cite key="r42" label="42." text="42."}}). Our modified scaling law may generalize to other dendrites, where we postulate that synapses impose the dominant metabolic demand. If the law generalizes, it is expected to facilitate segmentation in connectomic studies ({{cite key="r43" label="43." text="43."}}–{{cite key="r45" doi="10.1101/2020.01.21.911859" pmid="32880371" label="45." text="45."}}) because knowing the rules for dendrite morphology will provide priors that constrain connectomic maps, just as Ramachandran plots constrain and validate protein structures.

## Materials and Methods

## Drosophila melanogaster Strains.

The Shibire strain *Shi**ts1*;; *ppk-CD4-tdGFP* was provided by Fernando Vonhoff (Department of Biological Science, University of Maryland, Baltimore County). *Shi**ts1* is a temperature-sensitive mutation that immobilizes the larva when the temperature is raised from 25.0 °C (the permissive temperature) to 30.5 °C (the nonpermissive temperature). These mutants have normal development (*SI Appendix*, Fig. S8) and normal nociceptive responses (*SI Appendix*, Fig. S9) at the permissive temperature.

The fly strain used for structure illumination imaging was *ppk-cd4-tdGFP* (a gift from Han Chun, Cornell University, Ithaca, NY).

## Light-Avoidance Assay.

To demonstrate that the Shibire strain has similar nociceptive response to control strains (;;*ppk-CD4-tdGFP*), we performed light-avoidance tests for both strains. Third-instar larvae were gently picked up from the vial and placed on a glass slide. Light was delivered by a 488-nm laser delivered into the SDC microscope through a 4×, NA-0.2 objective, yielding a light spot of 4 mm × 4 mm and 0.22 mW/mm2 (high intensity for larvae). An example of light avoidance is shown in *SI Appendix*, Fig. S9*A*. The imaging light was long-pass-filtered (larvae are insensitive to moderate-intensity red light). An avoidance response was scored when the animal stopped forward movement or turned its head away from the light spot. The percentage of positive responses was calculated and is shown in *SI Appendix*, Fig. S9*B*.

## SDC Imaging.

Embryos were collected for 2 h on apple juice agar plates with a dollop of yeast paste and aged at 25 °C in a moist chamber. The plates containing the first batch of embryos were discarded, as the dendrite morphology of class IV neurons is less consistent in those animals ({{cite key="r16" doi="10.1016/j.neuron.2011.10.036" pmid="22243747" label="16." text="16."}}). Larvae were immobilized individually on agarose pads (thickness 0.3 to 0.5 mm) sandwiched between a slide and a coverslip. The imaging was done by using a spinning-disk microscope: the Yokogawa CSU-W1 disk (pinhole size 50 μm) built on a fully automated Nikon TI inverted microscope with perfect focus system, a scientific complementary metal-oxide semiconductor (sCMOS) camera (Zyla 4.2 plus sCMOS), and running Nikon Elements software. The Shibire larvae were paralyzed at 30.5 °C during imaging. Individual neuron image stacks used for superresolution measurements were acquired with a 60×, 1.2-NA water-immersion lens with a *z*-step size of 0.16 μm. The whole-larva images were acquired with a 4×, 0.2-NA objective. To ensure that the neuronal morphology was not altered at the nonpermissive temperature, each image-acquisition process was completed within 20 min. Class IV neurons in A3–A5 segments from six or seven larvae were collected at each developmental stage.

## Synthetic Image Construction.

We simulated the images obtained by our SDC microscope using the following four components ({{cite key="r46" label="46." text="46."}}, {{cite key="r47" doi="10.1038/nmeth.3442" pmid="26076424" label="47." text="47."}}): 1) model object *Π*(*x*)—the fluorophores randomly distributed on a cylinder surface, with pixel size 9 nm. The fluorophore density, on the order of 1,000 μm−2, was based on estimations of the single-fluorophore intensity in the spinning-disk microscope. 2) Illumination field *I*(*x*)—the light intensity as a function of position. The illumination field is described as a product of an *x*–*y* illumination and a *z* modulation: *I*(*x*) = *I**xv*(*x*, *y*) × *I**z*(*z*). In practice, aberrations due to refractive-index mismatches cause a dimming of the illumination with depth into the sample ({{cite key="r48" label="48." text="48."}}). Since this overall dimming only depends on the depth *z* from the interface, and not on the *x*–*y* position in the sample, it is natural to describe the illumination field as a product of a uniform *x*–*y* illumination and a *z* modulation. 3) PSF Pconf(x,x')—the image of an individual fluorophore due to diffraction of light—was based on the Gibson and Lanni scalar model ({{cite key="r49" doi="10.1364/josaa.9.000154" pmid="1738047" label="49." text="49."}}, {{cite key="r50" doi="10.1364/JOSAA.34.001029" pmid="29036087" label="50." text="50."}}); it gave similar results to the vectoral-based PSF model ({{cite key="r51" label="51." text="51."}}). The pinhole size of the confocal microscope (50 μm) was also incorporated into Pconf(x,x') ({{cite key="r52" doi="10.1364/AO.32.002257" pmid="20820376" label="52." text="52."}}, {{cite key="r53" label="53." text="53."}}). 4) Image noise *B*(**x**)—autofluorescent signal from the surrounding environment. These components were combined to form the simulated image through convolution:M(x)=B(x)+∫d3x'I(x')II(x')Pconf(x−x';x), which was sampled at discrete pixel locations to get the final simulated image *M*(**x**) (in units of photon number). These photons were then transformed into a number of electrons based on quantum efficiency, shot noise, and the sCMOS parameters. Then, the image was reduced to the desired camera resolution—for example, 108 nm/pixel. These values were fed to an electron-to-digital number converter (considering the readout noise) to obtain synthetic images ({{cite key="r47" doi="10.1038/nmeth.3442" pmid="26076424" label="47." text="47."}}) (*SI Appendix*, Fig. S2).

## Superresolution Method Based on MC Optimization.

The superresolution method generated simulated images *M*(**x**) without photon shot noise. The tunable parameters of the optimization are the diameter of the model cylinder, cylinder orientation and position, the FWHM of the PSF (*x*–*y* plane) determined from sample refractive index (1.33 to 1.55), pinhole diameter (1.6 to 2.5 Airy Unit), emission wavelength (500 to 550 nm), and amplitude of the spatially uniform background (https://github.com/Maijia-cpu/Super-resolution-Method). The fluorophore density 1,646/μm2 in the model was chosen based on estimations from the absolute intensity of the experimental images. At each step, a simulated image was generated based on the tuned parameters. Then, a comparison between the simulated image and the experimental image was made. The MC optimization aimed to find the diameter that minimized the square of the difference ({{cite key="r54" label="54." text="54."}}):

D=∑m=0l∑j=0N(Iexpmj−Isimmj)2AexpmN∑m=0lAexpm,where *I**mj* stands for intensity profile across the cylinder as a function of pixel number *j* and image section *m* of the stack, *N* stands for the total number of pixels for image section *m*, and *A**m* stands for total pixel intensity of image section *m*. Subscript exp stands for experimental images, while sim stands for simulated images. Six 1,000-step simulations were carried out for each branch diameter detection. Averages were made over three model cylinder orientations: 0.0, 0.5, and 1.0 radians relative to the axial direction. Each simulation gives the diameter that minimizes the square of the difference. The inferred diameter is an average of diameters from six simulations.

## Tetra-Speck Beads Measurements.

We used tetra-speck beads of diameter 100 nm (Invitrogen, catalog no. T7279) for PSF FWHM characterizations. The bead stock solution was diluted 100-fold ratio into BRB80 buffer with 0.2M KCl and then flowed into a flow channel made by parafilm. The sample was imaged by using the same objective (60×, 1.2-NA water-immersion lens) used for imaging larvae. The image resolution was 108 nm/pixel. To extract the PSF from 100-nm diameter tetra-speck beads images, we modeled a 100-nm bead, convolved it with a tunable PSF, and then fit it to the bead images of the central part. The MC optimization was used to find the PSF that minimized the square of the intensity difference. The results are shown in Fig. 1*F*. The PSF FWHM shown in Fig. 1 *E* and *F* was measured with PSF resolution 9 nm/pixel.

## Method for Obtaining Reconstructed SIM Images.

The larvae were mounted in 50% glycerol in phosphate-buffered saline between a glass slide and a coverslip. The raw images of the class IV neurons were collected by using a DeltaVision OMX superresolution imaging system (GE Healthcare) equipped with a monochrome sCMOS camera (PCO edge) and a 60× Plan Apo oil objective (NA 1.42) (Olympus). The raw images were then reconstructed and deconvolved by using the DeltaVision software (GE Healthcare) to obtain three-dimensional SIM images.

## Estimation of Diameters from SIM Images.

The SIM images are deconvolved and show “ringing” at the dendrite edges consistent with a Wiener-type deconvolution. To estimate the diameter from these images, we used MC optimization with the four tuning parameters: cylinder diameter, FWHM of Gaussian-approximated PSF, Wiener filter constant, and slab thickness of the central part of the image (more details can be found in *SI Appendix*). At each step, a simulated image was generated based on the tuning parameters. Then, a comparison between the simulated image and the experimental image was made. MC optimization also aimed to minimize the squared difference D=∑j=1N(Isimj−Iexpj)2,where *I* stands for intensity profile across the cylinder as a function of pixel number *j*. Subscript exp stands for experimental images, while sim stands for simulated images. A more detailed description can be found in *SI Appendix*.

## Class IV Dendrite Tracing.

To quantify dendrite morphology, *z*-series images for a given neuron were projected onto a two-dimensional image file, and dendrite arbors were traced by tree toolbox software ({{cite key="r55" doi="10.1371/journal.pcbi.1000877" pmid="20700495" label="55." text="55."}}). To improve accuracy, the traces were further adjusted based on intensity profiles from maximum-intensity-projection images. Leaf number, branch order, and Strahler number (*SI Appendix*, Fig. S3) were measured from the traces.

## Criteria for Selecting Dendrite Branches for Superresolution Analysis.

Our superresolution method aims to find diameters of hollow cylinders that best fit dendrite branches. We analyzed branches longer than 5 μm. We avoided regions containing endoplasmic reticulum (ER) or Golgi apparatus (examples can be found in Fig. 1 and *SI Appendix*, Fig. S10) ({{cite key="r56" doi="10.1242/dev.014423" pmid="19270170" label="56." text="56."}}). Some zeroth-order branches (connected to the soma) are rich in organelles and were not considered for this reason. These regions have higher intensities or larger diameters. Outliers of maximum intensity values and FWHM along the dendrite branches were first identified. The corresponding parts of branches were then removed. The remaining parts of the branches were then used for further analysis.

## Scaled Diameters and Positions.

After removing the parts of a branch that contain ER or Golgi apparatus, the remaining parts of that branch can be discontinuous. Through combining all remaining parts of the branch as a whole, we obtained a “new” branch with all the above criteria satisfied. Then, three positions were chosen at 1/3, 1/2, and 2/3 of the newly constructed branch, and branch diameters were calculated at corresponding positions. The distance between the selected positions and the branch point nearest the soma in the original branch geometry is denoted as *x**i* (*I* = 1, 2, 3). Mean diameter of each branch denoted by d¯ is an average of *d**i* (*i* = 1, 2, 3).

## Exponent p Measurements.

Previous scaling laws have the form: dmp=dd1p+dd2p. The exponent *p* is estimated by minimizing the difference between the right- and left-hand sides of the equation. To determine this value, we used the function fsolve in MATLAB.

## Supplementary Material

Supplementary File

## Acknowledgments

We thank members of the J.H. laboratory for comments on an earlier draft. We benefited from discussions with Yuhai Tu (IBM Watson Laboratory) and J.H. laboratory members during the execution of this work and comments on the manuscript from Rob Phillips. This study was supported by NIH Grants DP1 MH110065 and R01 NS118884.

## Footnotes

The authors declare no competing interest.

This article is a PNAS Direct Submission.

This article contains supporting information online at https://www.pnas.org/lookup/suppl/doi:10.1073/pnas.2022395118/-/DCSupplemental.

## Data Availability

Detailed materials and methods are reported in *SI Appendix*. The code to perform MC simulation is available on GitHub (https://github.com/Maijia-cpu/Super-resolution-Method). Raw images are available on Dryad (doi:10.5061/dryad.wstqjq2mp).

## References

Ball P., Branches: Nature’s Patterns: A Tapestry in Three Parts (Oxford University Press, Oxford, UK, 2009).2.Rinaldo A., Rigon R., Banavar J. R., Maritan A., Rodriguez-Iturbe I., Evolution and selection of river networks: Statics, dynamics, and complexity. Proc. Natl. Acad. Sci. U.S.A.
111, 2417–2424 (2014).3.West G. B., Brown J. H., Life’s universal scaling laws. Phys. Today
57, 36–43 (2004).4.Rafelski S. M., et al., Mitochondrial network size scaling in budding yeast. Science
338, 822–824 (2012).5.Fletcher D. A., Mullins R. D., Cell mechanics and the cytoskeleton. Nature
463, 485–492 (2010).6.Banavar J. R., Maritan A., Rinaldo A., Size and form in efficient transportation networks. Nature
399, 130–132 (1999).7.Murray C. D., The physiological principle of minimum work: I. The vascular system and the cost of blood volume. Proc. Natl. Acad. Sci. U.S.A.
12, 207–214 (1926).8.Bejan A., Zane J. P., Design in Nature: How the Constructal Law Governs Evolution in Biology, Physics, Technology, and Social Organizations (Anchor, New York, 2013).9.Richter J. P., The Notebooks of Leonardo da Vinci (Dover Publications, New York, 1970).10.Rall W., Branching dendritic trees and motoneuron membrane resistivity. Exp. Neurol.
1, 491–527 (1959).11.Chklovskii D. B., Stepanyants A., Power-law for axon diameters at branch point. BMC Neurosci.
4, 18 (2003).12.Wen Q., Chklovskii D. B., A cost-benefit analysis of neuronal morphology. J. Neurophysiol.
99, 2320–2328 (2008).13.Shinozaki K., Yoda K., Hozumi K., Kira T., A quantitative analysis of plant form- the pipe model theory: I. Basic analyses. Jap. J. Ecol.
14, 97–105 (1964).14.Otopalik A. G., et al., Sloppy morphological tuning in identified neurons of the crustacean stomatogastric ganglion. eLife
6, e22352 (2017).15.Jan Y.-N., Jan L. Y., Branching out: Mechanisms of dendritic arborization. Nat. Rev. Neurosci.
11, 316–328 (2010).16.Drosophila17.Drosophila18.Drosophila19.Drosophila20.Drosophila21.Kassab G. S., Fung Y.-C. B., The pattern of coronary arteriolar bifurcations and the uniform shear hypothesis. Ann. Biomed. Eng.
23, 13–20 (1995).22.Zamir M., Medeiros J. A., Arterial branching in man and monkey. J. Gen. Physiol.
79, 353–360 (1982).23.Cherniak C., Changizi M., Kang D., Large-scale optimization of neuron arbors. Phys. Rev. E Stat. Phys. Plasmas Fluids Relat. Interdiscip. Topics
59 (5 Pt B), 6001–6009 (1999).24.Drosophila25.Faisal A. A., White J. A., Laughlin S. B., Ion-channel noise places limits on the miniaturization of the brain’s wiring. Curr. Biol.
15, 1143–1149 (2005).26.Hsu A., Tsukamoto Y., Smith R. G., Sterling P., Functional architecture of primate cone and rod axons. Vision Res.
38, 2539–2549 (1998).27.Sterling P., Laughlin S., Principles of Neural Design (MIT Press, Cambridge, MA, 2015).28.Chugh P., Paluch E. K., The actin cortex at a glance. J. Cell Sci.
131, jcs186254 (2018).29.Derényi I., Jülicher F., Prost J., Formation and interaction of membrane tubes. Phys. Rev. Lett.
88, 238101 (2002).30.Kamal M. M., Mills D., Grzybek M., Howard J., Measurement of the membrane curvature preference of phospholipids reveals only weak coupling between lipid shape and leaflet curvature. Proc. Natl. Acad. Sci. U.S.A.
106, 22245–22250 (2009).31.Dogterom M., Yurke B., Measurement of the force-velocity relation for growing microtubules. Science
278, 856–860 (1997).32.Howard J., Mechanics of Motor Proteins and the Cytoskeleton (Sinauer Associates, Sunderland, MA, 2001).33.Drosophila34.Ori-McKenney K. M., Jan L. Y., Jan Y.-N., Golgi outposts shape dendrite morphology by functioning as sites of acentrosomal microtubule nucleation in neurons. Neuron
76, 921–930 (2012).35.Nanda S., Bhattacharjee S., Cox D. N., Ascoli G. A., Distinct relations of microtubules and actin filaments with dendritic architecture. iScience
23, 101865 (2020).36.Drosophila37.Nithianandam V., Chien C.-T., Actin blobs prefigure dendrite branching sites. J. Cell Biol.
217, 3731–3746 (2018).38.Mattila P. K., Lappalainen P., Filopodia: Molecular architecture and cellular functions. Nat. Rev. Mol. Cell Biol.
9, 446–454 (2008).39.Cojoc D., et al., Properties of the force exerted by filopodia and lamellipodia and the involvement of cytoskeletal components. PLoS One
2, e1072 (2007).40.Baas P. W., Rao A. N., Matamoros A. J., Leo L., Stability properties of neuronal microtubules. Cytoskeleton (Hoboken)
73, 442–460 (2016).41.Kapitein L. C., Hoogenraad C. C., Building the neuronal microtubule cytoskeleton. Neuron
87, 492–506 (2015).42.Cajal S. R., Histology of the Nervous System of Man and Vertebrates (Oxford University Press, New York, 1995), vol. 6.43.Seung S., Connectome: How the Brain’s Wiring Makes Us Who We Are (Houghton Mifflin Harcourt, Boston, MA, 2012).44.Wang Y., Gupta A., Toledo-Rodriguez M., Wu C. Z., Markram H., Anatomical, physiological, molecular and circuit properties of nest basket cells in the developing somatosensory cortex. Cereb. Cortex
12, 395–410 (2002).45.Xu C. S., et al., A connectome of the adult Drosophila central brain. BioRxiv [Preprint] (2020). 10.1101/2020.01.21.911859 (Accessed January 1, 2021).46.Bierbaum M., Leahy B. D., Alemi A. A., Cohen I., Sethna J. P., Light microscopy at maximal precision. Phys. Rev. X
7, 041007 (2017).47.Sage D., et al., Quantitative evaluation of software packages for single-molecule localization microscopy. Nat. Methods
12, 717–724 (2015).48.Hell S., Reiner G., Cremer C., Stelzer E. H., Aberrations in confocal fluorescence microscopy induced by mismatches in refractive index. J. Microsc.
169, 391–405 (1993).49.Gibson S. F., Lanni F., Experimental test of an analytical model of aberration in an oil-immersion objective lens used in three-dimensional light microscopy. J. Opt. Soc. Am. A
9, 154–166 (1992).50.Li J., Xue F., Blu T., Fast and accurate three-dimensional point spread function computation for fluorescence microscopy. J. Opt. Soc. Am. A Opt. Image Sci. Vis.
34, 1029–1034 (2017).51.Richards B., Wolf E., Electromagnetic diffraction in optical systems, II. Structure of the image field in an aplanatic system. Proc. R. Soc. Lond. A Math. Phys. Sci.
253, 358–379 (1959).52.Kimura S., Wilson T., Effect of axial pinhole displacement in confocal microscopes. Appl. Opt.
32, 2257–2261 (1993).53.Wilson T., Sheppard C., Theory and Practice of Scanning Optical Microscopy (Academic Press, London, 1984).54.Flicker F., van Wezel J., Charge order in NbSe2. Phys. Rev. B
94, 235135 (2016).55.Cuntz H., Forstner F., Borst A., Häusser M., One rule to grow them all: A general theory of neuronal branching and its practical application. PLOS Comput. Biol.
6, e1000877 (2010).56.Corty M. M., Matthews B. J., Grueber W. B., Molecules and mechanisms of dendrite development in Drosophila. Development
136, 1049–1061 (2009).

## Associated Data

## Supplementary Materials

Supplementary File

## Data Availability Statement

Detailed materials and methods are reported in *SI Appendix*. The code to perform MC simulation is available on GitHub (https://github.com/Maijia-cpu/Super-resolution-Method). Raw images are available on Dryad (doi:10.5061/dryad.wstqjq2mp).

## Bibliography

- {{cite key="r1" label="1." text="1."}}  (2009). Ball P., Branches: Nature’s Patterns: A Tapestry in Three Parts (Oxford University Press, Oxford, UK, 2009).
- {{cite key="r2" doi="10.1073/pnas.1322700111" pmid="24550264" label="2." text="2."}}  (2014). Rinaldo A., Rigon R., Banavar J. R., Maritan A., Rodriguez-Iturbe I., Evolution and selection of river networks: Statics, dynamics, and complexity. Proc. Natl. Acad. Sci. U.S.A.
111, 2417–2424 (2014).
- {{cite key="r3" label="3." text="3."}}  (2004). West G. B., Brown J. H., Life’s universal scaling laws. Phys. Today
57, 36–43 (2004).
- {{cite key="r4" doi="10.1126/science.1225720" pmid="23139336" label="4." text="4."}}  (2012). Rafelski S. M., et al., Mitochondrial network size scaling in budding yeast. Science
338, 822–824 (2012).
- {{cite key="r5" doi="10.1038/nature08908" pmid="20110992" label="5." text="5."}}  (2010). Fletcher D. A., Mullins R. D., Cell mechanics and the cytoskeleton. Nature
463, 485–492 (2010).
- {{cite key="r6" doi="10.1038/20144" pmid="10335841" label="6." text="6."}}  (1999). Banavar J. R., Maritan A., Rinaldo A., Size and form in efficient transportation networks. Nature
399, 130–132 (1999).
- {{cite key="r7" doi="10.1073/pnas.12.3.207" pmid="16576980" label="7." text="7."}}  (1926). Murray C. D., The physiological principle of minimum work: I. The vascular system and the cost of blood volume. Proc. Natl. Acad. Sci. U.S.A.
12, 207–214 (1926).
- {{cite key="r8" label="8." text="8."}}  (2013). Bejan A., Zane J. P., Design in Nature: How the Constructal Law Governs Evolution in Biology, Physics, Technology, and Social Organizations (Anchor, New York, 2013).
- {{cite key="r9" label="9." text="9."}}  (1970). Richter J. P., The Notebooks of Leonardo da Vinci (Dover Publications, New York, 1970).
- {{cite key="r10" doi="10.1016/0014-4886(59)90046-9" pmid="14435979" label="10." text="10."}}  (1959). Rall W., Branching dendritic trees and motoneuron membrane resistivity. Exp. Neurol.
1, 491–527 (1959).
- {{cite key="r11" doi="10.1186/1471-2202-4-18" pmid="12946281" label="11." text="11."}}  (2003). Chklovskii D. B., Stepanyants A., Power-law for axon diameters at branch point. BMC Neurosci.
4, 18 (2003).
- {{cite key="r12" doi="10.1152/jn.00280.2007" pmid="18305091" label="12." text="12."}}  (2008). Wen Q., Chklovskii D. B., A cost-benefit analysis of neuronal morphology. J. Neurophysiol.
99, 2320–2328 (2008).
- {{cite key="r13" label="13." text="13."}}  (1964). Shinozaki K., Yoda K., Hozumi K., Kira T., A quantitative analysis of plant form- the pipe model theory: I. Basic analyses. Jap. J. Ecol.
14, 97–105 (1964).
- {{cite key="r14" doi="10.7554/eLife.22352" pmid="28177286" label="14." text="14."}}  (2017). Otopalik A. G., et al., Sloppy morphological tuning in identified neurons of the crustacean stomatogastric ganglion. eLife
6, e22352 (2017).
- {{cite key="r15" doi="10.1038/nrn2836" pmid="20404840" label="15." text="15."}}  (2010). Jan Y.-N., Jan L. Y., Branching out: Mechanisms of dendritic arborization. Nat. Rev. Neurosci.
11, 316–328 (2010).
- {{cite key="r16" doi="10.1016/j.neuron.2011.10.036" pmid="22243747" label="16." text="16."}}  (2012). Han C., et al., Integrins regulate repulsion-mediated dendritic patterning of Drosophila sensory neurons by restricting dendrites in a 2D space. Neuron
73, 64–78 (2012).
- {{cite key="r17" doi="10.1242/dev.129.12.2867" pmid="12050135" label="17." text="17."}}  (2002). Grueber W. B., Jan L. Y., Jan Y. N., Tiling of the Drosophila epidermis by multidendritic sensory neurons. Development
129, 2867–2878 (2002).
- {{cite key="r18" doi="10.1016/j.cub.2007.11.029" pmid="18060782" label="18." text="18."}}  (2007). Hwang R. Y., et al., Nociceptive neurons protect Drosophila larvae from parasitoid wasps. Curr. Biol.
17, 2105–2116 (2007).
- {{cite key="r19" doi="10.1073/pnas.0700895104" pmid="17360325" label="19." text="19."}}  (2007). Song W., Onishi M., Jan L. Y., Jan Y. N., Peripheral multidendritic sensory neurons are necessary for rhythmic locomotion behavior in Drosophila larvae. Proc. Natl. Acad. Sci. U.S.A.
104, 5199–5204 (2007).
- {{cite key="r20" doi="10.1242/dev.02666" pmid="17164414" label="20." text="20."}}  (2007). Grueber W. B., et al., Projections of Drosophila multidendritic neurons in the central nervous system: Links with peripheral dendrite morphology. Development
134, 55–64 (2007).
- {{cite key="r21" doi="10.1007/BF02368296" pmid="7762878" label="21." text="21."}}  (1995). Kassab G. S., Fung Y.-C. B., The pattern of coronary arteriolar bifurcations and the uniform shear hypothesis. Ann. Biomed. Eng.
23, 13–20 (1995).
- {{cite key="r22" doi="10.1085/jgp.79.3.353" pmid="7077288" label="22." text="22."}}  (1982). Zamir M., Medeiros J. A., Arterial branching in man and monkey. J. Gen. Physiol.
79, 353–360 (1982).
- {{cite key="r23" doi="10.1103/physreve.59.6001" pmid="11969583" label="23." text="23."}}  (1999). Cherniak C., Changizi M., Kang D., Large-scale optimization of neuron arbors. Phys. Rev. E Stat. Phys. Plasmas Fluids Relat. Interdiscip. Topics
59 (5 Pt B), 6001–6009 (1999).
- {{cite key="r24" doi="10.1101/gad.13.19.2549" pmid="10521399" label="24." text="24."}}  (1999). Gao F. B., Brenman J. E., Jan L. Y., Jan Y. N., Genes regulating dendritic outgrowth, branching, and routing in Drosophila. Genes Dev.
13, 2549–2561 (1999).
- {{cite key="r25" doi="10.1016/j.cub.2005.05.056" pmid="15964281" label="25." text="25."}}  (2005). Faisal A. A., White J. A., Laughlin S. B., Ion-channel noise places limits on the miniaturization of the brain’s wiring. Curr. Biol.
15, 1143–1149 (2005).
- {{cite key="r26" doi="10.1016/s0042-6989(97)00370-2" pmid="12116702" label="26." text="26."}}  (1998). Hsu A., Tsukamoto Y., Smith R. G., Sterling P., Functional architecture of primate cone and rod axons. Vision Res.
38, 2539–2549 (1998).
- {{cite key="r27" label="27." text="27."}}  (2015). Sterling P., Laughlin S., Principles of Neural Design (MIT Press, Cambridge, MA, 2015).
- {{cite key="r28" doi="10.1242/jcs.186254" pmid="30026344" label="28." text="28."}}  (2018). Chugh P., Paluch E. K., The actin cortex at a glance. J. Cell Sci.
131, jcs186254 (2018).
- {{cite key="r29" doi="10.1103/PhysRevLett.88.238101" pmid="12059401" label="29." text="29."}}  (2002). Derényi I., Jülicher F., Prost J., Formation and interaction of membrane tubes. Phys. Rev. Lett.
88, 238101 (2002).
- {{cite key="r30" doi="10.1073/pnas.0907354106" pmid="20080790" label="30." text="30."}}  (2009). Kamal M. M., Mills D., Grzybek M., Howard J., Measurement of the membrane curvature preference of phospholipids reveals only weak coupling between lipid shape and leaflet curvature. Proc. Natl. Acad. Sci. U.S.A.
106, 22245–22250 (2009).
- {{cite key="r31" doi="10.1126/science.278.5339.856" pmid="9346483" label="31." text="31."}}  (1997). Dogterom M., Yurke B., Measurement of the force-velocity relation for growing microtubules. Science
278, 856–860 (1997).
- {{cite key="r32" label="32." text="32."}}  (2001). Howard J., Mechanics of Motor Proteins and the Cytoskeleton (Sinauer Associates, Sunderland, MA, 2001).
- {{cite key="r33" doi="10.1016/j.cub.2013.04.050" pmid="23707427" label="33." text="33."}}  (2013). Lu W., Fox P., Lakonishok M., Davidson M. W., Gelfand V. I., Initial neurite outgrowth in Drosophila neurons is driven by kinesin-powered microtubule sliding. Curr. Biol.
23, 1018–1023 (2013).
- {{cite key="r34" doi="10.1016/j.neuron.2012.10.008" pmid="23217741" label="34." text="34."}}  (2012). Ori-McKenney K. M., Jan L. Y., Jan Y.-N., Golgi outposts shape dendrite morphology by functioning as sites of acentrosomal microtubule nucleation in neurons. Neuron
76, 921–930 (2012).
- {{cite key="r35" doi="10.1016/j.isci.2020.101865" pmid="33319182" label="35." text="35."}}  (2020). Nanda S., Bhattacharjee S., Cox D. N., Ascoli G. A., Distinct relations of microtubules and actin filaments with dendritic architecture. iScience
23, 101865 (2020).
- {{cite key="r36" doi="10.7554/eLife.12059" pmid="26990779" label="36." text="36."}}  (2016). Schneider-Mizell C. M., et al., Quantitative neuroanatomy for connectomics in Drosophila. eLife
5, e12059 (2016).
- {{cite key="r37" doi="10.1083/jcb.201711136" pmid="30042190" label="37." text="37."}}  (2018). Nithianandam V., Chien C.-T., Actin blobs prefigure dendrite branching sites. J. Cell Biol.
217, 3731–3746 (2018).
- {{cite key="r38" doi="10.1038/nrm2406" pmid="18464790" label="38." text="38."}}  (2008). Mattila P. K., Lappalainen P., Filopodia: Molecular architecture and cellular functions. Nat. Rev. Mol. Cell Biol.
9, 446–454 (2008).
- {{cite key="r39" doi="10.1371/journal.pone.0001072" pmid="17957254" label="39." text="39."}}  (2007). Cojoc D., et al., Properties of the force exerted by filopodia and lamellipodia and the involvement of cytoskeletal components. PLoS One
2, e1072 (2007).
- {{cite key="r40" doi="10.1002/cm.21286" pmid="26887570" label="40." text="40."}}  (2016). Baas P. W., Rao A. N., Matamoros A. J., Leo L., Stability properties of neuronal microtubules. Cytoskeleton (Hoboken)
73, 442–460 (2016).
- {{cite key="r41" doi="10.1016/j.neuron.2015.05.046" pmid="26247859" label="41." text="41."}}  (2015). Kapitein L. C., Hoogenraad C. C., Building the neuronal microtubule cytoskeleton. Neuron
87, 492–506 (2015).
- {{cite key="r42" label="42." text="42."}}  (1995). Cajal S. R., Histology of the Nervous System of Man and Vertebrates (Oxford University Press, New York, 1995), vol. 6.
- {{cite key="r43" label="43." text="43."}}  (2012). Seung S., Connectome: How the Brain’s Wiring Makes Us Who We Are (Houghton Mifflin Harcourt, Boston, MA, 2012).
- {{cite key="r44" doi="10.1093/cercor/12.4.395" pmid="11884355" label="44." text="44."}}  (2002). Wang Y., Gupta A., Toledo-Rodriguez M., Wu C. Z., Markram H., Anatomical, physiological, molecular and circuit properties of nest basket cells in the developing somatosensory cortex. Cereb. Cortex
12, 395–410 (2002).
- {{cite key="r45" doi="10.1101/2020.01.21.911859" pmid="32880371" label="45." text="45."}}  (2020). Xu C. S., et al., A connectome of the adult Drosophila central brain. BioRxiv [Preprint] (2020). 10.1101/2020.01.21.911859 (Accessed January 1, 2021).
- {{cite key="r46" label="46." text="46."}}  (2017). Bierbaum M., Leahy B. D., Alemi A. A., Cohen I., Sethna J. P., Light microscopy at maximal precision. Phys. Rev. X
7, 041007 (2017).
- {{cite key="r47" doi="10.1038/nmeth.3442" pmid="26076424" label="47." text="47."}}  (2015). Sage D., et al., Quantitative evaluation of software packages for single-molecule localization microscopy. Nat. Methods
12, 717–724 (2015).
- {{cite key="r48" label="48." text="48."}}  (1993). Hell S., Reiner G., Cremer C., Stelzer E. H., Aberrations in confocal fluorescence microscopy induced by mismatches in refractive index. J. Microsc.
169, 391–405 (1993).
- {{cite key="r49" doi="10.1364/josaa.9.000154" pmid="1738047" label="49." text="49."}}  (1992). Gibson S. F., Lanni F., Experimental test of an analytical model of aberration in an oil-immersion objective lens used in three-dimensional light microscopy. J. Opt. Soc. Am. A
9, 154–166 (1992).
- {{cite key="r50" doi="10.1364/JOSAA.34.001029" pmid="29036087" label="50." text="50."}}  (2017). Li J., Xue F., Blu T., Fast and accurate three-dimensional point spread function computation for fluorescence microscopy. J. Opt. Soc. Am. A Opt. Image Sci. Vis.
34, 1029–1034 (2017).
- {{cite key="r51" label="51." text="51."}}  (1959). Richards B., Wolf E., Electromagnetic diffraction in optical systems, II. Structure of the image field in an aplanatic system. Proc. R. Soc. Lond. A Math. Phys. Sci.
253, 358–379 (1959).
- {{cite key="r52" doi="10.1364/AO.32.002257" pmid="20820376" label="52." text="52."}}  (1993). Kimura S., Wilson T., Effect of axial pinhole displacement in confocal microscopes. Appl. Opt.
32, 2257–2261 (1993).
- {{cite key="r53" label="53." text="53."}}  (1984). Wilson T., Sheppard C., Theory and Practice of Scanning Optical Microscopy (Academic Press, London, 1984).
- {{cite key="r54" label="54." text="54."}}  (2016). Flicker F., van Wezel J., Charge order in NbSe2. Phys. Rev. B
94, 235135 (2016).
- {{cite key="r55" doi="10.1371/journal.pcbi.1000877" pmid="20700495" label="55." text="55."}}  (2010). Cuntz H., Forstner F., Borst A., Häusser M., One rule to grow them all: A general theory of neuronal branching and its practical application. PLOS Comput. Biol.
6, e1000877 (2010).
- {{cite key="r56" doi="10.1242/dev.014423" pmid="19270170" label="56." text="56."}}  (2009). Corty M. M., Matthews B. J., Grueber W. B., Molecules and mechanisms of dendrite development in Drosophila. Development
136, 1049–1061 (2009).
