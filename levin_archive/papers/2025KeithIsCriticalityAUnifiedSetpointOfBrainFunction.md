# Is criticality a unified set-point of brain function?

### Keith B Hengen

### Woodrow L Shew

- Author information

- Article notes

- Copyright and License information

Equal Contribution

Lead contact: khengen@wustl.edu

Author Contributions

W.L.S. conceived of the initial collaboration. K.B.H. and W.L.S. envisioned the project, made the figures, and wrote the paper. K.B.H. and W.L.S. wrote the code to produce synthetic data used in Figure 2 . W.L.S. developed code and ran meta-analyses in Figures 3 – 5 .

Corresponding Authors: khengen@wustl.edu , shew@uark.edu

Issue date 2025 Aug 20.

## SUMMARY

Brains face selective pressure to optimize computation, broadly defined. This is achieved by mechanisms including development, plasticity, and homeostasis. Is there a universal optimum around which the healthy brain tunes itself, across time and individuals? The criticality hypothesis posits such a set-point. Criticality is a state imbued with internally-generated, multi-scale, marginally-stable dynamics that maximize features of information processing. Experimental support emerged two decades ago and has accumulated at an accelerating pace, despite disagreement. Here, we lay out the logic of criticality as a general computational end-point and review experimental evidence. We perform a meta-analysis of 140 datasets published between 2003 and 2024. We find that a long-standing controversy is the product of a methodological choice with no bearing on underlying dynamics. Our results suggest that a new generation of research can leverage criticality — as a unifying principle of brain function — to accelerate understanding of behavior, cognition, and disease.

## eTOC Blurb:

Hengen and Shew propose that criticality—a state with scale-invariant dynamics—is a universal computational set-point of healthy brains. Their meta-analysis of two decades of research reconciles contradictory findings. They present eight predictions that emerge when criticality is understood as an optimization principle that maximizes the brain’s computational power.

## An endpoint to homeostasis

Is there a unifying rule of computation in biology? Has evolution inevitably settled on a key principle that accounts for the the brain’s capacity to generate behavior and cognition? Or is each brain function in each animal individually governed by different rules, without common ground? One direct path to answering such a question is to ask if there is a universal homeostatic endpoint that can account for computational capacity, flexibility and robustness. Put another way, brains maintain themselves at some point that allows for all of behavior and cognition, despite enormous variability, unpredictability, and perturbation throughout life. Understanding such a set-point, should it exist, would give insight into the mathematical principles at the core of the brain’s power. Through a combination of first principles reasoning and a growing body of evidence, we propose and evaluate a candidate solution to this problem.

Brains are the physical basis of biological computation. Brain functions, such as those underlying behaviors, are directly caused by the computations of neuronal populations. In some cases, a highly specialized, permanent solution is needed; the conversion of light into a neurobiological signal requires light sensitive molecules that are of little use to olfaction, for example. More often, however, the computations are not hard-wired; they must be learned on the fly, capable of reconfiguration to accommodate diverse, ever-changing environmental conditions, experiences, and perturbations.

It is tempting to suppose that flexible computation implies a lack of constraint— each system is free to drift and be sculpted by experience and associative plasticity. But just as the tuning of a photosensitive molecule is essential to its function, the ability of a network of neurons to transmit and transform information also requires tuning; it is neither inevitable nor trivial. Consider: the principles that allow for flexible computation are intrinsically destabilizing. Mechanisms of learning and memory—Hebbian plasticity–operate by positive feedback. Left unchecked, LTP and LTD lead to catastrophic saturation or silence, respectively, at the circuit level 1 – 5 . In simple terms, a brain that can learn requires some form of active stabilization. Known mechanisms of homeostatic plasticity—cellular and synaptic–are well-positioned to counteract these destabilizing forces 6 – 12 . However, our understanding of such homeostatic mechanisms is, to some extent arbitrary—there is little a priori reason to predict that a neuron’s mean firing rate should be 3.2 Hz, for example. What determines the variegated set-points throughout the central nervous system? Ultimately, the target of homeostasis in the brain is behavior; stabilizing a neuron’s firing rate is of little value if it does not contribute to reliable behavior. Because evolution can only select for behavior 13 , and because behavior arises from the coordinated activity of millions to billions of neurons, there is a selective pressure for homeostatic processes in the brain to actively maintain an optimal set-point at the level of population computation that gives rise to behavior.

The elucidation of such a set-point would crystallize a fundamental principle of neurobiology. There are homeostatic set-points at many levels of organization, including molecular biology, synaptic physiology, and single-cell biophysics. However, since behavior is the target of selective forces, we suggest that the end-point of neuronal homeostasis must lie at the level of brain physiology penultimate to behavior - that is, at the level of neuronal population dynamics. While myriad genetic, molecular, synaptic, and cellular factors obviously shape and constrain neuronal function, the relevance of these factors is ultimately determined by their impact on population dynamics and thus behavior.

As discussed above, an adaptable neuronal population is precarious; optimal and reliable function requires active maintenance. This raises the question, “what aspect of population dynamics should be the target of homeostatic constraint?” To make this more coherent, consider a thought experiment; imagine that you are responsible for tuning the activity of billions of neurons. You have one knob for each and every parameter that controls population dynamics - cell-type specific wiring rules, synaptic strengths, the relative importance of excitation and inhibition, differences in single neuron biophysics, network structure, assorted time constants, and countless others. You can try all possible combinations of the knobs, searching an enormous space of set-points, seeking a state that suits computation. Such a search would reveal large regions of parameter space that are not viable for general, flexible computation. One region might be good for a specific task, but poor for another. For example, a desynchronized region might be well-suited for low-noise sensory coding, but perform poorly for long-range coordination across brain regions. Much of the parameter space would be relatively insensitive to small adjustments of the knobs. However, you would occasionally encounter an abrupt change in population dynamics. This is analogous to how water behaves identically at 10 °C and 8 °C, but water at 1 °C is quite different than water at −1 °C. Such a tipping point goes by many names including a bifurcation, a phase transition, or simply a boundary in parameter space. At a special kind of boundary, called criticality, population dynamics emerge with multiple properties ideally-suited for flexible computation ( Fig. 1 ). A neuronal population at criticality maximizes dynamic range, information storage, information transmission, controllability, susceptibility, and more (more details in the next section and previous reviews 14 – 16 ). Thus it seems that, combined with learning rules, operating near this set-point should allow your network to achieve any desirable function. In other words, a brain tuned to criticality should be able to learn to do almost anything.

### Figure 1. Criticality: a high-point in the computational fitness landscape.

Myriad properties of brain circuits (the “horizontal” axes depicted here) impact four fundamental elements of computation (“vertical” axes). The maximization of these four properties at criticality optimizes computational fitness. Wide swaths of the computational fitness landscape are non-viable valleys, unsuitable for the biological computations required for effective behavior. A growing body of evidence shows that diverse tuning mechanisms (homeostasis (pink arrow), sleep (white arrow), development, and more) push the brain towards peaks in the landscape (cyan arrow), towards criticality, while brain disorders (green arrow) and sleep deprivation (white arrow) push the brain away from criticality.

Here, we contend that criticality is a unifying computational principle central to brain function and a key end-point of neuronal homeostatic control. In the next section, we lay out the rationale for our argument and detail the computationally advantageous properties of neuronal population dynamics at criticality. We also carefully consider supporting experimental evidence. After that, we describe eight testable predictions implicated by the criticality hypothesis, and systematically review two decades of experimental evidence that supports these predictions (a downloadable annotated bibliography for all 320 papers is provided in Supplementary Material ). Finally, we perform a meta analysis of prior work, reconciling studies that were long thought to contradict the criticality hypothesis.

## Criticality as set-point

Why is criticality well-suited to computation? Taken together, four fundamental properties of criticality constitute a basis for general, flexible computation: scale-invariance, marginal stability, tunability, and a generative capacity ( Fig. 1 ).

### Scale-invariance.

Scale-invariant population dynamics exhibit meaningful structure on all spatial and temporal scales. This broad repertoire of scales is statistically organized like a fractal—if one zooms in or out, the basic character of population activity is self-similar ( Fig. 2 ). Scale-invariance confers coordination among neurons not only at the small scales of milliseconds and microcircuits, but also at large scales spanning minutes and brain regions, and all scales in between these extremes. Importantly, no particular scale dominates; thus the term ‘scale-free’ is synonymous with scale-invariant. By contrast, consider a system defined by a particular scale. Zoom in or or out, and the signal will become noise. In this case, information is only embedded in a specific window of time and only across a limited spatial range. Scale-invariance strikes a balance between integration, which requires large scale coordination, and segregation, which requires the opposite.

#### Figure 2. Scale-invariance/self-similarity in both time and space.

Scale-invariance—the tendency to exhibit the same properties at both small and large scales—is a defining feature of criticality. Scale-invariance can manifest in temporal or spatial patterns, or both. (A) Neural time series generated by an idealized model (see Methods ) precisely at criticality. Note that at all time scales, from seconds to hours, the data are identical (statistically speaking)—information is embedded at all scales. This is indicated by the adjacent orange line. Each step of “zooming out” to larger time scales is referred to as coarse-graining (indicated by colors). Cyan lines indicate where the small scale data is located in the larger scale data. (B) A model tuned to a near-critical point shows scale-invariance across a broad, but ultimately finite, range of scales. Such near-critical dynamics retain many of the computational benefits of criticality while remaining grounded in reality. (C) The same principle can apply to neural activity considered in the spatial domain. Spatial patterns at criticality (C) show coordinated clusters at all scales (illustrated using the classical Ising model, Methods). Cyan boxes show area expanded in the panel below. (D) Moving away from criticality, the system generates meaningful structure across a wide, but not infinite, range of scales. Multi-scale organization, in both time and space, allows information to be encoded, stored, and processed across the range of scales relevant for behavior and cognition. This accounts for the fact that millisecond scale single-neuron recordings and multi-second BOLD data each provide insight into brain function, for example.

The multiscale coordination conferred by scale-invariance underlies previous observations of maximized information transmission in diverse neural systems near criticality: in vitro 17 , ex vivo turtles 18 , and awake mice 19 . Scale-invariance also maximizes the repertoire of spatial patterns of activity, sometimes referred to as information capacity or entropy 17 , 19 , 20 . In the time domain, scale-invariance entails a large repertoire of timescales (or, equivalently, frequencies), which manifest in measurements as 1/f power spectra 21 – 24 and power-law fluctuation functions 25 – 27 . Intuitively, a large repertoire of spatial and temporal patterns is required for a large representational capacity. Simply put, in a scale-free system, all patterns are available. Without a large representational capacity, complex computations are unlikely.

Over its 20 year history, the investigation of criticality in neural systems has been messy; it can be difficult to pinpoint a concise definition. Scale-invariance is a defining feature of criticality ( Fig. 2 ); the 1982 Nobel prize in physics was awarded for the fundamental understanding of scale-invariance at criticality 28 – 30 . More precisely, there are two necessary and sufficient conditions that constitute the general definition of criticality in neural systems : 1) scale-invariant population dynamics, and 2) existence near a boundary in parameter space (as discussed in the thought experiment above). Under this general umbrella definition, there are multiple varieties of criticality, for instance, edge-of-chaos 31 , 32 versus avalanche criticality 5 , 33 , 34 . We emphasize that our arguments about criticality as a computational set-point for the brain are general, applying well for nearly all types of criticality. Nonetheless, practical tests of the hypothesis require an understanding of the different types of criticality. To this end, we provide a taxonomy of types of criticality and the variety of quantitative methods for assessing each of them in Fig. S1 . However, these specifics are not necessary for a thorough discussion of criticality as a unifying theory of brain function.

Scale-invariance is the key feature extracted from experimental data to support the criticality hypothesis. It is difficult to experimentally assess the second defining criterion—whether a system is close to a boundary in parameter space. This would require altering parameters substantially and measuring changes in dynamics, which is difficult considering that large deviations from this boundary should entail severe brain dysfunction and may be resisted by homeostatic mechanisms. In contrast, the two seminal and still-common approaches for seeking experimental evidence for criticality - neuronal avalanche analysis and long range temporal correlations (LRTC) - are both aimed at assessing scale-invariance 25 , 33 . Newer approaches based on the crackling noise scaling relation 5 , 35 – 37 and how spatial and temporal correlations scale with field-of-view size 38 – 40 also relate directly to scale-invariance, some even directly employing the renormalization group theory that earned the physics Nobel 41 – 43 . Thus, scale-invariance is important not only in terms of computational properties of criticality, but also for the fundamental definition and empirical assessment of criticality. We provide an overview and taxonomy of empirical approaches for studying criticality in Fig. S1 .

In the time domain, scale-invariance implies that population activity has a multi-timescale memory, with past influences persisting over milliseconds, seconds, minutes, and beyond. These multiscale temporal correlations make information about prior experiences available to current computations. Most associative learning—for example associating a reward with an earlier action—could not occur without such a broad repertoire of timescales. Far from criticality, correlations between current and past activity decay rapidly—the brain quickly “forgets” its prior state. In contrast, precisely at criticality, correlations would be infinite. Realistically, in a brain that is near -critical 44 , 45 , correlations decay gradually. The slow decay of correlations near criticality allows meaningful relationships to persist across longer timescales, enabling phenomena like working memory and complex temporal integration.

What are the limits of scale-invariance? Obviously, zoomed in to the molecular scale or out to the size of the entire brain, scale-invariance is meaningless. In other words, patterns cannot grow larger than the size of the brain. Similarly, temporal patterns cannot be shorter than a spike, nor longer than a lifetime. However, within these outer limits, proximity to criticality determines the range of scale-invariance ( Fig. 2 ) 34 , 42 , 46 . It is important to note that pushing a system slightly away from criticality does not extinguish scale-invariance. Rather, the range of invariant scales is reduced as a system gradually deviates from criticality 34 , 42 , 46 . Thus, if the cortex is in a slightly subcritical state, as some have suggested 32 , 45 , 47 , it will still have a large range of spatiotemporal scales that are self-similar. This means that the computational advantages associated with scale-invariance are not fragile; they are generally beneficial nearby criticality.

### Marginal stability.

While lack of stability - e.g. runaway gain - clearly must be avoided, excessive stability is equally disruptive to computation. Criticality exists at the edge of instability, with neutral, unbiased population dynamics that neither grow nor decay, on average. This concept is directly analogous to a comparison of fighter jets and commercial airplanes 48 . Fighter jets are engineered to leverage the edge of instability, thus vastly enhancing maneuverability, while commercial aircraft trade gymnastic maneuverability for deep stability. Taking the analogy one step further, marginally stable jets require computerized control systems to avoid the nearby instability, akin to active homeostatic regulation in neural systems 49 . Marginal stability endows neural systems with exquisite sensitivity to inputs and controls, a property called susceptibility. Almost by definition, learning is maximized in systems with high susceptibility 50 —a network must be responsive to complex inputs in order to drive associative plasticity between relevant neurons. As a function of marginal stability and susceptibility, neural systems are maximally controllable at criticality 51 . Marginal stability underlies experimental observations of maximized dynamic range and discrimination in sensory neural systems at criticality 18 , 52 , 53 , and, thus, is likely to benefit computations that rely on sensory information. Several data analytic methods for assessing criticality are designed to quantify stability, like the branching parameter 33 , the branching function 54 , 55 , Wilting’s m 56 , and best fit autoregressive models 42 , 57 – 59 . However, it is important to recognize that while stability-based measures offer some support for the criticality hypothesis, they are insufficient on their own. Observations of scale-invariance constitute stronger evidence (For a comparative summary of methods used to support the criticality hypothesis, see Fig. S1 ).

### Tunability.

While marginal stability confers sensitivity to input from external sources (e.g. sensory signals), tunability entails sensitivity to internal parameters (the knobs in the thought experiment above). Enhanced tunability is a direct consequence of the fact that criticality lies at a regime boundary in parameter space, where a slight change of parameters can drive a dramatic change in dynamics. Typically, a critical boundary divides two regions with dramatically different degrees of coordination - synchronized oscillations versus a desynchronized state, for example. For systems at such a boundary, slight tuning of parameters can cause substantial changes in the coordination of population dynamics, all the while remaining close to criticality. Tunability is required for configuring new computations (i.e. learning) or flexibly adjusting the degree of neural coordination to suit changing computational demands (e.g. state-dependent computational tradeoffs 18 , 60 , 61 . Moreover, when the system strays too far from the set-point, tunability facilitates efficient homeostatic recovery back to the set-point, steering away from computational collapse.

### Generative capacity.

Finally, the fourth computationally important property is a capacity for generating complex patterns of activity, independent of external sources of input. At criticality, the balance of internally-generated versus externally-imposed dynamics tips toward the former. Intrinsic, recurrent activity is dominant compared to stimulus-driven responses, which is in line with many experiments 62 – 65 . Such internally generated population dynamics is the source of self-initiated, voluntary, unconstrained behavior and, by definition, internal cognitive processes. Some behaviors are, of course, reflexive or direct responses to external sensory signals, but the majority of behaviors as well as internal cognitive processes are intrinsically generated. To the extent that such intrinsic computations require complex, tunable, marginally stable, multiscale integration, they benefit from - if not presuppose - criticality.

In real brains, these four fundamental elements of computation are dynamical properties of neural circuits. Each element has mathematically analogous counterparts in structural properties of artificial networks, for which dynamics are irrelevant. Indeed, the original investigation and understanding of criticality comes from non-living systems in which spatial structure is all that matters (the Ising model in Fig. 2C for example). In this case, network-level structural scale-invariance is more relevant than temporal scale-invariance. Artificial neural networks that support artificial intelligence are optimized by balanced connectivity that leads neither to signal decay nor explosion as information is exchanged across layers. In other words, effective artificial networks exhibit scale-invariance and marginal stability 66 – 68 . Whether biological or artificial, it is only at this point that large, complex systems can generate patterns and dynamics across all scales and durations. Such a point allows rich, adaptive functionalities necessary for varied computational strategies 69 , 70 . Additionally, scale-free network structure offers robustness against random failures 71 and the ability to evolve functionality over time 72 , 73 .

The computational properties of criticality highlighted here contrast sharply with those needed for highly specified computations designed for singular purposes. Examples include the Watt centrifugal governor, which controls steam engines 74 , the crustacean somatogastric ganglion that drives chewing in gastric mills 75 , and the drosophila ellipsoid body ring attractor for representing head direction 76 . While these systems excel in their specific purposes—regulating flywheels, managing gastric rhythms, and navigating space–they cannot be repurposed. They lack the capacity to adapt, learn, or handle complex computational tasks beyond their narrow design parameters. For many animals, computational needs are often unexpected, unique, and too numerous to rely on precisely preprogrammed solutions.

Summarizing the last two sections, the existence of criticality in neural systems follows directly from two axioms. Axiom 1: flexible, reconfigurable computation is a necessary target for evolution, development, and homeostatic control. Axiom 2: criticality provides all the ingredients necessary for flexible, reconfigurable computation.

## Testable Predictions of the Criticality Hypothesis

The criticality hypothesis generates testable predictions across various domains of neuroscience. Here, we outline eight key predictions and present corresponding evidence that has emerged over the past two decades.

### Prediction 1: Criticality is a universal feature of healthy brain dynamics across species.

If criticality is an optimal computational regime, it is reasonable to hypothesize that it should be the end point of selective evolutionary pressures for any species with a nervous system capable of learning and producing complex behavior. In other words, a priori , we can predict that neural activity across the phylogenetic spectrum should exhibit the same mathematical structure.

Evidence for this prediction has accelerated dramatically, from sporadic papers in the early 2000s to 33 published papers in 2024 alone. A total of 320 papers have reported experimental evidence supporting this prediction at the time of writing this review ( Fig. 3 , annotated bibliography in Supp. Mat. ). Signatures of criticality have been observed across a wide variety of species, including humans 25 , 77 – 82 , monkeys 83 – 89 , rats 5 , 37 , 53 , 90 , 91 , mice 32 , 34 , 40 , 42 , 43 , 46 , 92 – 96 , cats 97 – 99 , zebrafish 100 , turtles 18 , 36 , 101 , leeches 102 , and crayfish 103 ( Fig. 4A ). This cross-species consistency strongly supports the universality of criticality as a generalized endpoint for evolutionary pressures.

#### Figure 3. Experimental studies of criticality: timeline and milestones.

(A) Detailed legend to illustrate the organization of panel B. (B) Timeline of all 320 studies reporting experimental evidence for or against criticality up until the end of 2024. Each paper is represented with a circle. Size and vertical position indicate the average yearly citation rate (numerical scale on right). Colors are matched to topic labels. Many studies have focused on how criticality relates to brain function and dysfunction (top of timeline), while others have sought more and stronger evidence for the criticality hypothesis (bottom of timeline). Papers marked with a white star report evidence in direct support of the idea that criticality serves as a computational set-point. Circles with a black edge reported negative evidence, contradicting the hypothesis; a black dashed edge indicates a mix of positive and negative evidence. The two early papers with inset dates (white text) represent Linkenkaer-Hansen et al (2001) 25 and Beggs & Plenz (2003) 33 . Along the x axis, the width of each year indicates the number of papers published. To look up a specific paper, we refer the reader to a complete downloadable annotated bibliography with the same color code and additional details for each paper in Supplementary Materials .

#### Figure 4. Species, measurement tools, data analytic approaches, and relevance to disease.

(A) The criticality hypothesis has been studied in diverse species and experimental preparations. This supports the prediction that criticality is a computational solution that generalizes across the phylogenetic tree. (B) A defining signature of criticality is that population dynamics are scale-invariant. Thus, it is expected that critical brain dynamics should be observable across all scales of measurements. This prediction is borne out; reports of scale-invariance arise from most available measurement modalities. (C) A wide variety of data analytic approaches have been used to assess evidence for criticality. (D) If criticality is the substrate of computation, it stands to reason that deviations from criticality should be observed in brain disorders with compromised function. This prediction is supported across nine brain disorders, so far. Parenthetical number indicates the number of reports in the literature. Details about the specific papers that contribute to each category in this figure can be found in the annotated bibliography in Supp. Mat.

### Prediction 2: Signatures of criticality should be detectable across multiple spatial and temporal scales of brain activity.

As discussed above, a defining feature of a neural system at criticality is scale-invariant population dynamics. Scale-invariance implies that diverse experimental measurement tools, defined by different levels of resolution and fields of view, should each provide a meaningful window onto population dynamics. In other words, there is explanatory power at every scale that brain activity can be measured. As a counter example, consider a brain in which only small-scale dynamics mattered. In this case, large-scale measurements (e.g., EEG or fMRI) would be rendered useless, the relevant details lost to spatial averaging. Empirically, nearly every tool available for measuring brain activity offers insight into function, on timescales from milliseconds to hours, and on length scales from microns to the whole-brain. And more specifically for the criticality hypothesis, nearly every tool has been used to reveal evidence for criticality, including whole cell patch clamp 101 , 104 , 2-photon calcium imaging 40 , 46 , 93 , 95 , 96 , 105 , voltage imaging 19 , 88 , 92 , functional magnetic resonance imaging (fMRI) 80 , 81 , 100 , MEG 25 , 82 , 106 , electrophysiological recording of spikes 5 , 34 , 37 , 91 , 94 , 97 , 98 , local field potential (LFP) 33 , 52 , 83 , 90 , 107 , electrocorticography (ECOG) 57 , 58 , 108 , 109 , and EEG 25 , 110 – 112 ( Fig. 4B ). A complete annotated bibliography specifying which studies employed which measurement modalities is provided in Supplementary Materials . Tools that probe a broad range of spatial scales can provide strong evidence for spatial scale-invariance 19 , 41 , 43 , 92 , 113 . Likewise, tools with good time resolution and long recording durations provide evidence for temporal scale-invariance 25 , 34 , 42 , 114 , 115 . Further, the evidence for criticality across systems and scales is generated by a diversity of analytical tools, the most common of which centers on avalanches (bursts of activity that spread through a network), but which include many alternative methods ( Fig. 4C ). This broad base of evidence for criticality may give the wrong impression that the data analysis needed to reveal signatures of criticality is trivial. This is not so; in the next section we highlight an important and avoidable pitfall that resulted in apparently negative evidence for criticality in many early studies. A taxonomy of different types of criticality and data analytic methods is provided in Fig. S1 . The existence of evidence for criticality across these diverse measurement modalities is remarkable and suggests that brain function is not a feature of any one scale—a fundamental property that defines systems at criticality.

### Prediction 3: Critical dynamics are an endpoint of homeostatic plasticity; computational stability in the face of perturbation.

Maintaining an operating regime near criticality requires tuning. Direct observations of such tuning are among the most challenging experiments to perform, requiring controlled perturbations away from criticality and measurements that can track a possible return to criticality. Two studies have met this challenge to date. First, on fast timescales, the onset of an intense visual stimulus was shown to briefly disrupt critical dynamics in turtle visual cortex. Criticality was rapidly restored by fast adaptation within about one second 36 . Crucially, criticality was recovered despite on-going visual stimulation. In other words, the cortex quickly reestablished criticality in the new context of stimulation. Of direct relevance to a computational optimum, the fast adaptation towards criticality improved stimulus discrimination 18 . A more dramatic demonstration of criticality as an end-point of homeostatic plasticity was reported in 2019 5 . The authors used monocular deprivation, an established homeostatic challenge 3 , 10 , 116 , 117 to drive a large deviation from criticality in rat V1. After ~ 24 h, homeostatic mechanisms precisely restored critical dynamics despite ongoing sensory deprivation. Indirect evidence includes the demonstration that signatures of criticality remained stable over many days in non human primates 89 . In complementary work, critical dynamics persisted following pharmacological perturbation, despite substantial rearrangement of correlations among neurons 118 .

#### Figure 5. Prior controversy is explained by temporal coarse-graining: meta-analysis.

(A,B) Illustration of the process by which avalanches are extracted from neural recordings. (A,left) Event times (e.g., spikes) are binned and counted (Σ). The bin width (duration) is Δ T . Top raster illustrates a relatively large Δ T , while the bottom displays the same data but with a small Δ T . (Right) The impact of small Δ T is clear when examining population activity (data from 34 ). Summed population activity with large Δ T (≈ 15× mean ( ISI )) (top), and small Δ T (≤ mean ( ISI )) (bottom). The larger Δ T captures coordinated fluctuations in population activity, while the smaller Δ T reduces all activity to (mostly) single spikes and silent bins, reflecting random Poisson statistics. B The end result of selecting a Δ T too close to the average interspike interval is the inability to detect large events in population activity. With a small Δ T , the avalanche probability distribution is biased towards small events and produces a limited power law (scale-invariant) range. C) Avalanche size distributions were extracted from 73 original reports using WebPlotDigitizer (WPD) (left). (Top) Example distributions from a paper employing Δ T = 470 ms, and (bottom) another employing average interspike interval (~ 10 ms in this case). For each extracted distribution (right) we calculated the longest linear fit line (red) within an estimated range of error (gray), thus estimating the range of scales over which the distribution exhibits scale-invariance (red). This scale-invariant range is quantified by the number of decades spanned (blue) by the fit line. By definition, large scale-invariant range is expected at criticality. (D) 140 individual experiments extracted from 73 manuscripts are plotted as a function of their estimated scale-invariant range and the time window used for binning activity (i.e., the temporal coarse graining, Δ T ). Note the lack of a clear relationship between Δ T and the power-law range. (E) The subset of B that comprises single neuron resolution experiments in awake animals. The gray band summarizes 19 recordings in which scale-invariant range was calculated and reported in the original report 34 . Note the clear relationship between Δ T and evidence for criticality. (F) The subset of B that comprises lower-resolution, collective electrophysiological signals recorded in awake animals (EEG, LFP, ECOG, MEG) is shown in pink. (G) The subset of B that comprises in vitro spike recordings is shown in gold.

### Prediction 4: Critical dynamics are a neurodevelopmental endpoint.

Successful brain development is ultimately defined by the capacity to generate and/or maintain complex dynamics—an anatomically normal brain with abnormal dynamics is highly problematic, while the inverse is not necessarily true. Thus, across individuals and species, criticality is consistent with a unifying, organizing mathematical principle of successful development. However, criticality is not inevitable. Recall that the vast majority of parameter combinations fail to achieve criticality 5 . This implies that, absent pathology, developmental programs actively steer brains to a critical point.

While direct experimental evaluation of this hypothesis is lacking, related insights are valuable. Substantial evidence indicates that early development of the intact brain brings about a major change in population-level coordination, shifting from a highly synchronous towards a more desynchronized state 119 . Such developmental events are likely to drive substantial changes in proximity to criticality, but this remains largely untested in intact animals. In vitro studies demonstrate that developmental maturation of neural circuits may converge towards critical dynamics as the network becomes competent 120 – 123 , but sometimes overshoot 122 . This endpoint, albeit in vitro, is consistent with theoretical descriptions of a computational optimum: neuronal cultures that “learned” to play the video game Pong were better performers when closer to criticality 124 .

### Prediction 5: Prolonged deviation from criticality should be associated with dysfunction or disease.

Effective neuronal function requires homeostatic maintenance to prevent destabilization 1 , 125 , 126 . Homeostatic mechanisms are sufficient to counteract the early cellular and molecular changes of many neurological diseases—at this point, function is often normal despite underlying cellular and molecular damage. For example, ~ 70% of phrenic motor neurons must die before there is a respiratory phenotype in a rodent model of ALS 127 , and in Parkinson’s Disease, significant dopaminergic cell death occurs prior to symptom onset 128 . Considered through this lens, the disruption of function central to any neurological disease is defined by the point at which homeostatic mechanisms are no longer capable of maintaining functionally-relevant set-points.

Intuitively, if 1) criticality is a broadly optimal regime that maximizes phenomena including consciousness 112 , 129 , 130 and learning of complex tasks 67 , 124 , 131 , 132 , and 2) evidence suggests that criticality is a homeostatic set-point, then mechanistically diverse causes of diminished brain functionality should be linked by compromised criticality 133 . Concretely, the degree of deviation from criticality should relate to the degree of deficit, whether considering developmental or degenerative disease.

Studies of dynamics in brain disease and disorder support this prediction ( Fig. 4D ). In epilepsy, the most extensively studied disorder (24 reports), network dynamics deviate toward supercriticality during seizures, typified by excessive correlations and stereotyped large-scale events 134 – 137 . Schizophrenia (11 reports) is characterized by subcritical dynamics, with reduced long-range temporal correlations and disrupted avalanche patterns 133 . Similarly, in both Alzheimer’s disease (4 reports) and autism spectrum disorders (7 reports), studies consistently show diminished signatures of criticality, including reduced power-law scaling of avalanches and aberrant long-range temporal correlations 94 , 138 . Depression (8 reports) shows reduced long-range temporal correlations 139 . If criticality is central to pathophysiology rather than an epiphenomenon, it will be important to rigorously evaluate whether successful therapeutic interventions correlate with restoration of critical dynamics.

### Prediction 6: Experimental manipulations that drive a network far from criticality should disrupt relevant function.

If criticality is an essential feature underpinning normal cognition, then experimental perturbation of criticality should disrupt function. Conceptually, this prediction can be tested through any number of interventions, including pharmacological, optogenetic, chemogenetic, transcranial magnetic stimulation (TMS) or direct current stimulation (tDCS), and sensory manipulations.

Experiments that both disrupt criticality and measure function in awake animals have yet to be completed. However, there is noteworthy adjacent evidence. Early phases of monocular deprivation eliminate criticality and disrupt visual responses 5 . Shortly thereafter, criticality is homeostatically restored in parallel with partial functional recovery 5 , 140 , 141 . Pharmacologically imposed deviations from criticality in anesthetized rat whisker barrel cortex are correlated with reductions in sensory dynamic range 53 . Pharmacological alteration of excitation/inhibition balance in in vitro cortical slice cultures undermines criticality and attenuates general features of complex computation, including dynamic range, information transmission, and information storage 17 , 52 . Anesthesia also causes deviations from criticality 19 , 37 , 92 , 93 , 99 , although the degree and nature of the deviation depends on the type of anesthetic 130 , 142 . For some anesthetics, awakening from an anesthetized state coincides with the reemergence of signatures of criticality 92 , 93 and attendant increases in information transmission 19 . Ex vivo experiments in turtles reveal that intense visual stimulation can drive visual cortex away from criticality which impairs visual discrimination 18 , 36 .

All of this evidence is indirect. Experimental perturbation of criticality matched to precise assessment of behavior/cognition has the potential to be a milestone in understanding the basics of biological computation.

### Prediction 7: Critical neural systems are tunable and marginally stable.

By virtue of being at a phase transition, critical systems exhibit a high degree of tunability. Small changes in parameters, such as small shifts in inhibition or synaptic weight, will powerfully alter characteristics of the system’s activity. As a result, a system near criticality can traverse a variegated range of dynamics and states. In contrast, a system far from a phase transition requires dramatic parameter adjustments to shift states. Evidence for marginal stability and tunability around a critical point should manifest as:

1) Task-dependent shifts: During tasks defined by focused attention, precise sensory processing, or highly repetitive behavior (i.e., states requiring relatively few dominant time scales), networks should transiently shift away from criticality towards a state with a smaller repertoire of scales. Some evidence of deviation from criticality in the human brain during focused task execution has been reported 143 . Conversely, during open-ended, non-stereotyped tasks requiring creativity or the broad integration of information (external as well as internal), dynamics should move closer to a critical point. In line with this prediction, enhanced fluid intelligence is correlated with signatures of criticality in humans 144 , 145 .

2) Neuromodulation-induced changes: Neuromodulators such as dopamine, norepinephrine, and acetylcholine, which drive alterations in behavior and global brain states should modulate the proximity to criticality 146 , 147 .

3) States of reduced responsiveness: States defined by reduced responsiveness are, syllogistically, examples of excessive stability. Put simply, during a state such as unconsciousness or anesthesia, it takes dramatic influence to alter the behavior of the system. This contrasts a marginally stable system near a phase transition. As a result, if normal cognition requires criticality, unconsciousness and anesthesia (particularly those without flexible internal dynamics—see below) should be distinctly non-critical 19 , 41 , 58 , 92 , 93 , 113 , 130 , 142 but see 53 , 90 , 97 – 99 , 130 , 142 , 148 .

Sleep is an interesting example of reduced responsiveness: sleep is readily reversible, and exhibits multiple substates, such as REM and NREM sleep, which can exist on a variety of spatiotemporal scales 149 – 151 . Criticality during sleep is an area of active study. Some studies suggest that sleep is closer to criticality than wake 99 , 111 while others indicate the opposite 42 , 115 . However, multiple independent groups demonstrate that the effect of sleep may be to move the brain closer to criticality 42 , 91 , 114 , 115 . This is perhaps intuitive. Experience-dependent associative plasticity during waking is a synapse-level phenomenon that comes at the cost of network-level tuning. In other words, Hebbian changes are local and should, cumulatively, be expected to disrupt critical topology 5 . Sleep is universally restorative, both cognitively, and, according to mounting evidence, of a principle of complex computation 42 , 91 , 114 , 115 . From this perspective, sleep and homeostasis should point to the same unifying rule; both should maintain and restore criticality.

### Prediction 8: Free behavior should be scale-invariant.

Behavior arises from the collective activity of neurons in the brain. At criticality, the brain intrinsically generates scale-invariant dynamics. Thus, it stands to reason that the brain’s output—namely, behavior—might inherit some degree of scale-invariance. Specifically, when unconstrained by repetitive tasks, spontaneous behavior might be expected to reflect the scale-invariance of underlying population dynamics. If correct, organismic actions should reveal fractal patterns in the temporal structure of behavioral sequences, from micro-movements to long and more complicated motor sequences. In line with this prediction, mice 152 , 153 and flies 154 moving freely in an empty arena exhibit scale-invariant movement fluctuations over many orders of magnitude, from small twitches to extended bouts of locomotion. Larger scale foraging behavior in wild animals is also often scale-invariant 155 – 159 .

The most direct supporting evidence includes recent work linking scale-invariant neural dynamics to scale-invariant body movements in behaving animals 34 , 46 . This is not purely descriptive—a potential computational benefit of scale-invariant behavior is predicted by some theories of optimal foraging 156 , 160 , 161 ; when resources are distributed randomly, a scale-invariant search path (i.e. Levy flight) can maximize search efficiency. Less direct but intriguing evidence suggests that internal, cognitive search may also be underpinned by scale-invariant dynamics 162 , 163 . Similarly, the fidelity of human sensory perception appears to be governed by scale-invariance that tracks ongoing brain dynamics 78 .

## Reconciling past controversies

The first experimental evidence of criticality in the brain was based on collective neural signals, such as EEG and MEG in humans 25 , 77 , 164 , and LFP in other animals as well as in vitro preparations 33 , 83 , 90 . Summarily, evidence generally comprised observations that fluctuations in neural activity followed power laws. In simple terms, small fluctuations are common while larger fluctuations become systematically rarer in a mathematically precise way, with no characteristic scale dominating the dynamics. The end result is that, across a long enough interval, fluctuations of all sizes will be observed.

A natural follow-up question was to ask whether recordings with single-neuron resolution would reveal similar evidence for criticality. After all, spikes are the unit of information exchange in the brain and collective signals like LFP are ultimately epiphenomenal, offering a coarse-grained, aggregate view of the membrane voltage of many neurons. The first answer to this question, based on spikes from 22 neurons in the parietal cortex of an awake cat, was “no” 165 . In this work and many studies since, neuronal avalanche analysis was used to test for criticality. As illustrated in Fig. 5A , neuronal avalanche analysis entails first binning spikes to create a spike count time series. Then, avalanches are defined as periods when the spike count exceeds a threshold. When the probability density distribution of avalanche size (i.e., a plot of size versus probability) follows a power-law, avalanches are scale-invariant (e.g, Fig. 5B green). This is evidence for criticality. Thus, the negative evidence from 22 neurons in a cat took the form of an avalanche distribution that did not follow a power-law. This initial negative report was soon followed by three more based on spike activity in awake animals 84 , 166 , 167 . These studies suggested that spike avalanche distributions—the statistical relationship between avalanche size and probability of observation—were much closer to exponential in form. Summarily, an exponential distribution is the mathematical signature of neurons firing very nearly independently of each other, which is inconsistent with criticality.

This initial batch of spike-based reports tarred the criticality hypothesis with a reputation for controversy and messy results. Nonetheless, in parallel with the development of tools necessary for more advanced recordings—higher neuron yields, cleaner signals, and much longer observations–there has been an explosion of research on the hypothesis. Experiments with single neuron resolution in awake animals between ~ 2013 and 2024 reported some of the strongest evidence yet for the criticality hypothesis ( Fig. 3 ). Importantly, a careful comparison of first-decade negative reports versus second-decade positive reports reveals a simple explanation for the divergent conclusions. The key difference lies in the initial step of avalanche analysis, when spike times are temporally coarse-grained to create a spike count time series ( Fig. 5A ). The early studies chose a small window for coarse-graining, while the later studies used larger time bins. This difference turned out to be vital. As shown below and described in recent work 34 , insufficient temporal coarse-graining precludes the possibility of observing signatures of criticality despite underlying scale-invariant structure. This methodological difference thus has the potential to reconcile early negative reports with more recent positive reports.

We sought to test this possibility directly. To demonstrate the importance of temporal coarse-graining quantitatively, we performed a meta-analysis of 46 avalanche distributions from recordings in awake animals with single neuron resolution (19 papers utilizing either electrophysiology or 2-photon imaging). In addition, we also analyzed an additional 97 avalanche distributions (54 more papers) obtained using other measurement modalities (including LFP, EEG, MEG, fMRI, and voltage imaging) and non-awake conditions (asleep, anesthetized, in vitro). This set of 140 avalanche distributions from 73 papers was comprehensive, to our knowledge, with the exception of a few cases that failed to meet our inclusion criteria (see Methods ).

For each avalanche distribution, we first identified the reported time scale (Δ T ) used for temporal coarse-graining. Next, we cut the image of the avalanche distribution out of the original publication and analyzed it using WebPlotDigitizer v4.6 and custom code ( Fig. 5C , Methods ), allowing us to extract the precise shape of the avalanche distribution. Note that, while this is not the best practice for fitting power-laws, it was empirically effective and circumvented the unavailability of the original data. We benchmarked this approach against two papers in which the underlying scale-invariant range was reported and obtained with statistically rigorous methods 37 , 46 . Finally, we compared all 140 distribution from 73 studies, plotting scale-invariant range versus Δ T ( Fig. 5D ).

When all 140 cases were considered together, the results appear highly inconsistent; Δ T is weakly correlated (Spearman’s ρ =0.25) with scale-invariant range ( Fig. 5D ). However, when considering only the 46 cases from awake animals and recordings with single-neuron resolution, a strong correlation ( ρ =0.89) between Δ T and scale-invariant range is revealed ( Fig. 5E ). Large scale-invariant range (> 2 decades) was observed exclusively in studies with Δ T ≳ 10 msec. Studies using Δ T < 10 msec failed to capture fluctuations in activity spanning more than 1.5 decades of scale-invariant range. As discussed above, such a small range of scale-invariance (< 1.5 decades) would normally be considered as weak evidence for criticality (e.g. bottom example in Fig. 5C ). Two prior studies based on spikes systematically compared avalanche size distributions over a wide range of Δ T 34 , 44 . Both of these studies agreed that scale-invariant range increases with Δ T . The summarized results of Fontenele (2024) are represented by the shaded area in Fig. 5E – G . A recent study based on two-photon imaging also considered the importance of temporal coarse-graining, but was limited to relatively long time scales (> 30 msec) 95 . This work suggested that, coarse-grained to very long time scales (~ 0.5 s), avalanches exhibit parabolic shapes. In other words, the number of spikes per bin rises and falls parabolically throughout the course of an individual avalanche, regardless of its size or duration. This is another predicted signature of criticality.

Why is there a lower bound on Δ T , below which scale-invariance is obscured in spike data? The answer to this comes from two key facts. First, near criticality, system dynamics must exhibit prominent, multi time-scale fluctuations, as discussed above and illustrated in Fig. 2A . Second, avalanche analysis of spikes is blind to such multi-scale fluctuations if Δ T is too small. In the extreme, each bin will simply contain a 0 or a 1, resulting a avalanches that are all of size 1 ( Fig. 5A , bottom). Put another way, because neuronal spiking is a point process (i.e., spikes are discrete times, not continuous measures), capturing slow dynamics requires a Δ T in which the observation of multiple spikes is likely ( Fig. 5A , top). As a simple example, consider a neuron whose average rate is 1 Hz . Slow changes in this rate would be invisible to avalanche analyses if spikes were binned with Δ T of 10 ms.

Why else should we trust the results with large Δ T more than those using small Δ T ? Rationally, tens to ~ 100 msec is the lower bound intrinsic timescale of information transmission across networks of neurons 168 . In other words, a window of one nanosecond would be unlikely to reveal meaningful temporal structure in the brain. However, the strongest answer comes from ground truth computational models in which criticality is fully understood. These models demonstrate that setting Δ T below a lower limit precludes observation of scale-invariance 34 , 98 , due to the practical limits of tracking slow changes with point process data. Moreover, as illustrated in Fig. 2 , near criticality, we should expect that coarse-graining over a wide range of time scales preserves the character of fluctuations due to scale-invariance.

In contrast to studies with single neuron resolution, scale-invariant range was not significantly correlated with Δ T when avalanches were based on collective electrophysiological signals recorded in awake animals (LFP, EEG, MEG, and ECOG) ( Fig. 5F ). Spike measurements in vitro, interestingly, have the opposite trend as that found in awake animals, with larger power-law range associated with smaller Δ T ( rho =−0.56, Fig. 5G ). We speculate that this may be a result of the patterns of activity characteristic of neuronal cultures, which are often marked by silence interleaved by bursts 169 . Finally, the geometry of recording arrays may provide additional insight into why small temporal bins are not effective in many preparations. In vitro recordings on planar arrays typically capture many nearby neurons with high probability of monosynaptic connections (40–70% 170 , 171 ), potentially allowing detection of avalanche patterns at shorter timescales. In contrast, in vivo recordings sample neurons with sparse connectivity(~10% 172 , 173 ), often spread across larger spatial distances—for instance, along silicon shanks or across wire bundles separated by hundreds of microns—which would require a longer minimum time bin to accurately capture polysynaptic activity propagation. This aligns with the observation that in vitro preparations tend to reveal scale-invariance at shorter timescales compared to in vivo recordings.

## Exciting frontiers and open questions

The meta-analysis presented here ( Fig. 5 ) suggests a reconciliation of recent strong evidence for criticality in awake animals with the earlier, seemingly negative reports. In addition, our results reveal important differences between preparations and recording methodologies. We contend that a wide range of studies, including the early negative reports, are either consistent or neutral in their indication that the awake brain operates near criticality. Alongside a measured understanding of analytical methods, the eight predictions laid out here present a clear path forward for testing the role of criticality as a fundamental principle of biological computation.

Our conclusion that criticality is a unifying set-point in neurobiology can be derived from first principles. Chiefly, it is widely appreciated that experience shapes the brain. In simple terms, this is analogous to how a sculptor imposes form on rock. In neuroscience, psychology, and human performance, the status quo is focused on what happens after chisel touches rock—how well did a brain learn? how quickly? by way of which neurons? This largely overlooks a crucial question: what state is present at the beginning of any learning? How does the matrix of the stone constrain its future form? This question is crucial in machine learning; without proper initialization, learning does not occur 67 , 131 , 132 . While we take for granted that the brain is capable of learning—even respiratory circuits and central pattern generators are adaptable 174 , 175 —the brain’s state before learning begins causally determines the efficacy, depth, and robustness of learning, if it can occur at all.

If an organism doesn’t know what it will need to learn, it is axiomatic that evolution should prefer an open-ended ready state that maximizes the likelihood of success as broadly as possible. Apropos this condition, criticality optimizes a system’s capacity to learn an unforeseen task of unknown complexity 67 , 131 , 132 . From this mathematical feature, we suggest that brain criticality is consistent with 1) an evolutionary end point, 2) a developmental end point, 3) a homeostatic end point, and 4) the locus of impact of any pathology that involves degraded function, such as Alzheimer’s Disease.

Beyond optimizing learning, there is enormous benefit in tuning neuronal population dynamics towards a state where brains are capable of exploring a wide range of activity patterns and can transmit information across many scales 50 , 131 . The principle of economy (Occam’s Razor) points strongly towards criticality as a more plausible explanation of the brain’s power than the alternate: that every function has evolved a specific circuit with its own set of internal rules. However, to whatever extent this hypothesis proves to be true, the parsimony of the model does not imply mechanistic simplicity. Brains are material, and identifying the mathematical rules that govern brain function immediately opens a vast frontier of new questions. By what mechanisms do brains achieve criticality? What cell types, molecules, genes and circuit wiring rules generate such a state? How does a brain compensate for drift and perturbation? Why can’t the brain compensate for disease? The literature considered here is young and still on the fringe; but this is exciting. It reflects that rare scientific moment where foundational questions remain open, paradigms are still being shaped, and transformative discoveries are imminent.

## Resource Availability

### Lead Contact

Requests for further information should be directed to and will be fulfilled by Keith Hengen ( khengen@wustl.edu ) and/or the co-corresponding author, Woodrow Shew ( shew@uark.edu ).

### Materials Availability

This study did not generate new unique reagents or mouse lines.

### Data and Code Availability

- This study re-analyzed previously published data, and as a result did not generate new data.

This study re-analyzed previously published data, and as a result did not generate new data.

- The codes and software used in the study have been deposited at http://dx.doi.org/10.5281/zenodo.15420312

The codes and software used in the study have been deposited at http://dx.doi.org/10.5281/zenodo.15420312

- Any information required to reanalyze the data reported in this paper is available from the lead contact upon request.

Any information required to reanalyze the data reported in this paper is available from the lead contact upon request.

## Star ★ Methods

### Method Details

#### Generation of data for scale-invariance illustration.

To generate the time series in Fig. 2A – B , we employed an order 1 autoregressive model (AR(1)), where the activity x t at time step t is given by

The parameter ϕ controls whether the model is stable ϕ < 1 or unstable ϕ > 1 and ξ t is independent Gaussian white noise with zero mean and unit variance. The model is at criticality when ϕ is set to 1, the boundary between stability and instability; this case is shown in Fig. 2A . For the near-critical case shown in Fig. 2B , we set ϕ = 0.99 . In both cases, the model was run for 18,000,000 time steps and we interpreted one time step as 1 ms to create the time scale bars in Fig. 2A . The entire simulation is shown in the top time series in Figs. 2A and B . The second-from-top time series is the middle third of the top time series. The third-from-top is the middle third of the second-from-top, and so on. A recent paper has developed a complete temporal renormalization group theory for autoregressive models, fully elucidating the nature of criticality in this class of models 42 .

To illustrate self-similarity at different spatial scales (see Fig. 2C , D ) 2D Ising model simulations were performed on a 10,000 × 10,000 square lattice with periodic boundary conditions. The system was initialized with random spin configurations and evolved using a hybrid algorithm combining Wolff cluster updates and Metropolis single-spin updates. At the critical temperature ( T C = 2.27 ), the system was equilibrated for 100,000 steps using a 50/50 mix of Wolff and Metropolis updates to efficiently handle the long-range correlations characteristic of the critical point. For the near-criticality case, the temperature was T = 2.32 (approximately 1.02 × T C ), the algorithm automatically adjusted to use more Metropolis updates (80%) due to the smaller typical cluster sizes above T C . Both simulations were parallelized using OpenMP to utilize multiple CPU cores.

To visualize the spatial structure of the Ising model at different scales, each simulation’s output was visualized at three nested spatial scales: the full 10,000 × 10,000 lattice (top), a 1,000 × 1,000 region (middle) indicated by the cyan box in the top panel, and a 100 × 100 region (bottom) indicated by the cyan box in the middle panel. This multi-scale visualization reveals the characteristic scale-invariance at T C , where the spatial patterns of spin clusters appear statistically similar across all three scales. In contrast, the near-critical simulation shows a clear breakdown of scale invariance, with well-defined spin clusters visible at the 100 × 100 scale but progressively more fragmented patterns at larger scales, ultimately appearing nearly random at the full 10,000 × 10,000 scale due to the finite correlation length above T C .

### Systematic literature search.

Fig. 3 represents all papers reporting experimental evidence for criticality, up to the end of 2024. To generate this list of papers, we performed 5 Pubmed searches and 2 Google Scholar searches.

- 583 articles: (brain OR neur* OR cort*) AND avalanche

583 articles: (brain OR neur* OR cort*) AND avalanche

- 696 articles: (brain OR neur* OR cort*) AND long range temporal correlation

696 articles: (brain OR neur* OR cort*) AND long range temporal correlation

- 1096 articles: (brain OR neur* OR cort*) AND (“scale invariant” OR “scale invariance” OR “scale free”)

1096 articles: (brain OR neur* OR cort*) AND (“scale invariant” OR “scale invariance” OR “scale free”)

- 2492 articles that cited Beggs and Plenz (2003)

2492 articles that cited Beggs and Plenz (2003)

- 1274 articles that cited Linkenkaer-Hansen et al (2001)

1274 articles that cited Linkenkaer-Hansen et al (2001)

The last two were performed on both Pubmed and Google Scholar. In total, these searches resulted in more than 3000 unique articles. We excluded all review articles, studies based solely on computational models, and many irrelevant hits, eventually ending up with a total of 320 articles that reported experimental evidence for criticality. The subset of these articles that reported avalanche size distributions (73 papers) were studied in more detail in the meta-analysis in Fig. 5 .

### Meta-analysis exclusion criteria.

Cases reporting CCDF distributions instead of PDF were excluded, because CCDFs distort the tail of truncated power-law distributions, which precludes good estimates of power-law range. We excluded cases with drugs (other than anesthesia) or disease states, because these conditions are expected to cause deviations from power laws that have nothing to do with ΔT. We excluded one case because it employed a very different definition of avalanches 111 . We excluded cases where it was not possible to distinguish the shape of avalanche distributions due to overlapping lines of the same color or a truncated section of distribution shown. For Fig. 5C , we also excluded cases with fewer than 60 neurons and those not employing logarithmic binning, to ensure fairer comparisons. Finally, we excluded repeat cases that were previously reported.

### Meta-analysis procedure.

A snapshot of each avalanche size distribution was taken from each original report and imported into WebPlotDigitizer (v4.6) 176 . WebPlotDigitizer then extracted quantitative coordinates (calibrated with the original axes) of a set of points along the shape of each distribution. These data were taken to Matlab and resampled so that each distribution was represented by 10 points per decade of avalanche size, logarithmically spaced. Next an estimated range of error (gray bands in Fig. 5A ) for the vertical axis (probability) was defined to be ±0.3 above and below each point. Then a line was fit to the points, trying all possible lower and upper bounds for the horizontal range, and selecting the fit line with the longest horizontal range that meets a goodness-of-fit criterion of 0.99. We defined the goodness-of-fit criterion to be the fraction of the fit line that falls within the range of error. By comparison to benchmark cases that used best-practice statistical methods 34 , 46 , we found that our method tends to slightly underestimate the real scale-invariant range, but was generally within about 10%.

## Quantification and statistical analysis.

To assess the strength and direction of a monotonic relationship between a) evidence for criticality (maximum possible range of scale-invariance) and b) time binning, we employed Spearman’s Rank Correlation (MATLAB). In Spearman’s rank correlation, rho ( ρ ) represents the correlation coefficient that quantifies both the strength and direction of association between two ranked variables. This coefficient ranges from −1 to +1, with a value of +1 indicating a perfect positive correlation where both variables increase together, −1 signifying a perfect negative correlation where one variable increases as the other decreases, and 0 representing no correlation between the variables. The p -value, which accompanies this coefficient, indicates the probability of observing a correlation coefficient at least as extreme as the one calculated, under the assumption that the null hypothesis is true. In this context, the null hypothesis states that there exists no monotonic relationship between the variables being examined. When the p -value falls below the predetermined significance level (here, 0.05), we reject the null hypothesis and conclude that the observed correlation is statistically significant, suggesting that the relationship between the bin size and evidence for criticality is unlikely to have occurred by chance.

## Supplementary Material

Bibliographic table including all 320 papers reporting experimental evidence related to criticality up until the end of 2024. Each point in the time line in Fig. 3 of the main text corresponds to one of these papers. The same bibliographic database is available for download as an Excel Spreadsheet . This spreadsheet includes additional columns that specify paper titles and complete author lists for each paper. In addition, the .bib file for all 320 papers is available for download. The .bib file includes even more information, like Pubmed PMID, abstracts, and more.

This set of papers was compiled using the systematic search methods described in the main text. The first column in the table is a numeric index that is used for the references in Box S1. This numeric index does not correspond to the citation numbers in the main text, nor in the supplementary text on types of criticality. Columns 2–38 indicate the species that were studied in each paper, the experimental measurement modality, analysis methods for each paper, and which papers report evidence related to a particular brain disorder. The information in columns 2–38 were extracted with automated text searches, implemented in Matlab. The titles and abstracts of each paper were searched. The next 3 columns specify information that was used to create the timeline plot ( Fig. 3 ) of the main text, including 1) the color that was used to represent each paper, 2) whether the paper was included in the top or bottom of the timeline plot, and 3) the citation rate that was used to determine the point size and vertical position in the timeline plot. The remaining 3 columns indicate the last name of the paper’s first author, the publication year, and the journal.

## Key resources table.

## Highlights:

- Criticality may be a unifying principle of optimal neural computation

Criticality may be a unifying principle of optimal neural computation

- Criticality is a key endpoint of homeostasis in the brain

Criticality is a key endpoint of homeostasis in the brain

- Deviations from criticality correlate with multiple brain disorders and anesthesia

Deviations from criticality correlate with multiple brain disorders and anesthesia

- Conflicting evidence in criticality can be explained by temporal coarse-graining

Conflicting evidence in criticality can be explained by temporal coarse-graining

## Acknowledgments

This project was supported by a National Institutes of Health (NIH) BRAIN Initiative awards R01NS118442 (K.B.H.) and R01DA060744 (W.L.S), NIH AREA award R15NS135396 (W.L.S.), the Arkansas Biosciences Institute (W.L.S.), and the Incubator for Transdisciplinary Futures, an Arts & Sciences signature initiative at Washington University in St. Louis (K.B.H.).

## Footnotes

Declaration of Interests

The authors declare no competing interests.

Publisher's Disclaimer: This is a PDF file of an unedited manuscript that has been accepted for publication. As a service to our customers we are providing this early version of the manuscript. The manuscript will undergo copyediting, typesetting, and review of the resulting proof before it is published in its final form. Please note that during the production process errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

## References

- [1]. Abbott LF, Nelson SB (2000). “Synaptic plasticity: taming the beast.” Nature Neuroscience
3S11, pp. 1178–1183. DOI: 10.1038/81453. [ DOI ] [ PubMed ] [ Google Scholar ]

- [2]. Paradis S, Sweeney ST, Davis GW (2001). “Homeostatic Control of Presynaptic Release Is Triggered by Postsynaptic Membrane Depolarization.” Neuron
303, pp. 737–749. DOI: 10.1016/s0896-6273(01)00326-9. [ DOI ] [ PubMed ] [ Google Scholar ]

- [3]. Turrigiano GG, Nelson SB (2004). “Homeostatic plasticity in the developing nervous system.” Nature Reviews Neuroscience
52, pp. 97–107. DOI: 10.1038/nrn1327. [ DOI ] [ PubMed ] [ Google Scholar ]

- [4]. Turrigiano GG (2017). “The dialectic of Hebb and homeostasis.” Philosophical Transactions of the Royal Society B: Biological Sciences
3721715, p. 20160258. DOI: 10.1098/rstb.2016.0258. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [5]. Ma Z
et al.  (2019). “Cortical Circuit Dynamics Are Homeostatically Tuned to Criticality In Vivo.” Neuron
1044, 655–664.e4. DOI: 10.1016/j.neuron.2019.08.031. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [6]. Turrigiano GG
et al.  (1998). “Activity-dependent scaling of quantal amplitude in neocortical neurons.” Nature
3916670, pp. 892–896. DOI: 10.1038/36103. [ DOI ] [ PubMed ] [ Google Scholar ]

- [7]. Burrone J, O’Byrne M, Murthy VN (2002). “Multiple forms of synaptic plasticity triggered by selective suppression of activity in individual neurons.” Nature
4206914, pp. 414–418. DOI: 10.1038/nature01242. [ DOI ] [ PubMed ] [ Google Scholar ]

- [8]. Shepherd JD
et al.  (2006). “Arc/Arg3.1 Mediates Homeostatic Synaptic Scaling of AMPA Receptors.” Neuron
523, pp. 475–484. DOI: 10.1016/j.neuron.2006.08.034. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [9]. Goel A, Lee H-K (2007). “Persistence of Experience-Induced Homeostatic Synaptic Plasticity through Adulthood in Superficial Layers of Mouse Visual Cortex.” Journal of Neuroscience
2725, pp. 6692–6700. DOI: 10.1523/jneurosci.5038-06.2007. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [10]. Lambo ME, Turrigiano GG (2013). “Synaptic and Intrinsic Homeostatic Mechanisms Cooperate to Increase L2/3 Pyramidal Neuron Excitability during a Late Phase of Critical Period Plasticity.” The Journal of Neuroscience
3320, pp. 8810–8819. DOI: 10.1523/jneurosci.4502-12.2013. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [11]. Hengen KB
et al.  (2013). “Firing Rate Homeostasis in Visual Cortex of Freely Behaving Rodents.” Neuron
802, pp. 335–342. DOI: 10.1016/j.neuron.2013.08.038. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [12]. Hengen KB
et al.  (2016). “Neuronal Firing Rate Homeostasis Is Inhibited by Sleep and Promoted by Wake.” Cell
1651, pp. 180–191. DOI: 10.1016/j.cell.2016.01.046. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [13]. Duckworth RA (2008). “The role of behavior in evolution: a search for mechanism.” Evolutionary Ecology
234, pp. 513–531. DOI: 10.1007/s10682-008-9252-6. [ DOI ] [ Google Scholar ]

- [14]. Shew WL, Plenz D (2013). “The functional benefits of criticality in the cortex.” The Neuroscientist : a review journal bringing neurobiology, neurology and psychiatry
191, pp. 88–100. DOI: 10.1177/1073858412445487. [ DOI ] [ PubMed ] [ Google Scholar ]

- [15]. Beggs JM (2022). The Cortex and the Critical Point. (Cambridge, MA: MIT Press; ). [ Google Scholar ]

- [16]. O’Byrne J, Jerbi K (2022). “How critical is brain criticality?” Trends in Neurosciences
4511, pp. 820–837. DOI: 10.1016/j.tins.2022.08.007. [ DOI ] [ PubMed ] [ Google Scholar ]

- [17]. Shew WL
et al.  (2011). “Information Capacity and Transmission Are Maximized in Balanced Cortical Networks with Neuronal Avalanches.” The Journal of Neuroscience
311, pp. 55–63. DOI: 10.1523/jneurosci.4637-10.2011. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [18]. Clawson WP
et al.  (2017). “Adaptation towards scale-free dynamics improves cortical stimulus discrimination at the cost of reduced detection.” PLOS Computational Biology
135, e1005574. DOI: 10.1371/journal.pcbi.1005574. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [19]. Fagerholm ED
et al.  (2016). “Cortical Entropy, Mutual Information and Scale-Free Dynamics in Waking Mice.” Cerebral Cortex
2610, pp. 3945–3952. DOI: 10.1093/cercor/bhw200. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [20]. Lotfi N
et al.  (2021). “Statistical complexity is maximized close to criticality in cortical dynamics.” Physical Review E
1031, pp. 1–7. DOI: 10.1103/PhysRevE.103.012415. [ DOI ] [ PubMed ] [ Google Scholar ]

- [21]. He BJ
et al.  (2010). “The temporal structures and functional significance of scale-free brain activity.” Neuron
663, pp. 353–369. DOI: 10.1016/j.neuron.2010.04.020. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [22]. Gao R
et al.  (2020). “Neuronal timescales are functionally dynamic and shaped by cortical microarchitecture.” eLife
9, pp. 1–44. DOI: 10.7554/eLife.61277. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [23]. Lendner JD
et al.  (2020). “An electrophysiological marker of arousal level in humans.” eLife
9. DOI: 10.7554/eLife.55092. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [24]. Brake N
et al.  (2024). “A neurophysiological basis for aperiodic EEG and the background spectral trend.” Nature Communications
151. DOI: 10.1038/s41467-024-45922-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [25]. Linkenkaer-Hansen K
et al.  (2001). “Long-range temporal correlations and scaling behavior in human brain oscillations.” The Journal of neuroscience : the official journal of the Society for Neuroscience
214, pp. 1370–7. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [26]. Hardstone R
et al.  (2012). “Detrended fluctuation analysis: A scale-free view on neuronal oscillations.” Frontiers in Physiology
3 NOVNovember, pp. 1–13. DOI: 10.3389/fphys.2012.00450. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [27]. Bruining H
et al.  (2020). “Measurement of excitation-inhibition ratio in autism spectrum disorder using critical brain dynamics.” Scientific Reports
101, pp. 1–15. DOI: 10.1038/s41598-020-65500-4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [28]. Wilson KG (1975). “The renormalization group: Critical phenomena and the Kondo problem.” Rev. Mod. Phys. 474, p. 773. DOI: 10.1103/RevModPhys.47.773. [ DOI ] [ Google Scholar ]

- [29]. Wilson KG (1979). “Problems in Physics with many Scales of Length.” Scientific American
2412, pp. 158–179. DOI: 10.1038/scientificamerican0879-158. [ DOI ] [ Google Scholar ]

- [30]. Stanley HE (1999). “Scaling, universality, and renormalization: Three pillars of modern critical phenomena.” Rev. Mod. Phys. 712, S358. [ Google Scholar ]

- [31]. Dahmen D
et al.  (2019). “Second type of criticality in the brain uncovers rich multiple-neuron dynamics.” Proceedings of the National Academy of Sciences of the United States of America
11626, pp. 13051–13060. DOI: 10.1073/pnas.1818972116. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [32]. Morales GB, Santo S. di, Muñoz MA. (2023). “Quasiuniversal scaling in mouse-brain neuronal activity stems from edge-of-instability critical dynamics.” Proceedings of the National Academy of Sciences of the United States of America
1209, pp. 1–12. DOI: 10.1073/pnas.2208998120. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [33]. Beggs JM, Plenz D (2003). “Neuronal Avalanches in Neocortical Circuits.” The Journal of Neuroscience
2335, pp. 11167–11177. DOI: 10.1523/jneurosci.23-35-11167.2003. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [34]. Fontenele AJ
et al.  (2024). “Low-dimensional criticality embedded in high-dimensional awake brain dynamics.” Science Advances
1017. DOI: 10.1126/sciadv.adj9303. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [35]. (2012). “Universal critical dynamics in high resolution neuronal avalanche data.” Physical review letters
10820, p. 208102. DOI: 10.1103/PhysRevLett.108.208102. [ DOI ] [ PubMed ] [ Google Scholar ]

- [36]. Shew WL
et al.  (2015). “Adaptation to sensory input tunes visual cortex to criticality.” Nature Physics
118, pp. 659–663. DOI: 10.1038/nphys3370. [ DOI ] [ Google Scholar ]

- [37]. Fontenele AJ
et al.  (2019). “Criticality between Cortical States.” Physical Review Letters
12220. DOI: 10.1103/physrevlett.122.208101. [ DOI ] [ PubMed ] [ Google Scholar ]

- [38]. Trejo EJA
et al.  (2022). “Finite-size correlation behavior near a critical point: A simple metric for monitoring the state of a neural network.” Physical review. E
1065–1, p. 054313. DOI: 10.1103/PhysRevE.106.054313. [ DOI ] [ PubMed ] [ Google Scholar ]

- [39]. Camargo S
et al.  (2023). “Scale-free correlations in the dynamics of a small (N~10000) cortical network.” Physical Review E
1083, pp. 1–12. DOI: 10.1103/PhysRevE.108.034302. [ DOI ] [ PubMed ] [ Google Scholar ]

- [40]. Ribeiro TL
et al.  (2024). “Trial-by-trial variability in cortical responses exhibits scaling of spatial correlations predicted from critical dynamics.” Cell reports
432, p. 113762. DOI: 10.1016/j.celrep.2024.113762. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [41]. Agrawal V
et al.  (2019). “Scale-Change Symmetry in the Rules Governing Neural Systems.” iScience
12, pp. 121–131. DOI: 10.1016/j.isci.2019.01.009. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [42]. Sooter JS
et al.  (2024). “Cortex deviates from criticality during action and deep sleep: a temporal renormalization group approach.” DOI: 10.1101/2024.05.29.596499. [ DOI ] [ Google Scholar ]

- [43]. Meshulam L
et al.  (2019). “Coarse Graining, Fixed Points, and Scaling in a Large Population of Neurons.” Physical review letters
12317, p. 178103. DOI: 10.1103/PhysRevLett.123.178103. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [44]. Priesemann V (2014). “Spike avalanches in vivo suggest a driven, slightly subcritical brain state.” Frontiers in Systems Neuroscience
8. DOI: 10.3389/fnsys.2014.00108. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [45]. Wilting J, Priesemann V (2019). “Between Perfectly Critical and Fully Irregular: A Reverberating Model Captures and Predicts Cortical Spike Propagation.” Cerebral Cortex
296, pp. 2759–2770. DOI: 10.1093/cercor/bhz049. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [46]. Jones SA
et al.  (2023). “Scale-free behavioral dynamics directly linked with scale-free cortical dynamics.” eLife
12. DOI: 10.7554/elife.79950. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [47]. Wilting J
et al.  (2018). “Operating in a reverberating regime enables rapid tuning of network states to task requirements.” Frontiers in Systems Neuroscience
12, p. 55. DOI: 10.3389/fnsys.2018.00055. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [48]. Ching S
“Control-Theoretic Approaches for Modeling, Analyzing, and Manipulating Neuronal (In)activity.” In: Dynamic Neuroscience. Springer International Publishing, 2018, pp. 219–238. isbn: 9783319719764. DOI: 10.1007/978-3-319-71976-4_9. [ DOI ] [ Google Scholar ]

- [49]. Abzug M, Larrabee EE (2002). Airplane stability and control: a history of the technologies that made aviation possible. (Cambridge: Cambridge University Press; ). [ Google Scholar ]

- [50]. Arcangelis L. de, Herrmann HJ (2010). “Learning as a phenomenon occurring in a critical state.” Proceedings of the National Academy of Sciences of the United States of America
1079, pp. 3977–81. DOI: 10.1073/pnas.0912289107. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [51]. Finlinson K
et al.  (2020). “Optimal control of excitable systems near criticality.” Physical Review Research
23, pp. 1–7. DOI: 10.1103/physrevresearch.2.033450. [ DOI ] [ Google Scholar ]

- [52]. Shew WL
et al.  (2009). “Neuronal Avalanches Imply Maximum Dynamic Range in Cortical Networks at Criticality.” The Journal of Neuroscience
2949, pp. 15595–15600. DOI: 10.1523/jneurosci.3864-09.2009. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [53]. Gautam SH
et al.  (2015). “Maximizing Sensory Dynamic Range by Tuning the Cortical State to Criticality.” PLOS Computational Biology
1112, e1004576. DOI: 10.1371/journal.pcbi.1004576. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [54]. Larremore DB
et al.  (2014). “Inhibition Causes Ceaseless Dynamics in Networks of Excitable Nodes.” Physical Review Letters
11213, p. 138103. DOI: 10.1103/PhysRevLett.112.138103. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [55]. Li J, Shew WL (2020). “Tuning network dynamics from criticality to an asynchronous state.” PLOS Computational Biology
169, e1008268. DOI: 10.1371/journal.pcbi.1008268. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [56]. Wilting J, Priesemann V (2018). “Inferring collective dynamical states from widely unobserved systems.” Nature Communications
91. DOI: 10.1038/s41467-018-04725-4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [57]. Alonso LM
et al.  (2014). “Dynamical criticality during induction of anesthesia in human ECoG recordings.” Frontiers in neural circuits
8, p. 20. DOI: 10.3389/fncir.2014.00020. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [58]. Solovey G
et al.  (2012). “Self-Regulated Dynamical Criticality in Human ECoG.” Frontiers in Integrative Neuroscience
6. DOI: 10.3389/fnint.2012.00044. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [59]. Solovey G
et al.  (2015). “Loss of Consciousness Is Associated with Stabilization of Cortical Activity.” The Journal of neuroscience : the official journal of the Society for Neuroscience
3530, pp. 10866–77. DOI: 10.1523/JNEUROSCI.4895-14.2015. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [60]. Pachitariu XM
et al.  (2015). “State-Dependent Population Coding in Primary Auditory Cortex.” The Journal of neuroscience : the official journal of the Society for Neuroscience
355, pp. 2058–2073. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [61]. Buonomano DV, Maass W (2009). “State-dependent computations: spatiotemporal processing in cortical networks.” Nature reviews. Neuroscience
102, pp. 113–25. DOI: 10.1038/nrn2558. [ DOI ] [ PubMed ] [ Google Scholar ]

- [62]. Chiu C, Weliky M, Fiser J (2004). “Small modulation of ongoing cortical dynamics by sensory input during natural vision.” Nature
4317008, pp. 573–8. DOI: 10.1038/nature02907. [ DOI ] [ PubMed ] [ Google Scholar ]

- [63]. Petersen CCH
et al.  (2003). “Interaction of sensory responses with spontaneous depolarization in layer 2/3 barrel cortex.” Proceedings of the National Academy of Sciences of the United States of America
10023, pp. 13638–43. DOI: 10.1073/pnas.2235811100. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [64]. Poulet JFA, Petersen CCH (2008). “Internal brain state regulates membrane potential synchrony in barrel cortex of behaving mice.” Nature
4547206, pp. 881–5. DOI: 10.1038/nature07150. [ DOI ] [ PubMed ] [ Google Scholar ]

- [65]. Fox MD
et al.  (2007). “Intrinsic fluctuations within cortical systems account for intertrial variability in human behavior.” Neuron
561, pp. 171–84. DOI: 10.1016/j.neuron.2007.08.023. [ DOI ] [ PubMed ] [ Google Scholar ]

- [66]. Katsnelson MI, Vanchurin V, Westerhout T (2021). “Self-organized criticality in neural networks.” [ Google Scholar ]

- [67]. Doshi D, He T, Gromov A (2021). “Critical Initialization of Wide and Deep Neural Networks through Partial Jacobians: General Theory and Applications.” [ Google Scholar ]

- [68]. Bukva A
et al.  (2023). “Criticality versus uniformity in deep neural networks.” [ Google Scholar ]

- [69]. Barabási A-L, Albert R (1999). “Emergence of Scaling in Random Networks.” Science
2865439, pp. 509–512. DOI: 10.1126/science.286.5439.509. [ DOI ] [ PubMed ] [ Google Scholar ]

- [70]. Arenas A, Díaz-Guilera A, Pérez-Vicente CJ (2006). “Synchronization Reveals Topological Scales in Complex Networks.” Physical Review Letters
9611. DOI: 10.1103/physrevlett.96.114102. [ DOI ] [ PubMed ] [ Google Scholar ]

- [71]. Albert R, Jeong H, Barabasi A (2000). “Error and attack tolerance of complex networks.” Nature
4066794, pp. 378–82. DOI: 10.1038/35019019. [ DOI ] [ PubMed ] [ Google Scholar ]

- [72]. Bullmore E, Sporns O (2009). “Complex brain networks: graph theoretical analysis of structural and functional systems.” Nature reviews. Neuroscience
103, pp. 186–98. DOI: 10.1038/nrn2575. [ DOI ] [ PubMed ] [ Google Scholar ]

- [73]. Kauffman SA (1993). The Origins of Order: Self-Organization and Selection in Evolution. (New York: Oxford University Press; ). [ Google Scholar ]

- [74]. Van Gelder T (1995). “What Might Cognition Be, If Not Computation?” The Journal of Philosophy
927, pp. 345–381. DOI: 10.2307/2941061. [ DOI ] [ Google Scholar ]

- [75]. Bucher D, Prinz AA, Marder E (2005). “Animal-to-Animal Variability in Motor Pattern Production in Adults and during Growth.” The Journal of Neuroscience
257, pp. 1611–1619. DOI: 10.1523/jneurosci.3679-04.2005. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [76]. Kim SS
et al.  (2017). “Ring attractor dynamics in the Drosophila central brain.” Science
3566340, pp. 849–853. DOI: 10.1126/science.aal4835. [ DOI ] [ PubMed ] [ Google Scholar ]

- [77]. Nikulin VV, Brismar T (2004). “Long-range temporal correlations in alpha and beta oscillations: Effect of arousal level and test-retest reliability.” Clinical Neurophysiology 1158, pp. 1896–1908. DOI: 10.1016/j.clinph.2004.03.019. [ DOI ] [ PubMed ] [ Google Scholar ]

- [78]. Palva JM
et al.  (2013). “Neuronal long-range temporal correlations and avalanche dynamics are correlated with behavioral scaling laws.” Proceedings of the National Academy of Sciences of the United States of America
1109, pp. 3585–90. DOI: 10.1073/pnas.1216855110. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [79]. Fuscà M
et al.  (2023). “Brain criticality predicts individual levels of inter-areal synchronization in human electrophysiological data.” Nature Communications
141, pp. 1–13. DOI: 10.1038/s41467-023-40056-9. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [80]. Deco G, Jirsa VK (2012). “Ongoing Cortical Activity at Rest: Criticality, Multistability, and Ghost Attractors.” The Journal of Neuroscience
3210, pp. 3366–3375. DOI: 10.1523/jneurosci.2523-11.2012. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [81]. Tagliazucchi E
et al.  (2012). “Criticality in Large-Scale Brain fMRI Dynamics Unveiled by a Novel Point Process Analysis.” Frontiers in Physiology
3. DOI: 10.3389/fphys.2012.00015. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [82]. Shriki O
et al.  (2013). “Neuronal avalanches in the resting MEG of the human brain.” The Journal of neuroscience : the official journal of the Society for Neuroscience
3316, pp. 7079–90. DOI: 10.1523/JNEUROSCI.4286-12.2013. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [83]. Petermann T
et al.  (2009). “Spontaneous cortical activity in awake monkeys composed of neuronal avalanches.” Proceedings of the National Academy of Sciences of the United States of America
10637, pp. 15921–6. DOI: 10.1073/pnas.0904089106. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [84]. Dehghani N
et al.  (2012). “Avalanche Analysis from Multielectrode Ensemble Recordings in Cat, Monkey, and Human Cerebral Cortex during Wakefulness and Sleep.” Frontiers in Physiology 3. DOI: 10.3389/fphys.2012.00302. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [85]. Priesemann V, Munk MH, Wibral M (2009). “Subsampling effects in neuronal avalanche distributions recorded in vivo.” BMC Neuroscience
101. DOI: 10.1186/1471-2202-10-40. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [86]. Yu S
et al.  (2013). “Universal organization of resting brain activity at the thermodynamic critical point.” Frontiers in Systems Neuroscience
7. DOI: 10.3389/fnsys.2013.00042. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [87]. Ponce-Alvarez A
et al.  (2022). “Macroscopic Quantities of Collective Brain Activity during Wakefulness and Anesthesia.” Cerebral Cortex
322, pp. 298–311. DOI: 10.1093/cercor/bhab209. [ DOI ] [ PubMed ] [ Google Scholar ]

- [88]. Fekete T
et al.  (2018). “Critical dynamics, anesthesia and information integration: Lessons from multi-scale criticality analysis of voltage imaging data.” NeuroImage
183, pp. 919–933. DOI: 10.1016/j.neuroimage.2018.08.026. [ DOI ] [ PubMed ] [ Google Scholar ]

- [89]. Miller SR
et al.  (2021). “Long-term stability of avalanche scaling and integrative network organization in prefrontal and premotor cortex.” Network Neuroscience, pp. 1–22. DOI: 10.1162/netn_a_00188. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [90]. Gireesh ED, Plenz D (2008). “Neuronal avalanches organize as nested theta- and beta/gamma-oscillations during development of cortical layer 2/3.” Proceedings of the National Academy of Sciences
10521, pp. 7576–7581. DOI: 10.1073/pnas.0800537105. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [91]. Xu Y
et al.  (2024). “Sleep restores an optimal computational regime in cortical networks.” Nature Neuroscience, pp. 1–11. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [92]. Scott G
et al.  (2014). “Voltage Imaging of Waking Mouse Cortex Reveals Emergence of Critical Neuronal Dynamics.” The Journal of Neuroscience
3450, pp. 16611–16620. DOI: 10.1523/jneurosci.3474-14.2014. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [93]. Bellay T
et al.  (2015). “Irregular spiking of pyramidal neurons organizes as scale-invariant neuronal avalanches in the awake state.” eLife
4. DOI: 10.7554/elife.07224. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [94]. McGregor JN
et al.  (2024). “Failure in a population: Tauopathy disrupts homeostatic set-points in emergent dynamics despite stability in the constituent neurons.” Neuron
11221, 3567–3584.e5. DOI: 10.1016/j.neuron.2024.08.006. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [95]. Capek E
et al.  (2023). “Parabolic avalanche scaling in the synchronization of cortical cell assemblies.” Nature Communications
141. DOI: 10.1038/s41467-023-37976-x. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [96]. Bowen Z
et al.  (2019). “Neuronal Avalanches in Input and Associative Layers of Auditory Cortex.” Frontiers in Systems Neuroscience
13. DOI: 10.3389/fnsys.2019.00045. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [97]. Hahn G
et al.  (2010). “Neuronal Avalanches in Spontaneous Activity In Vivo.” Journal of Neurophysiology
1046, pp. 3312–3322. DOI: 10.1152/jn.00953.2009. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [98]. Priesemann V
et al.  (2013). “Neuronal avalanches differ from wakefulness to deep sleep–evidence from intracranial depth recordings in humans.” PLoS Comput. Biol. 93, e1002985. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [99]. Hahn G
et al.  (2017). “Spontaneous cortical activity is transiently poised close to criticality.” PLOS Computational Biology
135, e1005543. DOI: 10.1371/journal.pcbi.1005543. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [100]. Ponce-Alvarez A
et al.  (2018). “Whole-Brain Neuronal Activity Displays Crackling Noise Dynamics.” Neuron
1006, 1446–1459.e6. DOI: 10.1016/j.neuron.2018.10.045. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [101]. Johnson JK
et al.  (2019). “Single-Cell Membrane Potential Fluctuations Evince Network Scale-Freeness and Quasicriticality.” The Journal of Neuroscience
3924, pp. 4738–4759. DOI: 10.1523/jneurosci.3163-18.2019. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [102]. Garcia-Perez E, Mazzoni A, Torre V (2007). “Spontaneous electrical activity and behavior in the leech hirudo medicinalis.” Frontiers in integrative neuroscience
1, p. 8. DOI: 10.3389/neuro.07.008.2007. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [103]. Kagaya K, Kubota T, Nakajima K (2022). “Self-organized criticality for dendritic readiness potential.” arXiv. [ Google Scholar ]

- [104]. Kosmidis EK
et al.  (2018). “Traits of criticality in membrane potential fluctuations of pyramidal neurons in the ¡scp¿CA¡/scp¿ 1 region of rat hippocampus.” European Journal of Neuroscience
486, pp. 2343–2353. DOI: 10.1111/ejn.14117. [ DOI ] [ PubMed ] [ Google Scholar ]

- [105]. Srinivasan K
et al.  (2024). “The recovery of parabolic avalanches in spatially subsampled neuronal networks at criticality.” DOI: 10.1101/2024.02.26.582056. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [106]. Fosque LJ
et al.  (2022). “Quasicriticality explains variability of human neural dynamics across life span.” Frontiers in Computational Neuroscience
16. DOI: 10.3389/fncom.2022.1037550. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [107]. Miller SR, Yu S, Plenz D (2019). “The scale-invariant, temporal profile of neuronal avalanches in relation to cortical γ –oscillations.” Scientific Reports 91. DOI: 10.1038/s41598-019-52326-y. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [108]. Chaudhuri R, He BJ, Wang X-J (2017). “Random Recurrent Networks Near Criticality Capture the Broadband Power Distribution of Human ECoG Dynamics.” Cerebral Cortex December, pp. 1–13. DOI: 10.1093/cercor/bhx233. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [109]. Varley TF
et al.  (2020). “Differential effects of propofol and ketamine on critical brain dynamics.” PLoS Computational Biology
1612
December, pp. 1–29. DOI: 10.1371/journal.pcbi.1008418. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [110]. Allegrini P
et al.  (2010). “Fractal complexity in spontaneous EEG metastable-state transitions: new vistas on integrated neural dynamics.” Frontiers in physiology
1, p. 128. DOI: 10.3389/fphys.2010.00128. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [111]. Scarpetta S
et al.  (2023). “Criticality of neuronal avalanches in human sleep and their relationship with sleep macro- and micro-architecture.” iScience
2610, p. 107840. DOI: 10.1016/j.isci.2023.107840. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [112]. Kim H, Lee U (2019). “Criticality as a Determinant of Integrated Information (phi) in Human Brain Networks.” Entropy
2110, p. 981. DOI: 10.3390/e21100981. [ DOI ] [ Google Scholar ]

- [113]. Tagliazucchi E
et al.  (2016). “Large-scale signatures of unconsciousness are consistent with a departure from critical dynamics.” Journal of The Royal Society Interface
13114, p. 20151027. DOI: 10.1098/rsif.2015.1027. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [114]. Meisel C
et al.  (2013). “Fading Signatures of Critical Brain Dynamics during Sustained Wakefulness in Humans.” The Journal of Neuroscience
3344, pp. 17363–17372. DOI: 10.1523/jneurosci.1516-13.2013. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [115]. Meisel C
et al.  (2017). “Decline of long-range temporal correlations in the human brain during sustained wakefulness.” Scientific Reports
71. DOI: 10.1038/s41598-017-12140-w. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [116]. Hubel DH, Wiesel TN (1964). “Effects of monocular deprivation in kittens.” Naunyn-Schmiedebergs Archiv fur Experimentelle Pathologie und Pharmakologie
2486, pp. 492–497. DOI: 10.1007/bf00348878. [ DOI ] [ PubMed ] [ Google Scholar ]

- [117]. Frenkel MY, Bear MF (2004). “How Monocular Deprivation Shifts Ocular Dominance in Visual Cortex of Young Mice.” Neuron
446, pp. 917–923. DOI: 10.1016/j.neuron.2004.12.003. [ DOI ] [ PubMed ] [ Google Scholar ]

- [118]. Rabus A
et al.  (2023). “Changes in functional connectivity preserve scale-free neuronal and behavioral dynamics.” Physical Review E
1085. DOI: 10.1103/physreve.108.l052301. [ DOI ] [ PubMed ] [ Google Scholar ]

- [119]. Wu MW, Kourdougli N, Portera-Cailliau C (2024). “Network state transitions during cortical development.” Nature Reviews Neuroscience
25August. DOI: 10.1038/s41583-024-00824-y. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [120]. Tetzlaff C
et al.  (2010). “Self-Organized Criticality in Developing Neuronal Networks.” PLoS Computational Biology
612, e1001013. DOI: 10.1371/journal.pcbi.1001013. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [121]. Yada Y
et al.  (2017). “Development of neural population activity toward self-organized criticality.” Neuroscience
343, pp. 55–65. DOI: 10.1016/j.neuroscience.2016.11.031. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [122]. Kanders K
et al.  (2020). “Fingerprints of a second order critical line in developing neural networks.” Communications Physics
31, pp. 1–13. DOI: 10.1038/s42005-019-0276-8. [ DOI ] [ Google Scholar ]

- [123]. Osaki T
et al.  (2024). “Complex activity and short-term plasticity of human cerebral organoids reciprocally connected with axons.” Nature Communications
151. DOI: 10.1038/s41467-024-46787-7. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [124]. Habibollahi F
et al.  (2023). “Critical dynamics arise during structured information presentation within embodied in vitro neuronal networks.” Nature Communications
141. DOI: 10.1038/s41467-023-41020-3. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [125]. Malsburg C von der (1973). “Self-organization of orientation sensitive cells in the striate cortex.” Kybernetik
142, pp. 85–100. DOI: 10.1007/bf00288907. [ DOI ] [ PubMed ] [ Google Scholar ]

- [126]. Bienenstock E, Cooper L, Munro P (1982). “Theory for the development of neuron selectivity: orientation specificity and binocular interaction in visual cortex.” The Journal of Neuroscience
21, pp. 32–48. DOI: 10.1523/jneurosci.02-01-00032.1982. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [127]. Seven YB
et al.  (2018). “Compensatory plasticity in diaphragm and intercostal muscle utilization in a rat model of ALS.” Experimental Neurology
299, pp. 148–156. DOI: 10.1016/j.expneurol.2017.10.015. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [128]. Cheng H-C, Ulane CM, Burke RE (2010). “Clinical progression in Parkinson disease and the neurobiology of axons.” Annals of Neurology
676, pp. 715–725. DOI: 10.1002/ana.21995. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [129]. Toker D
et al.  (2022). “Consciousness is supported by near-critical slow cortical electrodynamics.” Proceedings of the National Academy of Sciences
1197. DOI: 10.1073/pnas.2024455119. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [130]. Maschke C
et al.  (2024). “Critical dynamics in spontaneous EEG predict anesthetic-induced loss of consciousness and perturbational complexity.” Communications Biology
71. DOI: 10.1038/s42003-024-06613-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [131]. Schoenholz SS
et al.  (2017). “Deep information propagation.” Conference paper of ICLR 2017, pp. 1–18. [ Google Scholar ]

- [132]. Roberts DA, Yaida S, Hanin B (2022). The Principles of Deep Learning Theory: An Effective Theory Approach to Understanding Neural Networks. (Cambridge University Press; ). [ Google Scholar ]

- [133]. Fekete T
et al.  (2021). “Multiscale criticality measures as general-purpose gauges of proper brain function.” Scientific Reports 111. DOI: 10.1038/s41598-021-93880-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [134]. Meisel C
et al.  (2012). “Failure of Adaptive Self-Organized Criticality during Epileptic Seizure Attacks.” PLoS Computational Biology
81, e1002312. DOI: 10.1371/journal.pcbi.1002312. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [135]. Meisel C
et al.  (2015). “Intrinsic excitability measures track antiepileptic drug action and uncover increasing/decreasing excitability over the wake/sleep cycle.” Proceedings of the National Academy of Sciences of the United States of America
11247, pp. 14694–9. DOI: 10.1073/pnas.1513716112. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [136]. Arviv O
et al.  (2016). “Deviations from Critical Dynamics in Interictal Epileptiform Activity.” Journal of Neuroscience
3648, pp. 12276–12292. DOI: 10.1523/JNEUROSCI.0809-16.2016. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [137]. Maturana MI
et al.  (2020). “Critical slowing down as a biomarker for seizure susceptibility.” Nature communications
111, p. 2172. DOI: 10.1038/s41467-020-15908-3. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [138]. Lai M-C
et al.  (2010). “A Shift to Randomness of Brain Oscillations in People with Autism.” Biological Psychiatry
6812, pp. 1092–1099. DOI: 10.1016/j.biopsych.2010.06.027. [ DOI ] [ PubMed ] [ Google Scholar ]

- [139]. Linkenkaer-Hansen K
et al.  (2005). “Breakdown of long-range temporal correlations in theta oscillations in patients with major depressive disorder.” The Journal of neuroscience : the official journal of the Society for Neuroscience
2544, pp. 10131–7. DOI: 10.1523/JNEUROSCI.3244-05.2005. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [140]. Sato M, Stryker MP (2008). “Distinctive Features of Adult Ocular Dominance Plasticity.” The Journal of Neuroscience
2841, pp. 10278–10286. DOI: 10.1523/jneurosci.2451-08.2008. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [141]. Kaneko M
et al.  (2008). “TrkB kinase is required for recovery, but not loss, of cortical responses following monocular deprivation.” Nat. Neurosci. 114, pp. 497–504. DOI: 10.1038/nn2068. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [142]. Curic D
et al.  (2024). “Existence of multiple transitions of the critical state due to anesthetics.” Nature Communications
151, pp. 1–10. DOI: 10.1038/s41467-024-51399-2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [143]. Fagerholm ED
et al.  (2015). “Cascades and cognitive state: focused attention incurs subcritical dynamics.” The Journal of neuroscience : the official journal of the Society for Neuroscience
3511, pp. 4626–34. DOI: 10.1523/JNEUROSCI.3694-14.2015. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [144]. Ezaki T
et al.  (2020). “Closer to critical resting-state neural dynamics in individuals with higher fluid intelligence.” Communications Biology
31. DOI: 10.1038/s42003-020-0774-y. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [145]. Xu L, Feng J, Yu L (2022). “Avalanche criticality in individuals, fluid intelligence, and working memory.” Human Brain Mapping
438, pp. 2534–2553. DOI: 10.1002/hbm.25802. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [146]. Shine JM (2023). “Neuromodulatory control of complex adaptive dynamics in the brain.” Interface Focus
133. DOI: 10.1098/rsfs.2022.0079. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [147]. Buendía V
et al.  (2020). “Feedback Mechanisms for Self-Organization to the Edge of a Phase Transition.” Frontiers in Physics
8. DOI: 10.3389/fphy.2020.00333. [ DOI ] [ Google Scholar ]

- [148]. Hudetz AG
et al.  (2016). “Repertoire of mesoscopic cortical activity is not reduced during anesthesia.” Neuroscience
339, pp. 402–417. DOI: 10.1016/j.neuroscience.2016.10.023. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [149]. Parks DF
et al.  (2024). “A nonoscillatory, millisecond-scale embedding of brain state provides insight into behavior.” Nature Neuroscience. DOI: 10.1038/s41593-024-01715-2. [ DOI ] [ PubMed ] [ Google Scholar ]

- [150]. Funk CM
et al.  (2016). “Local Slow Waves in Superficial Layers of Primary Cortical Areas during REM Sleep.” Current Biology
263, pp. 396–403. DOI: 10.1016/j.cub.2015.11.062. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [151]. Vyazovskiy VV
et al.  (2011). “Local sleep in awake rats.” Nature
4727344, pp. 443–447. DOI: 10.1038/nature10009. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [152]. Proekt A
et al.  (2012). “Scale invariance in the dynamics of spontaneous behavior.” Proceedings of the National Academy of Sciences
10926, pp. 10564–10569. DOI: 10.1073/pnas.1206894109. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [153]. Anteneodo C, Chialvo DR (2009). “Unraveling the fluctuations of animal motor activity.” Chaos (Woodbury, N.Y.)
193, p. 033123. DOI: 10.1063/1.3211189. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [154]. Bialek W, Shaevitz JW (2024). “Long Timescales, Individual Differences, and Scale Invariance in Animal Behavior.” Physical Review Letters
1324. DOI: 10.1103/physrevlett.132.048401. [ DOI ] [ PubMed ] [ Google Scholar ]

- [155]. Viswanathan GM
et al.  (1996). “Lévy flight search patterns of wandering albatrosses.” Nature
3816581, pp. 413–415. DOI: 10.1038/381413a0. [ DOI ] [ Google Scholar ]

- [156]. Viswanathan GM
et al.  (1999). “Optimizing the success of random searches.” Nature
4016756, pp. 911–914. DOI: 10.1038/44831. [ DOI ] [ PubMed ] [ Google Scholar ]

- [157]. Atkinson RPD
et al.  (2002). “Scale-free dynamics in the movement patterns of jackals.” Oikos
981, pp. 134–140. DOI: 10.1034/j.1600-0706.2002.980114.x. [ DOI ] [ Google Scholar ]

- [158]. Reynolds AM (2009). “Scale-free animal movement patterns: Lévy walks outperform fractional Brownian motions and fractional Lévy motions in random search scenarios.” Journal of Physics A: Mathematical and Theoretical
4243, p. 434006. DOI: 10.1088/1751-8113/42/43/434006. [ DOI ] [ Google Scholar ]

- [159]. Sims DW
et al.  (2008). “Scaling laws of marine predator search behaviour.” Nature
4517182, pp. 1098–1102. DOI: 10.1038/nature06518. [ DOI ] [ PubMed ] [ Google Scholar ]

- [160]. Reynolds AM
et al.  (2007). “Honeybees perform optimal scale-free searching flights when attempting to locate a food source.” Journal of Experimental Biology
21021, pp. 3763–3770. DOI: 10.1242/jeb.009563. [ DOI ] [ PubMed ] [ Google Scholar ]

- [161]. Boyer D
et al.  (2006). “Scale-free foraging by primates emerges from their interaction with a complex environment.” Proceedings of the Royal Society B: Biological Sciences
2731595, pp. 1743–1750. DOI: 10.1098/rspb.2005.3462. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [162]. Hart Y
et al.  (2018). “Creative exploration as a scale-invariant search on a meaning landscape.” Nature Communications
91. DOI: 10.1038/s41467-018-07715-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [163]. Adler M
et al.  (2017). “Optimal Regulatory Circuit Topologies for Fold-Change Detection.” Cell Systems
42, 171–181.e8. DOI: 10.1016/j.cels.2016.12.009. [ DOI ] [ PubMed ] [ Google Scholar ]

- [164]. Worrell GA
et al.  (2002). “Evidence for self-organized criticality in human epileptic hippocampus.” NeuroReport
1316, pp. 2017–2021. DOI: 10.1097/00001756-200211150-00005. [ DOI ] [ PubMed ] [ Google Scholar ]

- [165]. Bédard C, Kröger H, Destexhe A (2006). “Does the 1/f frequency scaling of brain signals reflect self-organized critical states?” Phys. Rev. Lett. 9711, p. 118102. [ DOI ] [ PubMed ] [ Google Scholar ]

- [166]. Touboul J, Destexhe A (2010). “Can Power-Law Scaling and Neuronal Avalanches Arise from Stochastic Dynamics?” PLoS ONE
52, e8982. DOI: 10.1371/journal.pone.0008982. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [167]. Ribeiro TL
et al.  (2010). “Spike Avalanches Exhibit Universal Dynamics across the Sleep-Wake Cycle.” PLoS ONE
511, e14129. DOI: 10.1371/journal.pone.0014129. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [168]. Nowak LG
et al.  (1995). “Visual latencies in areas V1 and V2 of the macaque monkey.” Visual Neuroscience
122, pp. 371–384. DOI: 10.1017/S0952523800007884. [ DOI ] [ PubMed ] [ Google Scholar ]

- [169]. vanPelt J
et al.  (2004). “Long-Term Characterization of Firing Dynamics of Spontaneous Bursts in Cultured Neural Networks.” IEEE Transactions on Biomedical Engineering
5111, pp. 2051–2062. DOI: 10.1109/tbme.2004.827936. [ DOI ] [ PubMed ] [ Google Scholar ]

- [170]. Eytan D, Marom S (2006). “Dynamics and Effective Topology Underlying Synchronization in Networks of Cortical Neurons.” The Journal of Neuroscience
2633, pp. 8465–8476. DOI: 10.1523/jneurosci.1627-06.2006. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [171]. Marom S, Shahaf G (2002). “Development, learning and memory in large random networks of cortical neurons: lessons beyond anatomy.” Quarterly Reviews of Biophysics
351, pp. 63–87. DOI: 10.1017/s0033583501003742. [ DOI ] [ PubMed ] [ Google Scholar ]

- [172]. Perin R, Berger TK, Markram H (2011). “A synaptic organizing principle for cortical neuronal groups.” Proceedings of the National Academy of Sciences
10813, pp. 5419–5424. DOI: 10.1073/pnas.1016051108. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [173]. Markram H
et al.  (1997). “Regulation of Synaptic Efficacy by Coincidence of Postsynaptic APs and EPSPs.” Science
2755297, pp. 213–215. DOI: 10.1126/science.275.5297.213. [ DOI ] [ PubMed ] [ Google Scholar ]

- [174]. Smith JC
et al.  (1991). “Pre-Bötzinger Complex: a Brainstem Region that May Generate Respiratory Rhythm in Mammals.” Science
2545032, pp. 726–729. DOI: 10.1126/science.1683005. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- [175]. Marder E, Goaillard J-M (2006). “Variability, compensation and homeostasis in neuron and network function.” Nature Reviews Neuroscience
77, pp. 563–574. DOI: 10.1038/nrn1949. [ DOI ] [ PubMed ] [ Google Scholar ]

- [176]. Drevon D, Fursa SR, Malcolm AL (2017). “Intercoder Reliability and Validity of WebPlotDigitizer in Extracting Graphed Data.” Behavior Modification
412, pp. 323–339. DOI: 10.1177/0145445516673998. [ DOI ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials

Bibliographic table including all 320 papers reporting experimental evidence related to criticality up until the end of 2024. Each point in the time line in Fig. 3 of the main text corresponds to one of these papers. The same bibliographic database is available for download as an Excel Spreadsheet . This spreadsheet includes additional columns that specify paper titles and complete author lists for each paper. In addition, the .bib file for all 320 papers is available for download. The .bib file includes even more information, like Pubmed PMID, abstracts, and more.

This set of papers was compiled using the systematic search methods described in the main text. The first column in the table is a numeric index that is used for the references in Box S1. This numeric index does not correspond to the citation numbers in the main text, nor in the supplementary text on types of criticality. Columns 2–38 indicate the species that were studied in each paper, the experimental measurement modality, analysis methods for each paper, and which papers report evidence related to a particular brain disorder. The information in columns 2–38 were extracted with automated text searches, implemented in Matlab. The titles and abstracts of each paper were searched. The next 3 columns specify information that was used to create the timeline plot ( Fig. 3 ) of the main text, including 1) the color that was used to represent each paper, 2) whether the paper was included in the top or bottom of the timeline plot, and 3) the citation rate that was used to determine the point size and vertical position in the timeline plot. The remaining 3 columns indicate the last name of the paper’s first author, the publication year, and the journal.

### Data Availability Statement

- This study re-analyzed previously published data, and as a result did not generate new data.

This study re-analyzed previously published data, and as a result did not generate new data.

- The codes and software used in the study have been deposited at http://dx.doi.org/10.5281/zenodo.15420312

The codes and software used in the study have been deposited at http://dx.doi.org/10.5281/zenodo.15420312

- Any information required to reanalyze the data reported in this paper is available from the lead contact upon request.

Any information required to reanalyze the data reported in this paper is available from the lead contact upon request.