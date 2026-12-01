---
title: "Moran’s I quantifies spatio-temporal pattern formation in neural imaging data"
year: "2017"
doi: "10.1093/bioinformatics/btx351"
source_format: "xml"
source_path: "levin_archive/papers/2017ChristophMoranSIQuantifiesSpatioTemporalPatternFormation.xml"
quality: "ok"
quality_reasons: ""
---

# Moran’s I quantifies spatio-temporal pattern formation in neural imaging data

## Abstract

Neural activities of the brain occur through the formation of spatio-temporal patterns. In recent years, macroscopic neural imaging techniques have produced a large body of data on these patterned activities, yet a numerical measure of spatio-temporal coherence has often been reduced to the global order parameter, which does not uncover the degree of spatial correlation. Here, we propose to use the spatial autocorrelation measure Moran’s I, which can be applied to capture dynamic signatures of spatial organization. We demonstrate the application of this technique to collective cellular circadian clock activities measured in the small network of the suprachiasmatic nucleus (SCN) in the hypothalamus.

We found that Moran’s I is a practical quantitative measure of the degree of spatial coherence in neural imaging data. Initially developed with a geographical context in mind, Moran’s I accounts for the spatial organization of any interacting units. Moran’s I can be modified in accordance with the characteristic length scale of a neural activity pattern. It allows a quantification of statistical significance levels for the observed patterns. We describe the technique applied to synthetic datasets and various experimental imaging time-series from cultured SCN explants. It is demonstrated that major characteristics of the collective state can be described by Moran’s I and the traditional Kuramoto order parameter R in a complementary fashion.

Python 2.7 code of illustrative examples can be found in the Supplementary Material.

Supplementary data are available at Bioinformatics online.

## Introduction

Oscillatory brain activities emerge with spatial patterns. Historically, purely temporal recordings with very little spatial resolution were used to study processes in the brain. More recently, with improved recording techniques that introduced high spatial resolution, spatial patterning of brain activities began to gain focus. Using measurements from high-density electrodes, a deep sleep electroencephalogram, previously characterized only by the low temporal frequency, is now reinterpreted as a traveling wave ({{cite key="btx351-B28" doi="10.1523/JNEUROSCI.1318-04.2004" pmid="15295020" text="btx351-B28"}}). Transitions between waking state and coma can be understood as a competition between spatial and temporal instabilities, which causes distinctive spatial patterning ({{cite key="btx351-B40" text="btx351-B40"}}). Spatial patterning is also a feature of epilepsy, the pathologically synchronized state once thought to generate a transiently homogeneous state ({{cite key="btx351-B31" doi="10.1073/pnas.1216958110" pmid="23401510" text="btx351-B31"}}). From the theoretical viewpoint, spontaneous pattern formation in time and space has been understood as a natural consequence of neural network activities ({{cite key="btx351-B10" text="btx351-B10"}}).

Spontaneous spatial organization is an important universal feature of brain activities, existing both in the normal and in abnormal operating states with unique signature patterns. In this paper, we are interested in a measure of spatial coherence in spatially extended oscillating systems as a consequence of synchronization, in particular on the circadian time scale. As one of the most important characteristics of precise time-keeping, synchronization has usually been assessed quantitatively using the Kuramoto order parameter ({{cite key="btx351-B25" text="btx351-B25"}}). This order parameter, however, was developed for mean-field coupled systems and does not take into account the spatial organization of the underlying oscillating system. As a consequence, it might sometimes fail to adequately quantify the degree of synchronization in oscillating systems where the spatial extension plays a definitive role.

Our main motivating example here is the circadian spatio-temporal dynamics recorded in the suprachiasmatic nucleus (SCN), which is a networked ensemble of circadian oscillators ({{cite key="btx351-B34" doi="10.1038/nature00965" pmid="12198538" text="btx351-B34"}}) that can be entrained by external light conditioning ({{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}; {{cite key="btx351-B33" doi="10.1073/pnas.1421200112" pmid="26130804" text="btx351-B33"}}). A significant portion of SCN neurons has been found to be potent oscillators ({{cite key="btx351-B44" doi="10.1073/pnas.0902768106" pmid="19805326" text="btx351-B44"}}). Yet, it is the coupling between them that is thought to be the main contribution to the robustness and precision of the SCN as an oscillator ({{cite key="btx351-B3" doi="10.1016/j.neuron.2005.11.001" pmid="16301169" text="btx351-B3"}}).

Starting some fifteen years ago, it became possible to look into the spatio-temporal patterns of clock-gene expression in the SCN from living cells by time-lapse microscopy ({{cite key="btx351-B23" pmid="10841361" text="btx351-B23"}}). A typical technique would be to introduce a reporter construct (either GFP or luciferase) downstream from the promoter region of what is called the ‘clock’ gene (e.g. *Per1*, *Per2*, or *Bmal1*) that is rhythmically expressed or engineered to be fused to a clock protein. In the case of a luciferase reporter system, the strength of bioluminescence is then considered a proxy for the abundance of the product of the target gene ({{cite key="btx351-B46" doi="10.1073/pnas.0308709101" pmid="14963227" text="btx351-B46"}}). Next, the single-cell reporter expression in the intact network of the SCN explant can be observed in real time by a cooled-CCD camera through a microscope, thus providing detailed information on the spatio-temporal pattern formation. In the seminal paper focusing on the synchronization in the SCN ({{cite key="btx351-B45" doi="10.1126/science.1089287" pmid="14631044" text="btx351-B45"}}), it was found that the phase distribution of the rhythmic gene expression across the SCN is governed by the presence of stable patterns. Neurons in different regions of the SCN showed stable phase relations to each other. It was also found that suppressing inter-neuronal communication by applying the sodium channel blocker TTX led to the disruption of the synchronized neuron rhythmicity in the neonatal SCN. Following that paper, a number of technically similar studies appeared, aimed at capturing the features of the spatio-temporal pattern formation of rhythmicity in the SCN, focusing on either the wave-like patterns ({{cite key="btx351-B16" doi="10.1371/journal.pone.0023568" pmid="21912598" text="btx351-B16"}}), regional specificity ({{cite key="btx351-B14" doi="10.1371/journal.pone.0015869" pmid="21249213" text="btx351-B14"}}), or spatial clustering ({{cite key="btx351-B15" doi="10.1111/j.1460-9568.2011.07682.x" pmid="21488990" text="btx351-B15"}}; {{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}).

To assess the degree of synchronization in such spatio-temporal patterns, the Kuramoto order parameter ({{cite key="btx351-B25" text="btx351-B25"}}) has been the measure of choice and applied to experimental datasets ({{cite key="btx351-B16" doi="10.1371/journal.pone.0023568" pmid="21912598" text="btx351-B16"}}; {{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}). The order parameter accounts for the global degree of the temporal phase coherence among an ensemble of oscillators. In the context of spatio-temporal pattern analysis, the order parameter has a substantial drawback: it does not assume any particular order of interacting oscillators (e.g. the spatial relation of neighbors) and treats all oscillators as indistinguishable from each other. A hypothetical situation with half of the oscillators being out of phase from the other half would result in a zero order parameter. Our intuition, however, tells us that there is a significant amount of order in such a constellation.

Here, we argue that Moran’s *I* (MI) ({{cite key="btx351-B30" pmid="15420245" text="btx351-B30"}}) is a more insightful measure for synchronization in oscillators with spatial structure, such as rhythmic gene expression in data series of brain images. The basic idea of MI is to prescribe a notion of distance between each of two oscillating units. If we are interested in patterns in space, the Euclidean distance between units would be the most natural choice.

We start by giving illustrative examples of MI with artificial datasets and explaining typical behaviors of MI depending on the underlying patterns. As a biological application, we turn to the time series of luciferase imaging from the SCN explants. MI reveals spatial order in paradoxical cases, such as the spiral state where Kuramoto order parameter *R* produces a null value. We also show that MI has potential for characterizing the coupling topology of a network. The experimental data reveal cases in which MI and *R* diverge, and it is demonstrated that complementary use of MI and *R* can capture a collective state in fuller detail.

## Materials and methods

## Moran’s I

‘Spatial autocorrelation’ usually describes the correlation among values of a given variable in dependence on the relative locations between the spatial units ({{cite key="btx351-B17" text="btx351-B17"}}). If ‘neighbors’ tend to have similar values, one generally speaks of a positive spatial autocorrelation, while one speaks of a negative spatial autocorrelation if they tend to have dissimilar values. One of the most prominent measures of spatial autocorrelation is Moran’s index *I* (MI), which is defined as the ratio between the local and the global coherence in accordance with the following formula:

(1)I=1∑ijwij∑ijwij(Xi−X¯)(Xj−X¯)N−1∑i(Xi−X¯)2.Here, *N* denotes the number of observables or spatial units Xi,i=1,2,…,N, while X¯:=1N∑iXi is the mean of *Xi*. The notion of ‘local’ as opposed to ‘global’ is prescribed by the spatial weights matrix *wij* between the *i*-th and *j*-th observables.

## Spatial weight matrix

The above formula implies that MI depends on the choice of the neighborhood topology, i.e. the spatial weights matrix *wij*, and hence the arrangement of locations *Zi* associated with the random variates *Xi*. A common ordering is the arrangement of random variates on a grid or lattice, e.g. pixel locations in a digital image or two-dimensional cellular automata based on square cells ({{cite key="btx351-B29" text="btx351-B29"}}). In such a case, the locations Zi=(xi,yi) are tuples representing coordinates on a two-dimensional raster. A natural definition of adjacency can be then given, e.g. by the von Neumann neighborhood of range *r* via

(2)Nr(xi,yi)={(x,y):|x−xi|+|y−yi|≤r}of a given location (*xi*, *yi*), leading to the corresponding weight matrix

(3)wij:={1ifj∈Nr(xi,yi)andi≠j0inallothercases.It is often the case that the locations *Zi* of the random variates of interest *Xi* are not arranged in a regular pattern such as grids, but can be distributed freely on a two-dimensional plane. Under such circumstances, a common definition ({{cite key="btx351-B17" text="btx351-B17"}}) of a spatial weight matrix is based on the inverse Euclidean distance between two locations *Zi* and *Zj* and is given by

(4)wij:={||Zi−Zj||2−α,ifi≠j0,elsewhere *α* denotes the decay parameter specifying the typical interaction range.

## Image analysis and time series extraction

Previously published bioluminescence time-lapse recordings are analyzed for their spatio-temporal order in Sections 3.3 and 3.4. In Section 3.3, average intensity values are calculated from square-shaped regions of interest (ROIs) that are arranged as a grid that overlays the original image ({{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}). The edge lengths of the ROIs are usually chosen to approximately resemble the size of a single neuron ({{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}). In Section 3.4, time-series data and locations of the circular ROIs that correspond to single neurons have been obtained directly from the published dataset ({{cite key="btx351-B1" doi="10.1073/pnas.1521178113" pmid="27044085" text="btx351-B1"}}). For both datasets, the corresponding time-series data is baseline-detrended by means of a Hodrick-Prescott filter, as previously described ({{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}; {{cite key="btx351-B39" doi="10.1371/journal.pcbi.1004451" pmid="26588000" text="btx351-B39"}}).

## Instantaneous phase

We extracted the instantaneous phase θ(t) and amplitude *A*(*t*) of a given time series *s*(*t*) by means of the analytic signal z(t)=s(t)+iH(s(t)), where H(s(t)):=π−1p.v.∫Rdτs(τ)t−τ is the Hilbert transform, with the integral being evaluated in the sense of Cauchy’s principle value. Within this two-dimensional embedding in the complex plane, the instantaneous phase and amplitude can be naturally defined via θ(t):=arg⁡(z(t)) and A(t):=ℜ(z(t))2+ℑ(z(t))2, respectively. Here, ℑ(z(t)) and ℜ(z(t)) denote the imaginary and real part of the complex analytic signal *z*(*t*) at time *t*, respectively, and arg⁡(z(t)) is the argument of *z*(*t*). Note that arg⁡(z(t)) can be easily computed by the atan2(ℑ(z(t)),ℜ(z(t))) function that computes the arctan⁡(ℑ(z(t))ℜ(z(t))) function with respect to the signs of ℜ(z(t)) and ℑ(z(t)). Throughout this paper, Hilbert transformation of discrete real-valued experimental circadian time-series is performed numerically by the SCIentificPYthon function hilbert.

## Circular statistics and an alternative Moran’s I

Since the domain of instantaneous phases θ(t), numerically obtained as described in Section 2.4, is cyclic in the range −π<0≤π, descriptive statistics cannot be attempted without defining an appropriate distance measure. In this cyclic dataset, Euclidean distances can fail to measure the displacement of two adjacent points on the unit circle, e.g. point x2=π and x1=−π+ϵ are separated by x2−x1=2π−ϵ. A convenient way of defining a distance measure for circular data is to regard each phase as a point on the unit circle of the complex plane. From standard arithmetic with complex numbers, it follows that the distance between two phases *X*1 and *X*2 on the unit circle S1 is given by dθ(X1,X2):=atan2(sin⁡(X1−X2),cos⁡(X1−X2)).

Along these lines, the mean value X¯ of a given set of phases {Xi}i=1N can be evaluated via X¯:=atan2(S¯,C¯), with C¯:=1N∑i=1Ncos⁡(Xi) and S¯:=1N∑i=1Nsin⁡(Xi). Thus, a modified Iθ, defined to take into account the cyclic nature of the spatial units *Xi* of interest, is given by

(5)Iθ:=1∑ijwij∑ijwijdθ(Xi,X¯)dθ(Xj,X¯)N−1∑idθ(Xi,X¯)2.

## Statistical properties

To assess whether a certain index *I*, calculated for a given set of values *Xi* and a well-defined weight matrix *wij*, deviates significantly from the null hypothesis of no spatial autocorrelation, we first determine the sampling distribution of *I* under such a null hypothesis. Two conceptually different ways to obtain the sampling distribution have been proposed, depending on how the null hypothesis of no spatial autocorrelation is realized. One can either randomly sample the values of the spatial units *Xi* from a given distribution (re-sampling approach), or randomly shuffle (randomization approach) the positions of the spatial units for a fixed set of values *Xi* ({{cite key="btx351-B7" text="btx351-B7"}}; {{cite key="btx351-B18" text="btx351-B18"}}). Throughout this paper, we computationally determine the sampling distribution of *I* values under both realizations of the null hypothesis using the Monte-Carlo approach. Subsequent statistical inferences, i.e. whether an observed value of *I* statistically significantly deviates from the null hypothesis, are based on these Monte-Carlo sampling distributions.

## Dynamical systems simulations

Systems of ordinary differential equations as given by Equation (8) are solved using the SCIentificPYthon function odeint.

## Main results

## Intuition behind Moran’s I and its distribution

To get an intuition of how Moran’s *I* (MI) measures the degree of spatial coherence in two-dimensional patterns, we start with synthetic data and its interpretation in terms of MI in Figure 1. The panels (A), (B) and (C) show three different examples of spatial patterns with qualitatively different values of *I*. In all three cases, the spatial weights *wij* are chosen to be one for immediate neighbors in the same row or column, and otherwise zero, as determined by Equation (3).

First, as illustrated in Figure 1(A), the value of MI is close to one if the majority of the domain is occupied by homogeneous patterns. The high positive value of *I* reflects the fact that the majority of the cells are in the same or a similar state as their neighbors and the number of cells that differ from their neighbors is small. In contrast, Figure 1(B) shows a pattern in which every cell is in a state opposite that of its four immediate neighbors. This dominance of the state opposition is reflected by the negative value of *I* = –1 for the pattern observed in Figure 1(B). Last, in Figure 1(C), there is an intermediate case where values in each cell are picked randomly from zero and one with an unbiased probability of 0.5. Despite some subjective resemblance to a spatial pattern in Figure 1(C), Moran’s *I* recognizes the randomness of the distribution of cell values and produces a value very close to zero. In Figure 1(C), cells on average have an equal number of neighbors in the same as in the opposite state.

MI can also be used to prescribe statistical significance to observed patterns. In Figure 1(D) we plot the histogram and the fitted distribution of *I* for the 10 × 10 grid geometry as in Figure 1(A)–(C), obtained by numerical sampling with binary values randomly prescribed to the elements of the grid. The resulting distribution of *I* can be approximated by a normal distribution with mean μ≈−0.01 and a standard deviation of σ≈0.07. Comparing the values of MI from Figure 1(A)–(C), we see that both (A) (nearly perfect spatial coherence) and (B) (the highest possible degree of spatial incoherence) indeed represent extremely rare events, sitting on the tails of the distribution. The case in Figure 1(C), in contrast, lies close to the mean value of the distribution and is hence characterized by a larger probability to be found in a random experiment.

## Using Moran’s I to measure synchronization in oscillating lattices

We now turn to making use of MI to characterize dynamic synchronization processes on a lattice of locally coupled oscillatory units. The motivation for using an alternative measure of synchronization in spatially extended oscillating systems is the following. Originally, the complex order parameter

(6)R(t)eiψ(t):=1N∑j=1Neiθj(t)was introduced by Kuramoto to characterize the degree of synchronization in globally coupled oscillator systems. Here, R(t)∈[0,1] measures the phase coherence, while ψ(t) denotes the ensemble average over all phases θj(t). In this measure, spatial neighborhoodness between oscillators is not present and the presence of local coherence is completely ignored. In the cases of oscillators arranged in a two-dimensional array with local interactions, the global order parameter fails to quantify the degree of synchronization in the emerging pattern.

To make this point clear, we contrast the Kuramoto order parameter and MI in assessing spatial autocorrelation in a two-dimensional oscillating system. The model most widely used to study synchronization phenomena in large populations of oscillating units is the Kuramoto model ({{cite key="btx351-B24" text="btx351-B24"}}), governed by the equation

(7)θ˙i(t)=ωi+∑j=1NΓij(θj(t)−θi(t)).Each of the *N* oscillators is described by a single phase variable θi(t)∈S1 that has an intrinsic frequency *ωi* and is influenced by any other oscillator *j* via the coupling function Γij(θj(t)−θi(t)). In the following, we consider a set of Kuramoto oscillators that couple through nearest neighbor interactions, i.e.

(8)θ˙i(t)=ωi+K∑j∈N1(xj,yj)sin⁡(θj(t)−θi(t)),a system that has been shown to obey a variety of interesting spatial dynamics, such as the emergence of phase clustering, phase waves, or spirals ({{cite key="btx351-B2" text="btx351-B2"}}; {{cite key="btx351-B11" doi="10.1098/rsta.2008.0259" pmid="19218153" text="btx351-B11"}}; {{cite key="btx351-B25" text="btx351-B25"}}). The control parameters are the coupling strength *K* between the oscillators and the spread of their intrinsic frequencies ωi=2πτi. Each of the intrinsic periods (τi) has been sampled from a normal distribution with a mean value of *μ* = 24 h and a standard deviation of σ≈2 h, which approximately resembles the period dispersal of single SCN neurons from mice in the absence of cell-to-cell communication ({{cite key="btx351-B6" doi="10.1098/rspb.2013.0035" pmid="23825203" text="btx351-B6"}}; {{cite key="btx351-B19" doi="10.1177/0748730403260776" pmid="14964702" text="btx351-B19"}}; {{cite key="btx351-B27" doi="10.1016/j.cell.2007.02.047" pmid="17482552" text="btx351-B27"}}).

In Figure 2A–F, we plot representative solutions for different values of *K*, captured at the end (*t* = 100 days) of the integration time to remove the transient dynamics following initial conditions. Figure 2G and H show the dynamical evolution of Moran’s index Iθ(t) and the global phase coherence *R*(*t*) for different values of *K*, respectively. Each simulation starts from the same set of randomly generated initial conditions and an identical distribution of intrinsic frequencies. At first glance, we see that increasing the coupling strength *K* between the oscillators in the array leads to increasing synchronization among them and, as a rule, to an increase in Iθ(t): while Iθ(t) mostly fluctuates around a value close to zero in the absence of coupling with *K* = 0 (see Fig. 2A and G), phase clusters that increase in size emerge with an increasing coupling strength of *K* = 0.01 and *K* = 0.1 (compare Fig. 2B and C), respectively. After a short transient dynamics, Iθ(t) evolves toward higher values and the null hypothesis of no spatial autocorrelation can be rejected with a high degree of certainty (*P* < 0.05). A further increase in coupling strength to a value of *K* = 1 leads to the formation of a stable spiral with a center close to the midpoint of the two-dimensional array (see Fig. 2D). Since the phases are arranged nearly radially around the center of the spiral across their whole co-domain, the mean-field phase coherence *R*(*t*) adopts low values, close to those in the case of *K* = 0.01, see Figure 2H. Without prior knowledge of the spatial phase ordering as seen in Figure 2D, this thus does not speak in favor of a high degree of synchrony. In this case, Iθ(t) is much more reliable.

The high probability of a cell having a neighbor with a proximal phase is reflected by high values of Iθ(t), and hence the null hypothesis of no spatial autocorrelation can be rejected with a high degree of certainty (*P* < 0.05, see also Fig. 2G). A similar picture can be drawn in the case of negative, i.e. *K* < 0, nearest-neighbor couplings. In the negative coupling case, two interacting oscillators tend to attract each other when they are anti-phasic and push each other apart when their phases are close. Such a tendency to adopt phases that are in anti-phasis with respect to the nearest neighbors leads to low values of the classical mean-field phase coherence *R*(*t*), suggesting no synchrony of the ensemble (compare Fig. 2E, F and H). Again, the time-dependent form of MI Iθ(t) reliably detects the spatial anti-correlation inherent in the system, while indicating that the assumption of no spatial autocorrelation can be reliably rejected (*P* < 0.05, see Fig. 2G).

Figure 3 summarizes these findings by plotting the steady-state values of MI, Iθ∞, against R∞ for different coupling strength *K* either for nearest-neighbor (black dots) or for mean-field (gray dots) coupling. The corresponding Supplementary Figures S1 and S2 plot Iθ∞ and R∞ against different values of *K*. Notice that Iθ∞ and R∞ increase with increasing *K* in the case of nearest-neighbor coupling until the particular dynamical state of a stable spiral emerges. In these cases, which occur at 0.1≲K≲0.124 and K≳2.232 for the particular initial conditions chosen in this example, R∞ drops to lower values while Iθ∞ remains high, indicating a high degree of spatial autocorrelation. The locality of coupling matters, since a mean-field coupling topology leads to qualitatively different results in simulations under the same initial conditions of phases and intrinsic frequencies. In the case of the global coupling, increasing coupling strength generally leads to a higher degree of phase coherence R∞ but no increase in Iθ∞, reflecting the absence of any particular spatial structure in the network of coupled oscillators.

In conclusion, MI is a reliable method for detecting spatial autocorrelation that can be seen as a proxy for synchronization in oscillator ensembles with spatial extension. As we have shown in the synthetic datasets, MI sometimes provides more insights than the classical Kuramoto order parameter *R*(*t*), which fails to recognize synchronization reliably in spatially extended systems with local coupling.

## Using Moran’s I to measure synchronization in SCN slices

The mammalian master circadian clock SCN has been shown to obey plasticity with respect to experienced environmental cues. In the SCN tissue, re-organizations in spatio-temporal order of clock-gene expression dynamics have been shown to be correlated with the previously applied light schedule. Entrainment of mice to long photoperiods leads to an increasing phase gap of clock-gene oscillations between the ventro-lateral, and dorso-medial neurons in coronal SCN slices when compared with equinoctial (12:12 light:dark) photoperiods ({{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}; {{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}). Additionally, *in vivo* electrophysiological recordings in the SCN of freely moving mice show broader neuronal activity profiles under long-day conditions than under short-day entrainment ({{cite key="btx351-B43" doi="10.1016/j.cub.2007.01.048" pmid="17320387" text="btx351-B43"}}).

To investigate such spatio-temporal re-orderings on different light-schedules, we apply MI to a previously published dataset, where the gene expression of the core clock-gene *Period 2* (Per2) was measured in SCN tissue slices for mice that experienced different photoperiods ({{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}). Therein, genetically modified adult male mice, carrying a PER2::LUC reporter construct, were entrained for 12 weeks either under equinoctial or long-day LD20:04 conditions before recording.

Coronal slices of SCN tissue explants were maintained *ex vivo*, and bioluminescence recordings were made for more than six days using a charge-coupled device (CCD) at a sampling interval of Δt=0.5h, see Figure 4 A and B for the corresponding baseline-detrended time series and ({{cite key="btx351-B14" doi="10.1371/journal.pone.0015869" pmid="21249213" text="btx351-B14"}}, {{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}) for experimental details. After coarse graining the individual images as described in Section 2.3, instantaneous phases θi(t) of each grid element *i* are determined by means of a discrete Hilbert transformation as described in Section 2.4. Figure 4 C and D shows two examples of the resulting instantaneous phases {θi(t)}i estimated at time *t* = 20 hours in the SCN explants from mice entrained under equinoctial or long-day conditions, respectively. The corresponding histograms of the phase values (see Fig. 4E and F) clearly display the emergence of two disjoint phase clusters upon entrainment to long photoperiods, as previously described ({{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}). The two clusters correspond to the ventro-lateral (VL) and the dorso-medial (DM) regions of the SCN. Here, the oscillations of the VL region peak earlier than those of the DM region as found previously ({{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}). A fit of a bimodal von Mises distribution to the data in Figure 4F reveals a separation of the two clusters’ mean values by Δμ≈1.93rad≈0.61π. Such a strong phase separation leads to a low mean-field phase coherence value of R(t=20h)≈0.49, which contrasts with the high phase coherence observed in the SCN tissue after entrainment to equinox photoperiods (see Fig. 4C and E). Although the global phase coherence differs qualitatively between the two cases, an investigation of Moran’s index Iθ(t) shows that a high degree of spatial autocorrelation is retained for both entrainment conditions. A comparison of the dynamical evolution of *R*(*t*) and Iθ(t) throughout the experiment, as depicted in Figure 4G and H, confirms the findings of the snapshot at t=20h. While the global phase coherence *R*(*t*) is generally high throughout the *in vitro* recordings in the case of equinoctial entrainment (Fig. 4G), it wobbles around 0.5 in the case of long-day entrainment (Fig. 4H). Although Iθ evolves toward lower values throughout the course of the experiment, the observed patterns significantly deviate from the null hypothesis of no spatial autocorrelation (P≪0.05) at all times *t*.

In conclusion, we state once again that a significant spatial autocorrelation, rather than a high value of the mean field phase coherence *R*(*t*), is indicative of a successful synchronization between SCN neurons. By means of a simultaneous analysis of the dynamical evolution of MI and the global phase coherence in a Iθ(t)−R(t) diagram, as depicted in Figure 4I, one can readily distinguish between qualitatively different synchronization behaviors.

## Using Moran’s I to measure synchronization among single SCN neurons

In the mammalian circadian clock, inter-cellular coupling between individual SCN neurons has been shown to constitute the quintessential mechanism in generating its remarkable precision, as can be observed on the SCN tissue or behavioral level. This coupling relies on multiple mechanisms, including neuropeptidergical ({{cite key="btx351-B4" doi="10.1038/nn1419" pmid="15750589" text="btx351-B4"}}), gap junction ({{cite key="btx351-B36" doi="10.1016/s0168-0102(00)00141-3" pmid="10997577" text="btx351-B36"}}) and synaptic couplings ({{cite key="btx351-B45" doi="10.1126/science.1089287" pmid="14631044" text="btx351-B45"}}). It has been shown, for example, that a pharmacological suspension of synaptic couplings by the application of the action potential blocker *tetrodotoxin* (TTX) can lead to a lower degree of phase coherence and a reduced amplitude of oscillations in clock-gene expression activity in neonatal mice ({{cite key="btx351-B45" doi="10.1126/science.1089287" pmid="14631044" text="btx351-B45"}}).

MI can be used to show the effect of TTX on spatial autocorrelation in the SCN-wide circadian oscillations. For this purpose, we re-analyzed a previously published dataset of PER2::LUC bioluminescence recordings in coronal slices of SCN tissue from neonatal to seven-day-old mice that, before being sacrificed, were entrained to equinoctial light-dark cycles. After four days of recordings under culture conditions, TTX was applied to the SCN tissue for a duration of six subsequent days. It was then washed out and the recordings continued for another eight days. By manually identifying and tracking the individual neurons, as done in ({{cite key="btx351-B1" doi="10.1073/pnas.1521178113" pmid="27044085" text="btx351-B1"}}), each time trace in the dataset can be associated with the rhythm of a single cell *i* that has a well defined location *Zi*. The single cell time traces of every tracked cell under all three conditions are depicted in Figure 5A. Instantaneous phases of these time traces were calculated as described in Section 2.4 after detrending the data by means of a Hodrick-Prescott filter, as described in Section 2.3. Subsequently, Iθ(t) is calculated by using a spatial weight matrix that is based on the inverse Euclidean distance between two locations as given by Equation (4) for *α* = 1. Figure 5B depicts the dynamical evolution of Iθ(t) and *R*(*t*) throughout the experiment. Figure 5C–E shows representative situations from all three conditions.

Initially, all cells show robust coherent circadian rhythms of bioluminescence reporter oscillations (see Fig. 5A). An inspection of the spatial organization of instantaneous phases reveals a phase wave that propagates from the dorsal to the ventral part of the SCN, see Figure 5C for an example. This spatial organization is reflected in a high MI value, i.e. Iθ≈0.22, which deviates significantly from the null hypothesis of no spatial autocorrelation (P≪0.05). Application of TTX leads to a reduced oscillation amplitude (see Fig. 5A), decreased phase coherence *R*(*t*) as shown in ({{cite key="btx351-B41" doi="10.1177/0748730416680904" pmid="28326909" text="btx351-B41"}}) as well as Figure 5B and, on top of that, a gradual decline in spatial autocorrelation as measured by Moran’s index Iθ(t), see Figure 5B and D. Although still significantly different from a purely random pattern (compare Fig. 5B, D and Supplementary Fig. S5), i.e. the probability that adjacent cells have a similar phase is high, Iθ(t) experiences a substantial decrease under TTX. After washing out the neurotoxin, the spatial organization in the form of a phase wave gradually re-emerges while the phase coherence returns to the control level immediately, and Moran’s index Iθ(t) increases until it reaches a value that is comparable to the control condition before the application of TTX.

## Conclusion

The concept of spatial autocorrelation found broad application in diverse disciplines such as geography ({{cite key="btx351-B8" text="btx351-B8"}}; {{cite key="btx351-B17" text="btx351-B17"}}), ecology ({{cite key="btx351-B37" text="btx351-B37"}},{{cite key="btx351-B38" text="btx351-B38"}}) and economics. Curiously, it escaped the attention of neuroscientists, with a few exceptions, e.g. ({{cite key="btx351-B21" doi="10.3389/fncom.2010.00021" pmid="20725522" text="btx351-B21"}}; {{cite key="btx351-B26" text="btx351-B26"}}; {{cite key="btx351-B35" doi="10.1016/j.bpj.2016.07.019" pmid="27558728" text="btx351-B35"}}). One reason for this neglect might be that the spatio-temporal patterns have been difficult to measure from the brain or neural tissues. Another reason might be that a spatio-temporal pattern has not been a clear parameter associated with a neural function and has therefore been discarded as an epiphenomenon.

We showed that a suitable application of MI successfully characterizes spatio-temporal patterning in the collective circadian timekeeping of the SCN neurons. Spatial patterning is one aspect of synchronization in collective activities of neurons that occurs spontaneously. In the modular structure of the brain, this can mean localized activation of specific functional modules. The emergent pattern formation is also a key feature of the spatial sectioning of gene expression during development ({{cite key="btx351-B42" doi="10.1016/j.cell.2016.01.028" pmid="26871631" text="btx351-B42"}}). Adaptation and learning drive complex yet patterned organization, such as pinwheel-like arrangements of orientation columns ({{cite key="btx351-B22" doi="10.1073/pnas.0138051100" pmid="12601163" text="btx351-B22"}}). All of these are hallmarks of the synchronized brain state that creates spatially heterogeneous patterns.

Here, we showed that a suitable application of Moran’s *I* (MI), a global index for spatial autocorrelation, can successfully characterize the spatio-temporal patterning of brain activities. The self-contained network of the SCN makes an ideal platform for such studies. It has been shown that by controlling the coupling between neurons in either phase-attractive (positive) or phase-repulsive (negative) polarity, the pattern of oscillation phases in clock-gene expression can be made tunable ({{cite key="btx351-B5" doi="10.1016/j.neuron.2016.12.022" pmid="28065650" text="btx351-B5"}}; {{cite key="btx351-B33" doi="10.1073/pnas.1421200112" pmid="26130804" text="btx351-B33"}}). Conversely, by observing the spatial patterns, the underlying coupling structure in the network can be deduced, as shown in Section 3.2 for synthetic data, produced by nearest-neighbor coupling versus mean-field coupling in an ensemble of phase oscillators. A proper quantification of patterns is instrumental for this purpose. MI in combination with Monte-Carlo simulations of the underlying sampling distributions flexibly offers a statistical test for the presence of spatial autocorrelation (i.e. patterns) for a broad range of different system sizes, neighborhood specifications (i.e. weight matrices *wij*), and variates (*Xi*). We introduced a modified index Iθ to identify spatial autocorrelations in systems with cyclic variates such as oscillation phases. On top of that, by plotting the order parameter *R* and *I* in the same plane, we can discriminate qualitatively different synchronization behaviors in both synthetic and experimental data, as we have shown in Sections 3.2–3.4.

Throughout this paper, we applied MI exclusively to spatially extended data in two dimensions. The method can also be adapted to systems in other spatial dimensions. It has the potential to quantify the spatio-temporal organization in a variety of biological and neural systems, such as one-dimensional chains of oscillators ({{cite key="btx351-B12" text="btx351-B12"}}) in developing animals ({{cite key="btx351-B20" doi="10.1038/nature04861" pmid="16760970" text="btx351-B20"}}) or three-dimensional fMRI data ({{cite key="btx351-B9" doi="10.1038/nn.4499" pmid="28230848" text="btx351-B9"}}). Finally, it should be noted that any measure of spatial autocorrelation for a given pattern in space depends on the characteristic length one implicitly chooses by defining a specific neighborhood relationship, i.e. the spatial weights *wij*. Spatial correlograms, i.e. plots where *I* is plotted against different distance classes or spatial lags, can be useful for identifying the characteristic length scale of spatially recurrent patterns such as zebra stripes or segmentation patterns that occur in the larval development of insects. There are potential alternatives to MI, such as the phase coherence *Ri* on spatial subsets *i*. However, its conceptual simplicity and historical use in other fields makes MI an intuitive yet quantitative measure of spatial order in neural imaging data.

## Supplementary Material

Supplementary DataClick here for additional data file.

Supplementary DataClick here for additional data file.

## Acknowledgements

We gratefully thank Drs. Jennifer Evans, Daniel Granados-Fuentes and Erik Herzog for sharing experimental data. We also appreciate the editorial support given by Mitch Cohen at Wissenschaftskolleg zu Berlin.

## Funding

This work has been supported by the Deutsche Forschungsgemeinschaft [grant number BO 3612/2-1]. CS acknowledges support from the Joachim Herz Stiftung. JM acknowledges support from JSPS for KAKENHI grants [grant numbers 16H01652 and 16K08538] and Berliner Antike-Kolleg [BAK-F1-2017].

*Conflict of Interest*: none declared.

## References

Abel J.H.
et al. (2016) 
Functional network inference of the suprachiasmatic nucleus. Proc. Natl. Acad. Sci. USA, 113, 4512–4517.Acebrón J.A.
et al. (2005) 
The Kuramoto model: a simple paradigm for synchronization phenomena. Rev. Mod. Phys., 77, 137–185.Aton S.J., Herzog E.D. (2005) 
Come together, right…now: synchronization of rhythms in a mammalian circadian clock. Neuron, 48, 531–534.Aton S.J.
et al. (2005) 
Vasoactive intestinal polypeptide mediates circadian rhythmicity and synchrony in mammalian clock neurons. Nat. Neurosci., 8, 476–483.Azzi A.
et al. (2017) 
Network dynamics mediate circadian clock plasticity. Neuron, 93, 1–10.Bloch G.
et al. (2013) 
Socially synchronized circadian oscillators. Proc. R. Soc. B, 280, 20130035..Cliff A.D., Ord K. (1971) 
Evaluating the percentage points of a spatial autocorrelation coefficient. Geogr. Anal., 3, 51–62.Cliff A.D., Ord K. (1981) Spatial Processes: Models & Applications. 
Pion Limited, 
London.Cohen J.D.
et al. (2017) 
Computational approaches to fMRI analysis. Nat. Neurosci., 20, 304–313.Ermentrout B. (1998) 
Neural networks as spatio-temporal pattern-forming systems. Rep. Prog. Phys., 61, 353.Ermentrout B., Ko T.-W. (2009) 
Delays and weakly coupled neuronal oscillators. Phil. Trans. R. Soc. A, 367, 1097–1115.Ermentrout G.B., Kopell N. (1984) 
Frequency plateaus in a chain of weakly coupled oscillators, I. SIAM J. Math. Anal., 15, 215–237.Evans J.
et al. (2013) 
Dynamic interactions mediated by nonredundant signaling mechanisms couple circadian clock neurons. Neuron, 80, 973–983.Evans J.A.
et al. (2011) 
Intrinsic regulation of spatiotemporal organization within the suprachiasmatic nucleus. Plos One, 6, e15869..Foley N.C.
et al. (2011) 
Characterization of orderly spatiotemporal patterns of clock gene activation in mammalian suprachiasmatic nucleus. Eur. J. Neurosci., 33, 1851–1865.Fukuda H.
et al. (2011) 
Quantitative analysis of phase wave of gene expression in the mammalian central circadian clock network. Plos One, 6, e23568..Getis A. (2007) 
Reflections on spatial autocorrelation. Reg. Sci. Urban Econ., 37, 491–496.Goodchild M.F. (1986) Spatial Autocorrelation: Concepts and Techniques in Modern Geography. 
Geo Books, 
Norwich.Herzog E.D.
et al. (2004) 
Temporal precision in the mammalian circadian system: a reliable clock from less reliable neurons. J. Biol. Rhythms, 19, 35–46.Horikawa K.
et al. (2006) 
Noise-resistant and synchronized oscillation of the segmentation clock. Nature, 441, 719–723.Iannella N.L.
et al. (2010) 
Spike timing-dependent plasticity as the origin of the formation of clustered synaptic efficacy engrams. Front. Comput. Neurosci., 4, 21..Kang K.
et al. (2003) 
Mexican hats and pinwheels in visual cortex. Proc. Natl. Acad. Sci. USA, 100, 2848–2853.Kuhlman S.J.
et al. (2000) 
GFP fluorescence reports Period 1 circadian gene regulation in the mammalian biological clock. Neuroreport, 11, 1479–1482.Kuramoto Y. (1975) Self-entrainment of a population of coupled non-linear oscillators In: Araki P.H. (ed) International Symposium on Mathematical Problems in Theoretical Physics, Number 39 in Lecture Notes in Physics, 
Springer, 
Berlin, Heidelberg, pp. 420–422.Kuramoto Y. (1984) Chemical Oscillations, Waves, and Turbulence, Volume 19. 
Springer Science & Business Media, 
Berlin-Heidelberg-New York-Tokyo.Spatial and temporal analysis of glutamate receptor localisation at the Drosophila neuromuscular junctionLiu A.C.
et al. (2007) 
Intercellular coupling confers robustness against mutations in the SCN circadian clock network. Cell, 129, 605–616.Massimini M.
et al. (2004) 
The sleep slow oscillation as a traveling wave. J. Neurosci., 24, 6862–6870.Moore E.F. (1962) 
Machine models of self-reproduction. Math. Problems Biol. Sci. Proc. Syrup. Appl. Math., 14, 17–33.Moran P.A. (1950) 
Notes on continuous stochastic phenomena. Biometrika, 37, 17–23.Muldoon S.F.
et al. (2013) 
Spatially clustered neuronal assemblies comprise the microstructure of synchrony in chronically epileptic networks. Proc. Natl. Acad. Sci. USA, 110, 3567–3572.Myung J.
et al. (2012) 
Period coding of Bmal1 oscillators in the suprachiasmatic nucleus. J. Neurosci., 32, 8900–8918.Myung J.
et al. (2015) 
GABA-mediated repulsive coupling between circadian clock neurons in the SCN encodes seasonal time. Proc. Natl. Acad. Sci. USA, 112, E3920–E3929.Reppert S.M., Weaver D.R. (2002) 
Coordination of circadian timing in mammals. Nature, 418, 935–941.Robinson B.
et al. (2016) 
Stochastic subcellular organization of dense-core vesicles revealed by point pattern analysis. Biophys. J., 111, 852–863.Shinohara K.
et al. (2000) 
Effects of gap junction blocker on vasopressin and vasoactive intestinal polypeptide rhythms in the rat suprachiasmatic nucleus in vitro. Neurosci. Res., 38, 43–47.Sokal R.R., Oden N.L. (1978a) 
Spatial autocorrelation in biology: 1. Methodology. Biol. J. Linn. Soc., 10, 199–228.Sokal R.R., Oden N.L. (1978b) 
Spatial autocorrelation in biology: 2. Some biological implications and four applications of evolutionary and ecological interest. Biol. J. Linn. Soc., 10, 229–249.St. John P.C., Doyle F.J. (2015) 
Quantifying Stochastic Noise in Cultured Circadian Reporter Cells. PLoS Comput. Biol., 11, e1004451.Steyn-Ross M.L.
et al. (2013) 
Interacting turing-hopf instabilities drive symmetry-breaking transitions in a mean-field model of the cortex: a mechanism for the slow oscillation. Phys. Rev. X, 3, 021005.Taylor S.R.
et al. (2016) 
Resynchronization dynamics reveal that the ventral entrains the dorsal suprachiasmatic nucleus. J. Biol. Rhythms, 32, 35–47.Tsiairis C., Aulehla A. (2016) 
Self-organization of embryonic genetic oscillators into spatiotemporal wave patterns. Cell, 164, 656–667.VanderLeest H.T.
et al. (2007) 
Seasonal encoding by the circadian pacemaker of the SCN. Curr. Biol., 17, 468–473.Webb A.B.
et al. (2009) 
Intrinsic, nondeterministic circadian rhythm generation in identified mammalian neurons. Proc. Natl. Acad. Sci. USA, 106, 16493–16498.Yamaguchi S.
et al. (2003) 
Synchronization of cellular clocks in the suprachiasmatic nucleus. Science, 302, 1408–1412.Yoo S.-H.
et al. (2004) 
PERIOD2::LUCIFERASE real-time reporting of circadian dynamics reveals persistent circadian oscillations in mouse peripheral tissues. Proc. Natl. Acad. Sci. USA, 101, 5339–5346.

## Associated Data

## Supplementary Materials

Supplementary DataClick here for additional data file.

Supplementary DataClick here for additional data file.

## Bibliography

- {{cite key="btx351-B1" doi="10.1073/pnas.1521178113" pmid="27044085" text="btx351-B1"}}  (2016). Abel J.H.
et al. (2016) 
Functional network inference of the suprachiasmatic nucleus. Proc. Natl. Acad. Sci. USA, 113, 4512–4517.
- {{cite key="btx351-B2" text="btx351-B2"}}  (2005). Acebrón J.A.
et al. (2005) 
The Kuramoto model: a simple paradigm for synchronization phenomena. Rev. Mod. Phys., 77, 137–185.
- {{cite key="btx351-B3" doi="10.1016/j.neuron.2005.11.001" pmid="16301169" text="btx351-B3"}}  (2005). Aton S.J., Herzog E.D. (2005) 
Come together, right…now: synchronization of rhythms in a mammalian circadian clock. Neuron, 48, 531–534.
- {{cite key="btx351-B4" doi="10.1038/nn1419" pmid="15750589" text="btx351-B4"}}  (2005). Aton S.J.
et al. (2005) 
Vasoactive intestinal polypeptide mediates circadian rhythmicity and synchrony in mammalian clock neurons. Nat. Neurosci., 8, 476–483.
- {{cite key="btx351-B5" doi="10.1016/j.neuron.2016.12.022" pmid="28065650" text="btx351-B5"}}  (2017). Azzi A.
et al. (2017) 
Network dynamics mediate circadian clock plasticity. Neuron, 93, 1–10.
- {{cite key="btx351-B6" doi="10.1098/rspb.2013.0035" pmid="23825203" text="btx351-B6"}}  (2013). Bloch G.
et al. (2013) 
Socially synchronized circadian oscillators. Proc. R. Soc. B, 280, 20130035..
- {{cite key="btx351-B7" text="btx351-B7"}}  (1971). Cliff A.D., Ord K. (1971) 
Evaluating the percentage points of a spatial autocorrelation coefficient. Geogr. Anal., 3, 51–62.
- {{cite key="btx351-B8" text="btx351-B8"}}  (1981). Cliff A.D., Ord K. (1981) Spatial Processes: Models & Applications. 
Pion Limited, 
London.
- {{cite key="btx351-B9" doi="10.1038/nn.4499" pmid="28230848" text="btx351-B9"}}  (2017). Cohen J.D.
et al. (2017) 
Computational approaches to fMRI analysis. Nat. Neurosci., 20, 304–313.
- {{cite key="btx351-B10" text="btx351-B10"}}  (1998). Ermentrout B. (1998) 
Neural networks as spatio-temporal pattern-forming systems. Rep. Prog. Phys., 61, 353.
- {{cite key="btx351-B11" doi="10.1098/rsta.2008.0259" pmid="19218153" text="btx351-B11"}}  (2009). Ermentrout B., Ko T.-W. (2009) 
Delays and weakly coupled neuronal oscillators. Phil. Trans. R. Soc. A, 367, 1097–1115.
- {{cite key="btx351-B12" text="btx351-B12"}}  (1984). Ermentrout G.B., Kopell N. (1984) 
Frequency plateaus in a chain of weakly coupled oscillators, I. SIAM J. Math. Anal., 15, 215–237.
- {{cite key="btx351-B13" doi="10.1016/j.neuron.2013.08.022" pmid="24267653" text="btx351-B13"}}  (2013). Evans J.
et al. (2013) 
Dynamic interactions mediated by nonredundant signaling mechanisms couple circadian clock neurons. Neuron, 80, 973–983.
- {{cite key="btx351-B14" doi="10.1371/journal.pone.0015869" pmid="21249213" text="btx351-B14"}}  (2011). Evans J.A.
et al. (2011) 
Intrinsic regulation of spatiotemporal organization within the suprachiasmatic nucleus. Plos One, 6, e15869..
- {{cite key="btx351-B15" doi="10.1111/j.1460-9568.2011.07682.x" pmid="21488990" text="btx351-B15"}}  (2011). Foley N.C.
et al. (2011) 
Characterization of orderly spatiotemporal patterns of clock gene activation in mammalian suprachiasmatic nucleus. Eur. J. Neurosci., 33, 1851–1865.
- {{cite key="btx351-B16" doi="10.1371/journal.pone.0023568" pmid="21912598" text="btx351-B16"}}  (2011). Fukuda H.
et al. (2011) 
Quantitative analysis of phase wave of gene expression in the mammalian central circadian clock network. Plos One, 6, e23568..
- {{cite key="btx351-B17" text="btx351-B17"}}  (2007). Getis A. (2007) 
Reflections on spatial autocorrelation. Reg. Sci. Urban Econ., 37, 491–496.
- {{cite key="btx351-B18" text="btx351-B18"}}  (1986). Goodchild M.F. (1986) Spatial Autocorrelation: Concepts and Techniques in Modern Geography. 
Geo Books, 
Norwich.
- {{cite key="btx351-B19" doi="10.1177/0748730403260776" pmid="14964702" text="btx351-B19"}}  (2004). Herzog E.D.
et al. (2004) 
Temporal precision in the mammalian circadian system: a reliable clock from less reliable neurons. J. Biol. Rhythms, 19, 35–46.
- {{cite key="btx351-B20" doi="10.1038/nature04861" pmid="16760970" text="btx351-B20"}}  (2006). Horikawa K.
et al. (2006) 
Noise-resistant and synchronized oscillation of the segmentation clock. Nature, 441, 719–723.
- {{cite key="btx351-B21" doi="10.3389/fncom.2010.00021" pmid="20725522" text="btx351-B21"}}  (2010). Iannella N.L.
et al. (2010) 
Spike timing-dependent plasticity as the origin of the formation of clustered synaptic efficacy engrams. Front. Comput. Neurosci., 4, 21..
- {{cite key="btx351-B22" doi="10.1073/pnas.0138051100" pmid="12601163" text="btx351-B22"}}  (2003). Kang K.
et al. (2003) 
Mexican hats and pinwheels in visual cortex. Proc. Natl. Acad. Sci. USA, 100, 2848–2853.
- {{cite key="btx351-B23" pmid="10841361" text="btx351-B23"}}  (2000). Kuhlman S.J.
et al. (2000) 
GFP fluorescence reports Period 1 circadian gene regulation in the mammalian biological clock. Neuroreport, 11, 1479–1482.
- {{cite key="btx351-B24" text="btx351-B24"}}  (1975). Kuramoto Y. (1975) Self-entrainment of a population of coupled non-linear oscillators In: Araki P.H. (ed) International Symposium on Mathematical Problems in Theoretical Physics, Number 39 in Lecture Notes in Physics, 
Springer, 
Berlin, He
- {{cite key="btx351-B25" text="btx351-B25"}}  (1984). Kuramoto Y. (1984) Chemical Oscillations, Waves, and Turbulence, Volume 19. 
Springer Science & Business Media, 
Berlin-Heidelberg-New York-Tokyo.
- {{cite key="btx351-B26" text="btx351-B26"}}  (2015). Lee Y.-H. (2015) Spatial and temporal analysis of glutamate receptor localisation at the Drosophila neuromuscular junction. Dissertation. Humboldt-Universität zu Berlin, Lebenswissenschaftliche Fakultät, Berlin, Germany.
- {{cite key="btx351-B27" doi="10.1016/j.cell.2007.02.047" pmid="17482552" text="btx351-B27"}}  (2007). Liu A.C.
et al. (2007) 
Intercellular coupling confers robustness against mutations in the SCN circadian clock network. Cell, 129, 605–616.
- {{cite key="btx351-B28" doi="10.1523/JNEUROSCI.1318-04.2004" pmid="15295020" text="btx351-B28"}}  (2004). Massimini M.
et al. (2004) 
The sleep slow oscillation as a traveling wave. J. Neurosci., 24, 6862–6870.
- {{cite key="btx351-B29" text="btx351-B29"}}  (1962). Moore E.F. (1962) 
Machine models of self-reproduction. Math. Problems Biol. Sci. Proc. Syrup. Appl. Math., 14, 17–33.
- {{cite key="btx351-B30" pmid="15420245" text="btx351-B30"}}  (1950). Moran P.A. (1950) 
Notes on continuous stochastic phenomena. Biometrika, 37, 17–23.
- {{cite key="btx351-B31" doi="10.1073/pnas.1216958110" pmid="23401510" text="btx351-B31"}}  (2013). Muldoon S.F.
et al. (2013) 
Spatially clustered neuronal assemblies comprise the microstructure of synchrony in chronically epileptic networks. Proc. Natl. Acad. Sci. USA, 110, 3567–3572.
- {{cite key="btx351-B32" doi="10.1523/JNEUROSCI.5586-11.2012" pmid="22745491" text="btx351-B32"}}  (2012). Myung J.
et al. (2012) 
Period coding of Bmal1 oscillators in the suprachiasmatic nucleus. J. Neurosci., 32, 8900–8918.
- {{cite key="btx351-B33" doi="10.1073/pnas.1421200112" pmid="26130804" text="btx351-B33"}}  (2015). Myung J.
et al. (2015) 
GABA-mediated repulsive coupling between circadian clock neurons in the SCN encodes seasonal time. Proc. Natl. Acad. Sci. USA, 112, E3920–E3929.
- {{cite key="btx351-B34" doi="10.1038/nature00965" pmid="12198538" text="btx351-B34"}}  (2002). Reppert S.M., Weaver D.R. (2002) 
Coordination of circadian timing in mammals. Nature, 418, 935–941.
- {{cite key="btx351-B35" doi="10.1016/j.bpj.2016.07.019" pmid="27558728" text="btx351-B35"}}  (2016). Robinson B.
et al. (2016) 
Stochastic subcellular organization of dense-core vesicles revealed by point pattern analysis. Biophys. J., 111, 852–863.
- {{cite key="btx351-B36" doi="10.1016/s0168-0102(00)00141-3" pmid="10997577" text="btx351-B36"}}  (2000). Shinohara K.
et al. (2000) 
Effects of gap junction blocker on vasopressin and vasoactive intestinal polypeptide rhythms in the rat suprachiasmatic nucleus in vitro. Neurosci. Res., 38, 43–47.
- {{cite key="btx351-B37" text="btx351-B37"}}  (). Sokal R.R., Oden N.L. (1978a) 
Spatial autocorrelation in biology: 1. Methodology. Biol. J. Linn. Soc., 10, 199–228.
- {{cite key="btx351-B38" text="btx351-B38"}}  (). Sokal R.R., Oden N.L. (1978b) 
Spatial autocorrelation in biology: 2. Some biological implications and four applications of evolutionary and ecological interest. Biol. J. Linn. Soc., 10, 229–249.
- {{cite key="btx351-B39" doi="10.1371/journal.pcbi.1004451" pmid="26588000" text="btx351-B39"}}  (2015). St. John P.C., Doyle F.J. (2015) 
Quantifying Stochastic Noise in Cultured Circadian Reporter Cells. PLoS Comput. Biol., 11, e1004451.
- {{cite key="btx351-B40" text="btx351-B40"}}  (2013). Steyn-Ross M.L.
et al. (2013) 
Interacting turing-hopf instabilities drive symmetry-breaking transitions in a mean-field model of the cortex: a mechanism for the slow oscillation. Phys. Rev. X, 3, 021005.
- {{cite key="btx351-B41" doi="10.1177/0748730416680904" pmid="28326909" text="btx351-B41"}}  (2016). Taylor S.R.
et al. (2016) 
Resynchronization dynamics reveal that the ventral entrains the dorsal suprachiasmatic nucleus. J. Biol. Rhythms, 32, 35–47.
- {{cite key="btx351-B42" doi="10.1016/j.cell.2016.01.028" pmid="26871631" text="btx351-B42"}}  (2016). Tsiairis C., Aulehla A. (2016) 
Self-organization of embryonic genetic oscillators into spatiotemporal wave patterns. Cell, 164, 656–667.
- {{cite key="btx351-B43" doi="10.1016/j.cub.2007.01.048" pmid="17320387" text="btx351-B43"}}  (2007). VanderLeest H.T.
et al. (2007) 
Seasonal encoding by the circadian pacemaker of the SCN. Curr. Biol., 17, 468–473.
- {{cite key="btx351-B44" doi="10.1073/pnas.0902768106" pmid="19805326" text="btx351-B44"}}  (2009). Webb A.B.
et al. (2009) 
Intrinsic, nondeterministic circadian rhythm generation in identified mammalian neurons. Proc. Natl. Acad. Sci. USA, 106, 16493–16498.
- {{cite key="btx351-B45" doi="10.1126/science.1089287" pmid="14631044" text="btx351-B45"}}  (2003). Yamaguchi S.
et al. (2003) 
Synchronization of cellular clocks in the suprachiasmatic nucleus. Science, 302, 1408–1412.
- {{cite key="btx351-B46" doi="10.1073/pnas.0308709101" pmid="14963227" text="btx351-B46"}}  (2004). Yoo S.-H.
et al. (2004) 
PERIOD2::LUCIFERASE real-time reporting of circadian dynamics reveals persistent circadian oscillations in mouse peripheral tissues. Proc. Natl. Acad. Sci. USA, 101, 5339–5346.
