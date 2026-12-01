# A Complex Systems Approach to Aging Biology

### Alan A Cohen

### Luigi Ferrucci

### Tamàs Fülöp

### Dominique Gravel

### Nan Hao

### Andres Kriete

### Morgan E Levine

### Lewis A Lipsitz

### Marcel G M Olde Rikkert

### Andrew Rutenberg

### Nicholas Stroustrup

### Ravi Varadhan

- Author information

- Article notes

- Copyright and License information

Author contributions

This work emerged from a workshop on complex systems and aging organized by AAC and in which all authors except DG participated. AAC drafted the initial document and coordinated efforts. All authors contributed extensively to writing, editing, and approving the final version.

Correspondence to: Alan.Cohen@USherbrooke.ca

Issue date 2022 Jul.

## Abstract

Having made substantial progress understanding molecules, cells, genes, and pathways, aging biology research is now moving toward integration of these parts, attempting to understand how their joint dynamics may contribute to aging. Such a shift of perspective requires the adoption of a formal complex systems framework, a transition being facilitated by large-scale data collection and new analytical tools. Here, we provide a theoretical framework to orient researchers around key concepts for this transition, notably emergence, interaction networks, and resilience. Drawing on evolutionary theory, network theory, and principles of homeostasis, we propose that organismal function is accomplished by the integration of regulatory mechanisms at multiple hierarchical scales, and that the disruption of this ensemble causes the phenotypic and functional manifestations of aging. We present key examples at scales ranging from sub-organismal biology to clinical geriatrics, outlining how this approach can potentially enrich our understanding of aging.

Keywords: Aging, complex systems, emergence, networks, hierarchy, bowtie, resilience, robustness, dynamic equilibrium

## Introduction

The goals of aging biology research are broad and ambitious – to understand how a multitude of genes, pathways, and mechanisms at multiple scales contribute to declines in function, health, and lifespan in ways that can vary across populations, environments, and species. Enormous progress has been made identifying individual genes, pathways, molecules, and their connection in mechanisms that modulate aging. However, there has been limited progress in our understanding of how these factors interact to produce a global set of aging processes, or in how these processes combine to produce functional phenotypes of aging such as frailty, or demographic patterns such as the Gompertz mortality curves found across the tree of life 1 . Accordingly, research is increasingly focusing on understanding how mechanisms and pathways integrate, drawing on complex systems concepts such as resilience, homeostasis, networks, and interactions. This transition to a complex systems view of aging has been happening piecemeal and is only sometimes explicitly acknowledged; many of the core concepts and methods are unfamiliar to biologists and may be defined in various ways. Here, we provide a theoretical framework and introduction to the key concepts of complex systems theory as applied to aging, as a primer to orient researchers new to the field and in the attempt to offer a unifying vision for how a complex systems approach could be transformative in aging biology research.

In this context, we consider aging to be sub-organismal biological processes leading to declines in organismal survival and function with the passing of time , encompassing hierarchical scales ranging from molecular through clinical. We first provide a brief, non-technical motivation for the need to address complexity and then introduce three salient aspects of complex systems in the context of aging biology – emergence, resilience, and networks – providing examples of their use along with appropriate methods.

The history of ecology provides a useful comparison ( Fig. 1 ). In the early 1970s, building on the systems ecology work of Odum 2 , Robert May introduced complex systems theory to ecology 3 – 5 . Among other things, this accelerated the transition from notions of “food chains” to “food webs” and led to the complex nature of ecosystems being widely recognized. This generated new key questions, such as how processes could (de)stabilize ecosystems. The transformation of ecology was rapid and thorough, both because previous theory was inadequate, and because emerging data and methods allowed formal analyses of ecosystems as complex systems. This did not negate the impact of straightforward ecological experiments such as predator removal, which continue to be a crucial part of the field 6 ; however, they are now conducted in a research framework where the guiding questions presuppose complexity. Theoretical ecology has burgeoned, leading to formalization of notions such as resilience 7 and critical transitions 8 , both of which have direct implications for aging research and are discussed below. Theoretical advances have also had major impacts on ecological applications, such as management of fisheries ( Fig. 1 ) and forestry 9 , 10 .

### Figure 1. Shift to complex systems approaches in ecology and aging biology.

In both North Atlantic food webs (ecology) and oxidative stress (aging biology), the failure of linear approaches (food chains/molecular pathways) led to systems approaches with networks that captured the multifactorial and interactive nature of these systems. Bottom-up/top-down thinking gives way to the consideration of emergent properties. Intervention on selected network components, such as seal hunting to restore cod stocks or antioxidant supplements to slow aging, are unsuccessful because they ignore the consequences of propagation to other interconnected parts.

A similar transformation has started in the field of aging biology. The ideas of multifactoriality or complexity of aging emerged decades ago 11 – 14 , and by the 2000s the multifactorial nature of aging was widely aknowledged 15 . More recent seminal manuscripts on “The Hallmarks of aging” 16 and the “Pillars of aging” 17 implicitly invoked the concepts of networks, feedback loops, and non-linearity – hallmarks of complex systems. We believe that, because of the extreme plasticity and redundancy of aging biology, no specific mechanism or pathway is fully informative outside the context of the whole organism. Therefore, understanding aging will require detailed knowledge of specific implicated mechanisms contextualized in a “ complex systems ” approach, integrating across multiple hierarchical scales to achieve a functional, dynamical understanding of the organism. These approaches complement, but go beyond, classical bioinformatics and functional genomics approaches that are largely focused on high-throughput data in the absence of dynamics and structure, and the systems biology approaches that only tackle small-scale dynamical problems.

Two major challenges in aging biology research are the large volumes of data and lack of an organizing paradigm 18 – 20 ; both may be aided by two key features of complex systems approaches. First, despite their name, complex systems approaches can be powerful tools for simplification, identifying the essential features in a mass of otherwise indecipherable data and largely unpredictable trajectories. Second, the underlying patterns are driven by broad mathematical and biophysical principles, such that findings in one aspect of aging biology are likely to have direct applications in many others.

Both of these features are clearly evident in a classic example of how complexity science has led to a better understanding of aging and identified novel targets to prevent age-related disease. Lipsitz and colleagues have shown that aging is associated with a loss of structural and functional complexity in a variety of integrated anatomic structures and physiologic processes. This loss of complexity impairs an individual’s ability to adapt to the stresses of everyday life, leading to disease and disability 13 , 21 . Examples of the loss of complexity in anatomic structures with aging and its consequences include the degeneration of fractal-like trabecular networks in bone that leads to fractures, damage to the branching architecture of Purkinje fibers in the heart that leads to conduction disease, and thinning of the dendritic arbor of frontal lobe neurons that leads to gait disorders and falls. Dynamic physiologic systems that lose complexity with aging and are consequently associated with adverse outcomes include heart rate ( Fig. 2A ), which is a predictor of lethal arrhythmias or cardiovascular disease 21 , systolic blood pressure, which is a predictor of dementia 22 , moment-to-moment center-of-pressure changes during balance, which is a predictor of falls 23 , and the blood oxygenation signal in resting state functional MRI, which is associated with slow gait speed in older adults 24 . The restoration of complex dynamics in various physiologic systems through the use of various multi-system interventions can improve functional abilities. For example, Tai Chi exercises improved balance complexity and associated mobility measures in older adults with peripheral neuropathy 25 . Subsensory vibratory noise applied to the foot soles can improve balance complexity and mobility 26 . These findings provide preliminary evidence that complexity loss in a variety of anatomic structures and physiologic systems is associated with disease and disability, but may be reversible through multidimensional interventions. They also show how complex data (e.g. heart rate time series) can be simplified to measure a key underlying property (e.g. heart rate complexity), as well as how such principles, once discovered, can generate a range of insights and benefits in different contexts.

### Figure 2. Key examples of advances in aging biology using complex systems perspectives or methods.

A . High complexity in heart rate variability (top) is characteristic of young individuals, whereas decreased complexity is characteristic of older individuals. 131 This finding led to measures of heart rate variability as indicators of health and aging. B . Physiological dysregulation, measured as the Mahalanobis distance of clinical biomarkers, increases with age in similar ways across 11 primate species. 133 This shows conservation of physiological signatures of homeostasis and characterizes overall homeostatic state as an emergent property. C . Early warning signs of critical transitions, as measured through variance, temporal autocorrelation and cross-correlation in self-rated health data, are strongly associated with frailty status. 127 This confirms predictions that system dynamics change jointly before adverse events. D . Different yeast cells show different cell fate trajectories along one of two canalized pathways or “modes”. 132 (see text). E . Bayesian approaches to estimating brain immune and microglia networks provide predictive insights into late-onset AD pathophysiology. 134 F . Different Caenorhabditis elegans survival curves at different temperatures (top) overlap perfectly when adjusted to the temporal scale of the lifespan (bottom). 133 Accordingly, lifespan can be understood as an emergent property of underlying processes that adjust temporal scale. G . Directional network analysis of proteome and transcriptome in yeast shows loss of stoichiometry in protein complexes with aging, implying broadscale reorganization or dysregulation of regulatory networks. 135 H . Simulated networks of interacting deficits propagated across the lifespan recapitulate observed dynamics of frailty and mortality (filled circles indicate damaged nodes). 136

The complex systems approach is ultimately a paradigm that reflects what we understand about organismal evolution and function, and major advances can be made by simply adopting this perspective. Indeed, many of the studies in Fig. 2 rely more on a complex systems perspective than on explicit complex systems methods. For example, more than 70 years ago Harman’s free radical theory of aging proposed that organisms age because cells accumulate free radical damage over time 27 . However a number of experiments have since demonstrated that free radicals have important signaling roles that are essential for survival, and only when in great excess do they negatively affect cell and organismal survival 28 , 29 ( Fig. 1 ). Standard methods showed that intermediate levels of both antioxidants and free radicals are optimal and are therefore tightly regulated 30 . This fits redox balance neatly into the hormesis paradigm 31 , which relies on feedback loops and homeostasis/dynamic equilibrium, both characteristics of complex systems. We see this repeatedly: the units we study (molecules, pathways, cells, organs) are part of a larger system, and their behavior cannot be fully understood outside their interactions with its other units and of the state and dynamics of the system as a whole . Each element of the system, such as a metabolite or a protein, has multiple biological effects, which is incompatible with an assumption of simple pairwise interactions between molecules. Rather, biology is an ensemble of signaling pathways with a collective “voice” that results from their combined interactions. During aging, the state of equilibrium of this complex system evolves through different levels of relative stability until homeostasis is no longer possible and the organism dies.

## Organisms as complex systems

Complex systems can be as diverse as ecosystems, economies, traffic systems, and even the internet 32 – 34 , but are often surprisingly similar in their characteristics and behavior. Core hallmarks of complex systems include: (1) networks of interacting elements (e.g. interactions among molecules in key aging pathways such as hypoxia-inducible factor (HIF)-1, AMP-activated protein kinase (AMPK), mechanistic target of rapamycin (mTOR), sirtuins, insulin-like growth factor (IGF)-1R, and Forkhead box O (FOXO) 35 ; also see Fig. 2C , E , and H ), (2) feedback/feedforward loops (e.g. adaptive loops such as blood pressure regulation 36 and maladaptive or runaway loops such as cellular senescence increasing the senescence-associated secretory phenotype (SASP), which increases cellular senescence through paracrine signalling 37 , 38 ; also see Fig. 2D ), (3) a multiscale or modular hierarchical structure (e.g. organelles, nested in cells nested within tissues nested within organs, together with how damage propagates up, down, or across such structures during aging 39 , 40 ), (4) nonlinear dynamics (e.g. accelerating decline in multiple systems at the end of life 41 ; see also Fig. 2A , C , and F ), and (5) emergent properties , which are properties of a system that cannot be directly or additively inferred by examining its component parts (e.g. cognitive decline or loss of mobility cannot be understood simply as the sum of multiple aging cells) ( Fig. 2A , B , D , F ).

There can be little doubt that both organisms and their subsystems (e.g. cells) behave as complex systems 42 , 43 ( Box 1 ), but, despite some key studies 44 – 46 , the literature on organisms as complex systems is not yet fully integrated into current biological research practice. A starting point, as Theodosius Dobzhansky famously said, is that “Nothing in biology makes sense except in the light of evolution.” 47 Unlike in most other complex systems, natural selection has fine-tuned biological complex systems over billions of years, generating biological software for “life maintenance,” at least into adulthood ( Box 1 ). As such, organisms are not random collections of interacting molecules, but are highly optimized fitness-maximizing systems with redundancy, flexibility, and resilience 42 . A crucial aspect of such fitness is the ability to maintain a state of dynamic equilibrium 21 , which encompasses homeostasis, homeodynamics, allostasis, robustness, and resilience: can the organism maintain, adjust, and if perturbed return to whatever state is currently best for it 48 – 52 ? Aging is thus a set of processes that occur within a complex system: in interacting networks structured by selection to maintain dynamic equilibrium, yet eventually failing to do so. Accordingly, we could add that “Nothing in aging biology makes sense except in the light of dynamic equilibrium,” and conclude that we must eventually understand the interplay between evolution and dynamic equilibrium to fully understand aging.

### Box 1: Organisms as complex systems.

Living systems share many properties with other complex systems 136 , including network dynamics, emergence, hierarchical organization, and attractor states. However, they also have unique properties that are key to understanding aging biology:

- Optimized for evolutionary fitness . Living systems have been highly optimized by evolutionary processes over millions of years. This optimization has generated structures and behaviors distinct from less-optimized complex systems such as economies or climate.

Optimized for evolutionary fitness . Living systems have been highly optimized by evolutionary processes over millions of years. This optimization has generated structures and behaviors distinct from less-optimized complex systems such as economies or climate.

- Components have dual roles as effectors and as information . Biological networks are composed of molecules that both perform a function and signal to the rest of the system. For example, ATP serves a function as energy, but also as information, inhibiting pyruvate kinase in the pathway that forms it 138 . This dual role is rare in other complex systems. Biological networks are thus also information systems, and information flow is important.

Components have dual roles as effectors and as information . Biological networks are composed of molecules that both perform a function and signal to the rest of the system. For example, ATP serves a function as energy, but also as information, inhibiting pyruvate kinase in the pathway that forms it 138 . This dual role is rare in other complex systems. Biological networks are thus also information systems, and information flow is important.

- Trade-offs . Highly optimized complex systems, such as living systems, are forced into trade-offs to maintain robustness at the expense of either resource use, performance, or control 137 .

Trade-offs . Highly optimized complex systems, such as living systems, are forced into trade-offs to maintain robustness at the expense of either resource use, performance, or control 137 .

- Plasticity . Living systems adapt to changing environments and function in a variety of contexts (day/night, summer/winter, feeding/starvation), and selection has developed multiple systems that allow such plasticity at different scales.

Plasticity . Living systems adapt to changing environments and function in a variety of contexts (day/night, summer/winter, feeding/starvation), and selection has developed multiple systems that allow such plasticity at different scales.

- Larger parts list . Evolutionary processes generate unparalleled diversity—a typical organism will have tens of thousands of proteins and hundreds of thousands of splicing variants that control an even greater variety of metabolites.

Larger parts list . Evolutionary processes generate unparalleled diversity—a typical organism will have tens of thousands of proteins and hundreds of thousands of splicing variants that control an even greater variety of metabolites.

- Complex hierarchy. The parts list, though large, is smaller than expected based on functional complexity. Many layers of biological organization/interactions are still being discovered, 139 and the standard biological hierarchy (molecules, organelles, cells, tissues, organs, organ systems, organism) is only one of several parallel, interacting structures ( Box 1 Fig .). These hierarchies interact over various temporal and spatial scales during aging.

Complex hierarchy. The parts list, though large, is smaller than expected based on functional complexity. Many layers of biological organization/interactions are still being discovered, 139 and the standard biological hierarchy (molecules, organelles, cells, tissues, organs, organ systems, organism) is only one of several parallel, interacting structures ( Box 1 Fig .). These hierarchies interact over various temporal and spatial scales during aging.

- Functionality of attractor states. Attractor states are discrete states of complex systems to which the system converges, as exemplified by canalization and cell fates 140 , 141 . For example, cellular senescence is a relatively discrete state, an alternative to being a healthy cell or to apoptosis. Senescence is thus an attractor state, with many intermediate states within its “attractor basin.” Once an intermediate state is reached, the cell relatively quickly converges toward full senescence 142 . While attractor states also exist in undirected complex systems, in biological systems they are generally functional, corresponding to the adaptive needs of the organism (above). Functional non-discrete states (“attractor gradients”) exist as well (e.g. inflamm-aging 131 ).

Functionality of attractor states. Attractor states are discrete states of complex systems to which the system converges, as exemplified by canalization and cell fates 140 , 141 . For example, cellular senescence is a relatively discrete state, an alternative to being a healthy cell or to apoptosis. Senescence is thus an attractor state, with many intermediate states within its “attractor basin.” Once an intermediate state is reached, the cell relatively quickly converges toward full senescence 142 . While attractor states also exist in undirected complex systems, in biological systems they are generally functional, corresponding to the adaptive needs of the organism (above). Functional non-discrete states (“attractor gradients”) exist as well (e.g. inflamm-aging 131 ).

- Sparse data . Even with the advent of -omics technologies, we are a long way from having a full map of most biological systems 62 , much less being able to measure them simultaneously. Many biological pathways have yet to be discovered!

Sparse data . Even with the advent of -omics technologies, we are a long way from having a full map of most biological systems 62 , much less being able to measure them simultaneously. Many biological pathways have yet to be discovered!

#### Box 1 Fig.

Parallel biological hierarchies.

## Emergence: Understanding the interplay between different scales of organization in aging

### What is Emergence?

Geriatricians are intimately familiar with frailty, falls, and delirium, three phenomena that are clinically important but that do not have simple underlying causal pathways 41 , 53 . Numerous interventions have nevertheless been identified to prevent, treat, or manage them – notably complex or multimodal interventions. All three conditions are classic examples of emergent properties , properties of a system that cannot be understood by simply combining lower-scale features of the system 54 . In the case of frailty, for example, a relatively coherent phenotype emerges from underlying contributing processes, even though not all individuals with those underlying processes will become frail 50 .

### Canalization and emergence

One common way that emergence arises is through canalization ( Box 1 ), the tendency of the system to converge toward one of a limited number of discrete states. A striking example of canalization is the finding of two distinct cell fates in yeast aging ( Fig. 2D ). Yeast replicative aging is a genetically tractable model that encompasses many conserved hallmarks of aging, such as genomic instability, loss of proteostasis, reactive oxygen species, and mitochondrial dysfunction 55 . These damage and stress factors were long studied independently and implicitly assumed to contribute more-or-less additively to the physiological declines and death of aged cells. When studied together by microfluidics coupled with time-lapse microscopy, isogenic BY4741 and W303 yeast cells show two different forms of aging: one with decreased ribosomal DNA (rDNA) silencing and nucleolar decline (Mode 1), and the second with heme depletion and mitochondrial decline (Mode 2) 56 – 58 . Intriguingly, the aging trajectories of Mode 1 and Mode 2 cells, quantified from molecular and cellular changes, are mutually exclusive. Distinct ending states correspond to discrete attractor states within complex systems theory. This canalization view of yeast aging nicely complements and extends population-level analyses showing that caloric restriction extends lifespan via various parallel pathways 59 . We anticipate that this dynamic, stochastic view of aging will open up strategies to rationally rewire gene networks and reprogram aging dynamics more effectively and robustly than simple gene deletions or overexpression.

Canalization and emergence often arise because biological networks can achieve robustness through redundancy, and so become buffered against perturbations – they are able to maintain a dynamic functional stability even when environmental or internal conditions change 21 , 60 , 61 . This buffering often means that the same functional result can be achieved by multiple alternative pathways, strategies, or system states. For example, because of the effect of androgens, men often have higher muscle strength than women and rely on peak strength to optimize gait performance, while women more often rely on optimization and refinement of the motor program 62 . Furthermore, during skeletal muscle aging, impaired chaperone-mediated autophagy appears to be compensated by upregulation of macro-autophagy 63 . A growing list of examples from diverse hierarchical scales suggest that, in the context of aging, alternative physiological and biochemical strategies are routinely employed to compensate for deficits, but that these “compensatory strategies” may be less efficient or effective.

### Emergence, hierarchical structure, and their characterization

Frailty, inflamm-aging, and yeast cell fates are examples of how core aspects of aging emerge at different scales of organization. Furthermore, mechanisms can emerge at higher scales (e.g. tooth wear 64 ) or can have effects from higher scales to lower scales (e.g. impacts of psychological stress on telomere length 65 ). A long-term goal in aging biology research should be a multi-scale mapping of emergent aging phenomena and mechanisms at each scale, and how they influence each other. For example, Kuo et al. 61 recently proposed that functional aspects of human aging (e.g. declines in cognition) can be mapped to changes in phenotype during aging, which in turn can be mapped to basic biological processes. Whereas traditional approaches have often examined inter-scale relationships between one or two factors at a time 66 , the complex systems approach emphasizes the need for more integrative models. A good example is the maintenance of immune function during aging. The common conception that immune function declines with age is based on observations such as thymic involution, decreased production of naïve T cells, and impaired antigen presentation by dendritic cells 67 . However, at a functional level, otherwise healthy older adults generally mount sufficient immune responses to infections; further, when properly formulated, most vaccines can be just as effective in older adults, including for SARS-CoV-2 68 – 70 . Accordingly, there is no good one-by-one mapping between individual changes in the immune system with age and overall immune system functionality: overall functionality appears to be largely buffered. Appropriate understanding of how lower-scale changes percolate up to higher-scale effects will thus require complex systems approaches such as simulations, modeling, and high-dimensional analyses, all integrated with targeted experimental approaches tailored to this framework.

Discrete system states, such as cell fates or phenotypic frailty 66 , or continuous system states, such as inflamm-aging or metabolic syndrome 71 , reflect attractor basins or gradients as organizing biological principles that may be key to understanding aging. An intuitive analogy is that, driving past a cornfield, the corn can appear to be randomly planted until one sees the structure of the rows. When applied with a complex systems perspective, standard statistical/bioinformatics tools such as principal components analysis (PCA) 72 , t-distributed stochastic neighbor embedding (t-SNE) 73 , and cluster analysis 74 can uncover structure and become tools for simplification. Many such attractor structures are yet to be identified 72 . This framework of defining emergent phenomena could help make major progress on longstanding challenges in aging research. For example, Fig. 3 shows what this might look like in the case of Alzheimer’s Disease (AD) and related dementias, and shows how AD could be regarded as an emergent phenomenon akin to frailty or delirium rather than as a direct product of pathways such as amyloid-β. Additionally, studying whether frailty is an attractor state or an attractor gradient could help to resolve the ongoing debate on phenotypic versus deficit accumulation definitions of frailty 76 .

#### Fig. 3. Multi-scale causality: the example of Alzheimer’s Disease (AD).

Dementia provides one illustration of how the science of complex systems can help us better understand dementia’s biological processes. First, healthy brain function can be viewed as an emergent property of a complex system, requiring interactions across multiple scales from neurons to networks to social and environmental components, while disease (in this case dementia) arises from the breakdown of these interacting components. Thus, dementia may result from the loss of complex interactions among determinants of healthy cognitive function operating on different scales in time or space. This includes the breakdown of components shown here, including at a cellular scale (interactions among neuroinflammation, the immune context, and the accumulation of Amyloid and Tau that disrupts neuronal integrity); at a tissue scale (brain atrophy); at a person-scale (decreased sleep, reduced physical activity, depression, and cardiovascular risk factors); and at a societal scale (social isolation, environmental toxins, and other influences) 137 . The complex nature of healthy function enables compensation and resiliency, which protects against cognitive decline until the loss of complexity reaches a threshold at which overt disease and disability emerge. This AD model is an example of the hierarchical principles in the Box 1 Fig , but remains speculative.

## Resilience and critical transitions: legacies from theoretical ecology

The dynamics, and in particular the resilience, of complex systems is a fundamental problem of many disciplines. In system dynamics, resilience is measured by the capability and the rate at which a system converges to or departs from its equilibrium after a disturbance. Ecology has been influential in this field with the study of the network properties conferring resilience. May 77 – 79 and others 74 proposed that resilience decreases with network complexity (size, number of connections between nodes, and interaction strength) but that regular and organized features such as the existence of modules buffers the spread and impacts of perturbations. May’s theory is however limited because it applies to deterministic systems that are only very rarely disturbed, while in nature stochastic variations in the environment keep the system moving out of equilibrium. A stochastic theory of resilience was therefore proposed 79 , used as the backbone of critical transition theory 80 . Instead of looking at the asymptotic behavior of the system, this theory investigates the distribution of the system around equilibrium. The variance and temporal autocorrelation of time series are expected to increase as resilience decreases.

These insights from ecological systems provide a useful intuition to understand aging. If physiological systems are networks of interacting elements, then we can apply stochastic resilience theory to interpret dynamics of a whole suite of biological markers with aging. A key feature providing resilience to interacting networks is self-regulation within modules, while interactions among them might decrease resilience (but see 81 – 85 ). One could therefore ask how these two fundamental quantities change during aging. In particular, the variance of individual markers and the temporal covariances among them are expected to increase with age. Theory also proposes that a sudden increase in these properties can be used to anticipate critical changes in the state of the system.

Resilience and critical transitions are indeed both gaining increasing attention in the aging literature 85 , 86 . The formal definition from ecology agrees well with common conceptions of resilience in the aging literature, and allows us to build on the stressor-response paradigm. The literature on frailty and resilience hypothesizes that deleterious changes in homeostatic mechanisms may be hidden in the absence of external stressors such as infection, injury, or organ-system-based illness. Consequently, the frail and non-frail may differ more in how they respond dynamically to stressors than in their baseline status 86 , 87 . Varadhan 86 proposed a dynamical systems modeling approach, based on the stimulus-response experimental paradigm, to study loss of resilience associated with frailty. This approach successfully distinguished older frail and non-frail women in the Women’s Health and Aging Study by response to various physiological stimuli 87 , 88 . Similar approaches to resilience have been developed in mouse models 85 , 89 .

Critical transitions are abrupt changes in the state of a complex system, often toward collapse. While simpler systems often show linear changes in function or state, complex systems often have the internal buffering mechanisms mentioned above that help to maintain function such that any crash occurs suddenly. Predicting critical transitions usually requires detailed time series data but not experimental intervention, and can be quite powerful. For example, resilience in postural balance and self-rated health are associated with successful aging and protection against frailty 84 , 89 , and early warning signs of critical transitions can strongly predict mortality and frailty in hemodialysis patients 85 , 90 . Current work has barely scratched the surface of what paradigms of resilience and critical transitions might teach us about how ensembles of underlying mechanisms collectively wear down internal buffering mechanisms during aging.

## Networks

An important characteristic of many biological complex systems is their organization into networks of interacting molecules, neurons, tissues, and so forth. Network science is relatively well developed, with early applications in social networks and traffic systems 91 , and is also being applied to biological networks 92 , 93 . A challenge in biology has been the enormous number of molecules and the difficulty in fully mapping all the potential interactions, but large-scale experiments to generate protein-protein interaction networks are making headway 94 . We first discuss some theoretical implications of networks for aging, and then discuss approaches to studying them.

### Information flow and multi-causality in networks

Biological systems can be considered as information systems ( Box 1 ). Most biological molecules have multiple downstream targets, meaning they represent information that the biological system incorporates. Because biological regulatory networks are fine-tuned by natural selection to optimize dynamic equilibrium, internal decisions of the network – such as how much ATP to produce, or how inflamed to get – need to incorporate as much relevant information as possible. In order to do this successfully, networks have evolved specific structures that allow the system to synthesize large numbers of inputs, make an informed decision, and then subsequently regulate large numbers of outputs, while still maintaining evolvability 96 . One such information structure is a “bowtie” 95 , 96 , with fewer components in the middle where the decision is made than inputs or outputs ( Fig. 4 ). Having few intermediate pathways is known as “degeneracy,” in the sense that each pathway serves multiple functions. While actual biological pathways are usually more complex, from a schematic and information-theory perspective the bowtie motif recurs often, including with canonical aging pathways, which coordinate an array of signals related to energy metabolism 97 . The example in Fig. 4 shows a qualitative representation of how selected extrinsic and intrinsic factors influence multiple aging-related pathways that interact to regulate multiple aging-related mechanisms, as well as other processes 35 , 98 , 99 .

#### Fig. 4. Bowtie structure of aging pathways.

Numerous upstream signals (pink) are integrated via a limited number of intermediate pathways (blue) to simultaneously adjust multiple downstream outputs (green) in a coordinated fashion. Many of the downstream components are related to aging, and the result is that this network fine-tunes many molecular aspects of aging. This is a computationally efficient way to optimize many outputs simultaneously, similar to a neural network autoencoder. This representation is qualitative: inputs and outputs are not exhaustively listed, and the actual structure of pathways is a bit more complicated (e.g., interactions among inputs and among outputs). Adapted from 130 ; see also 131 .

A conventional view of these pathways observes how they influence aging/lifespan, without asking why the network is structured this way. Bowties and similar structures explain why information from multiple pathways must be integrated for the network to take an appropriate “decision.” Indeed, multiple pathways integrate to make multiple decisions in parallel. For example, inflammation both activates and is regulated by the mTOR pathway. At the cell scale in fibroblast-like synviocytes, for example, tumor necrosis factor (TNF) senses environmental gradients and activates mTOR, which shifts inflammation from NF-κB pathways to STAT1 pathways 100 . In rats at the organism and tissue scale, lipopolysaccharide-induced inflammation activates mTOR and NF-κB pathways 101 . Likewise, sirtuins (notably SIRT1) are both mediated by inflammation and in turn control it, with SIRT1 activating TNF-α and NF-κB during sepsis 102 . This perspective may explain findings that are otherwise hard to explain: (1) findings of “causality” or “control” in signaling pathways are often highly dependent on the cell type, organism, and experimental conditions; (2) bidirectional feedback loops, i.e., inflammation → X → inflammation; (3) inflammation affects multiple pathways; and (4) multiple pathways affect inflammation. Accordingly, it is hard to predict how interventions might affect inflammation, and the answer may vary across time scales.

The same pathways that are implicated in inflammation are also implicated in regulating oxidative stress, cancer, reproduction, and metabolism. This is a natural consequence of the network’s degeneracy and its integration of information to optimize dynamic equilibrium. This implies that we will not always succeed in elucidating molecular pathways by studying them one at a time: inflammatory responses are the result of a balance of numerous inputs filtered through multiple pathways, and the role of each thus depends on all the others simultaneously. In this context, traditional notions of causality break down 103 : when causality is sufficiently circular or contingent, it no longer makes sense to claim that A causes B. For example, depending on their cellular context, calpains may either activate caspase 3, leading to apoptosis, or degrade caspase 3, preventing apoptosis 104 . At a more macro level, various types of dietary restriction impact various pathways, which interact to coordinate responses that impact longevity 105 . In this case the question is no longer, “How can we intervene in pathway X to regulate lifespan?” but rather, “How do pathways X, Y, and Z coordinate to affect longevity-related mechanisms, and are there ways to optimize jointly to create broad health benefits, adapted as needed to the underlying genotype and state of the individual?” This implies a more subtle, complex systems notion of causality, and is one of the key actionable insights in aging research from complex systems theory: a traditional perspective suggests that single-molecule interventions will be found that substantially slow aging, and indeed many researchers are pursuing such approaches. A complex systems perspective emphasizes that there are high-dimensional trade-offs the system is balancing, and that interventions that seem to have benefits for one or several aspects of aging are likely either to have costs elsewhere, or to have effects that are highly dependent on conditions. For example, several canonical anti-aging interventions have shown countervailing effects on various age-sensitive phenotypes 106 . These kinds of considerations may explain why it is so hard to generalize successful interventions in animal models (AD 107 , anti-aging 108 – 110 ) into humans: context is crucial for understanding the impact of an intervention. Appropriate modeling combined with experimentation, however, might elucidate multi-modal interventions that dynamically optimize aging processes with minimal side effects 98 .

### Methods to map and organize biological networks

Direct dynamical systems modeling is feasible when the number of pathways or variables being integrated is small. However, explicit models of complex networks in aging biology are still far from feasible in omic- based approaches with thousands or even millions of distinct variables. Luckily, the redundancy and interconnectedness of biological networks noted above mean that higher-order patterns can be generated through emergence; these higher-order patterns can then be quantified. Unsupervised graph-based approaches are one method for accomplishing this. They transform similarity or connectedness of nodes in a network into an adjacency or correlation matrix. Various methods can then be applied to glean biological insight from these matrices, such as clustering algorithms to group nodes into clusters or modules. One example of this is a method called Weighted Gene Correlation Network Analysis (WGCNA) 111 , which performs hierarchical clustering on a transformed adjacency matrix. In WGCNA, after modules are identified, the components of each can be combined into a single value called an ‘eigengene’, allowing the testing of associations between a whole network of genes and an outcome. Recently, WGCNA was applied to CpG methylation data to identify conserved epigenetic aging modules across tissues 112 , showing that module-scale information is more relevant than CpG-scale information. Non-linear alternatives to WCGNA also exist. Manifold learning has been widely used in popular single-cell visualization tools, such as t-SNE 113 , UMAP 113 , and PHATE 114 . For instance, PHATE can be extended to identify novel trajectories that cells take during differentiation using single-cell RNA-seq data 114 . These network tools offer exciting opportunities for studying complex dynamics of biological entities.

### Computational dynamical modeling

Computational dynamic models can be used to simulate key aspects of network behavior, at scales ranging from cellular/molecular to the broad health state of an organism. On the cellular scale, the mathematized MARS (mitochondria, aberrant proteins, radicals, and scavengers) model describes the breakdown of cellular homeostasis in a networked approach 114 – 116 . Similarly, the effects of mitochondrial dysfunction on key energy-stress signaling sensors such as AMPK, PTEN and sirtuins have been modelled 115 , revealing a conflict between immediate survival and long-term cellular maintenance. More complete mechanistic models are emerging for limited, well-characterized networks 118 , and will continue to improve in both breadth and mechanistic detail.

Top-down computational models with discrete health states interacting with simple explicit networks 116 – 118 have demonstrated how population-level measures such as survival curves can be generated from conceptually simple models of damage propagation within a complex system. While these models can be trained with detailed cross-sectional data to describe specific health measurements 119 , they are not well suited to model continuous-valued experimental data. For electrophysiological measurements, dynamical causal modelling (DCM) makes similar simplifications 120 . Recent advances in machine learning (ML) have allowed general dynamics of continuous longitudinal data to be modelled by deep neural networks for more than 29 covariants 121 . Ultimately, we are interested in fundamental questions of aging at the organismal scale, and computational models will be needed to tie between scales, like risers tying steps together into a staircase. Pragmatically, this multiscale approach can start where the good data lies. This is the `middle-out’ strategy of systems biology 122 , 123 .

## The way forward

Complex systems approaches will lead naturally to a more formal and generalizable understanding of aging. Molecular-scale changes during aging occur not in isolation but within ensembles of interacting components, allowing for the emergence of collective processes. This challenges traditional notions of causality: Aging is not necessarily traceable to discrete molecular/cellular processes, but could emerge from breakdowns in the interactions of many processes within and across organizational scales. Such breakdowns might arise from: (1) problems with information flow in the networks, impeding the organism’s ability to optimize regulation; (2) compensatory strategies, features of network robustness where a suboptimal regulatory strategy is adopted to mitigate one problem, but may create others; and (3) from trade-offs between robustness and other key features such as function or resource use over evolutionary timescales, including trade-offs between cancer protection and functional integrity. These principles may apply to aging biology broadly, but also to sub-phenomena such as cognitive decline and inflamm-aging.

A complex systems perspective will accelerate progress in the field not just methodologically, but also conceptually, leading us to ask questions about systems, networks, and emergence that complement and integrate findings on components, pathways, and discrete mechanisms. It also holds substantial potential to explain one of the key features of aging: its heterogeneity. While most research on aging naturally focuses on what is common or universal, a complex systems framework lends itself to explaining why aging can differ so much across individuals, populations, and species. This heterogeneity underlies intrinsic predictive uncertainty in aging processes and is crucial to understand if we wish interventions to be effective and safe for diverse populations.

A complex systems perspective leads to several actionable insights for the field, notably:

- Identify and study emergent processes at intermediate biological scales . Use of -omics data should be guided by the perspective that the countless biological molecules are not independent data points but windows into functional processes at higher scales of biological organization, many of which have yet to be identified. The methods mentioned above, when applied thoughtfully, can help identify such processes and study them as they relate to aging and as they change in different contexts.

Identify and study emergent processes at intermediate biological scales . Use of -omics data should be guided by the perspective that the countless biological molecules are not independent data points but windows into functional processes at higher scales of biological organization, many of which have yet to be identified. The methods mentioned above, when applied thoughtfully, can help identify such processes and study them as they relate to aging and as they change in different contexts.

- Consider the joint effects of multiple aging processes . In particular, consider (a) how various aging processes may interact with each other via networks of effects, (b) how there may be trade-offs among different aging processes, (c) how effects may propagate up or down scales of hierarchical organization, and (d) how buffering may or may not mitigate the impacts of individual mechanisms, and how individual mechanisms or damage profiles may wear down global buffering. This may help us finally untangle the relationship between aging and disease.

Consider the joint effects of multiple aging processes . In particular, consider (a) how various aging processes may interact with each other via networks of effects, (b) how there may be trade-offs among different aging processes, (c) how effects may propagate up or down scales of hierarchical organization, and (d) how buffering may or may not mitigate the impacts of individual mechanisms, and how individual mechanisms or damage profiles may wear down global buffering. This may help us finally untangle the relationship between aging and disease.

- Develop novel approaches to quantifying resilience, buffering, critical transitions, and information flow . Pathway-based biomarkers may be less actionable because they risk ignoring synergies, antagonisms, and correlated effects among pathways. Global metrics of system state are thus needed, and these are likely to be based on system dynamics and interactions across components. Such approaches are in their infancy.

Develop novel approaches to quantifying resilience, buffering, critical transitions, and information flow . Pathway-based biomarkers may be less actionable because they risk ignoring synergies, antagonisms, and correlated effects among pathways. Global metrics of system state are thus needed, and these are likely to be based on system dynamics and interactions across components. Such approaches are in their infancy.

- Integrate experimental approaches with modeling and theory . Many bench biologists and theoreticians should continue the trend toward integration not just of big data, but also of simulations and mathematical models that help contextualize experimental findings within and across species, and in the context of medical intervention.

Integrate experimental approaches with modeling and theory . Many bench biologists and theoreticians should continue the trend toward integration not just of big data, but also of simulations and mathematical models that help contextualize experimental findings within and across species, and in the context of medical intervention.

- Accelerate collection of more complex data . Current trends toward big data 124 , 125 should explicitly attempt not just to maximize data quantity, but to simultaneously collect data on as many as possible of (a) interaction networks; (b) dynamic time series data; (c) stimulus-response or perturbation experiments; and (d) cross-scale effects. Key insights will come from integrating across these data types.

Accelerate collection of more complex data . Current trends toward big data 124 , 125 should explicitly attempt not just to maximize data quantity, but to simultaneously collect data on as many as possible of (a) interaction networks; (b) dynamic time series data; (c) stimulus-response or perturbation experiments; and (d) cross-scale effects. Key insights will come from integrating across these data types.

- Develop multi-modal interventions that target systemic effects rather than individual molecules 98 . Targeting individual pathways or molecules risks playing whack-a-mole with aging-related processes. Lifestyle interventions or combination lifestyle/pharmaceutical interventions are particularly promising as more holistic approaches, and might eventually be highly personalized based on the metrics of underlying system state mentioned above, which could serve as surrogate endpoints in trials.

Develop multi-modal interventions that target systemic effects rather than individual molecules 98 . Targeting individual pathways or molecules risks playing whack-a-mole with aging-related processes. Lifestyle interventions or combination lifestyle/pharmaceutical interventions are particularly promising as more holistic approaches, and might eventually be highly personalized based on the metrics of underlying system state mentioned above, which could serve as surrogate endpoints in trials.

Many of these insights are already starting to be applied but could be accelerated. To do so, we may also need more coordination of the research effort through centralized databases, collaborative networks, and structured calls from funders to establish teams.

## Perspectives and Conclusions

While we are far from the first to link complex systems ideas to aging 13 , 41 , 61 , 126 – 130 , aging biology research has arrived in a position similar to ecology fifty years ago and is starting to integrate complex systems perspectives into all types of research. Mechanistic, reductionist research has provided profound insights – identification of key pathways, genes, mechanisms, and processes. However, in the absence of a clear framework to integrate these insights, researchers are increasingly feeling compelled to break out of mechanistic siloes (e.g., protein homeostasis, DNA damage, inflamm-aging, telomeres). Going forward, reductionist and complex systems approaches will need to work hand-in-hand to elucidate the ecosystem of interacting aging processes. Fortunately, appropriate methods are beginning to arrive, and numerous studies show that their application changes both our questions and our conclusions 13 , 58 , 84 , 117 , 119 , 131 , 132 . The shift toward complex systems thinking is well underway. Our hope is that this article will provide a common framework to accelerate this process and highlight the tools and perspectives available so that theoretical, clinical, quantitative, and bench scientists reach out to complementary experts and, through collaboration, integrate the diverse knowledge in our field to better respond to the challenges aging presents for science and society.

## Acknowledgments

We thank the International Conference on Complex Systems (2020) for sponsoring a workshop that led to this publication, under the guidance of Elena Naumova. We thank Judith Campisi and Matt Kaeberlein for comments on the manuscript, and Véronique Legault for help creating figures. AAC is a senior research scholar supported by the Fonds de recherche du Québec - Santé . This work was supported by the National Science and Engineering Research Council Grant # RGPIN-2018-06096 to AAC and # RGPIN-2019-05888 to ADR, Canadian Institutes of Health Research Grant #153011 to AAC, National Institutes of Health R01AG056440 to NH, R01GM111458 to NH, and R01AG068112 to NH. MOR is supported by research grants on complexity science for this work from the Dutch Research Council NWO (Grants Compl21COV.001 and 645.003.002) and Netherlands Organisation for Health Research and Development (ZonMw Grant no 09120012010063). AK is supported by the Cell2Society Aging Research Network - A Drexel Research Excellence Initiative.

## Footnotes

Competing Interests

AAC is CEO and founder at Oken Health.

## References

- 1. Jones OR, Scheuerlein A, Salguero-Gomez R, Camarda CG, Schaible R, Casper BB
et al. 
Diversity of ageing across the tree of life. Nature
2014; 505: 169–173. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 2. Odum EP. The strategy of ecosystem development. Science
1969; 164: 262–270. [ DOI ] [ PubMed ] [ Google Scholar ]

- 3. May RM. Qualitative stability in model ecosystems. Ecology
1973; 54: 638–641. [ Google Scholar ]

- 4. May RM. Biological populations with nonoverlapping generations: stable points, stable cycles, and chaos. Science
1974; 186: 645–647. [ DOI ] [ PubMed ] [ Google Scholar ]

- 5. May RM. Stability in model ecosystems. The Proceedings of the Ecological Society of Australia
1971; 6: 18–56. [ Google Scholar ]

- 6. Clark TJ, Hebblewhite M. Predator control may not increase ungulate populations in the future: A formal meta‐analysis. J Appl Ecol
2021; 58: 812–824. [ Google Scholar ]

- 7. Ives AR. Measuring Resilience in Stochastic Systems. Ecol Monogr
1995; 65: 217–233. [ Google Scholar ]

- 8. Scheffer M, Bascompte J, Brock WA, Brovkin V, Carpenter SR, Dakos V
et al. 
Early-warning signals for critical transitions. Nature
2009; 461: 53–59. [ DOI ] [ PubMed ] [ Google Scholar ]

- 9. Filotas E, Parrott L, Burton PJ, Chazdon RL, Coates KD, Coll L
et al. 
Viewing forests through the lens of complex systems science. Ecosphere
2014; 5: art1. [ Google Scholar ]

- 10. Anderson CNK, Hsieh C-H, Sandin SA, Hewitt R, Hollowed A, Beddington J
et al. 
Why fishing magnifies fluctuations in fish abundance. Nature
2008; 452: 835–839. [ DOI ] [ PubMed ] [ Google Scholar ]

- 11. Medvedev ZA. An attempt at a rational classification of theories of ageing. Biol Rev Camb Philos Soc
1990; 65: 375–398. [ DOI ] [ PubMed ] [ Google Scholar ]

- 12. Kowald A, Kirkwood TBL. A network theory of ageing: the interactions of defective mitochondria, aberrant proteins, free radicals and scavengers in the ageing process. Mutat Res/DNAging
1996; 316: 209–236. [ DOI ] [ PubMed ] [ Google Scholar ]

- 13. Lipsitz LA, Goldberger AL. Loss of “complexity” and aging: potential applications of fractals and chaos theory to senescence. JAMA
1992; 267: 1806–1809. [ PubMed ] [ Google Scholar ]

- 14. Williams GC. Pleiotropy, natural selection and the evolution of senescence. Evolution
1957; 11: 398–411. [ Google Scholar ]

- 15. Kirkwood TBL. Understanding the odd science of aging. Cell
2005; 120: 437–447. [ DOI ] [ PubMed ] [ Google Scholar ]

- 16. López-Otín C, Blasco MA, Partridge L, Serrano M, Kroemer G, Lopez-Otin C
et al. 
The hallmarks of aging. Cell
2013; 153: 1194–1217. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 17. Kennedy BK, Berger SL, Brunet A, Campisi J, Cuervo AM, Epel ES
et al. 
Geroscience: linking aging to chronic disease. Cell
2014; 159: 709–713. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 18. Gems D, de Magalhães JP. The hoverfly and the wasp: A critique of the hallmarks of aging as a paradigm. 2021. doi: 10.20944/preprints202105.0310.v1. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 19. Cohen AA, Kennedy B, Anglas U, Bronikowski A, Deelen J, Dufour F
et al. 
Lack of consensus on an aging biology paradigm? A global survey reveals an agreement to disagree, and the need for an interdisciplinary framework. Mech Ageing Dev
2020. doi: 10.1016/j.mad.2020.111316. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 20. Lemoine M
Defining aging. Biol Philos
2020; 35: 46. [ Google Scholar ]

- 21. Lipsitz LA. Dynamics of stability: the physiologic basis of functional health and frailty. J Gerontol A Biol Sci Med Sci
2002; 57: B115–25. [ DOI ] [ PubMed ] [ Google Scholar ]

- 22. Ma Y, Zhou J, Kavousi M, Lipsitz LA, Mattace-Raso F, Westerhof BE
et al. 
Lower complexity and higher variability in beat-to-beat systolic blood pressure are associated with elevated long-term risk of dementia: The Rotterdam Study. Alzheimers Dement
2021. doi: 10.1002/alz.12288. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 23. Zhou J, Habtemariam D, Iloputaife I, Lipsitz LA, Manor B. The Complexity of Standing Postural Sway Associates with Future Falls in Community-Dwelling Older Adults: The MOBILIZE Boston Study. Sci Rep
2017; 7: 2924. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 24. Zhou J, Poole V, Wooten T, Lo O-Y, Iloputaife I, Manor B
et al. 
Multiscale Dynamics of Spontaneous Brain Activity Is Associated With Walking Speed in Older Adults. J Gerontol A Biol Sci Med Sci
2020; 75: 1566–1571. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 25. Manor B, Lipsitz LA, Wayne PM, Peng C-K, Li L. Complexity-based measures inform Tai Chi’s impact on standing postural control in older adults with peripheral neuropathy. BMC Complement Altern Med
2013; 13: 87. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 26. Lipsitz LA, Lough M, Niemi J, Travison T, Howlett H, Manor B. A shoe insole delivering subsensory vibratory noise improves balance and gait in healthy elderly people. Arch Phys Med Rehabil
2015; 96: 432–439. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 27. Barja G
Endogenous oxidative stress: relationship to aging, longevity and caloric restriction. Ageing Res Rev
2002; 1: 397–411. [ DOI ] [ PubMed ] [ Google Scholar ]

- 28. Van Remmen H, Ikeno Y, Hamilton M, Pahlavani M, Wolf N, Thorpe SR
et al. 
Life-long reduction in MnSOD activity results in increased DNA damage and higher incidence of cancer but does not accelerate aging. Physiol Genomics
2003; 16: 29–37. [ DOI ] [ PubMed ] [ Google Scholar ]

- 29. de Magalhaes JP, Church GM. Cells discover fire: Employing reactive oxygen species in developmentand consequences for aging. Exp Gerontol
2006. https://www.sciencedirect.com/science/article/pii/S0531556505002032?casa_token=5Cu6jgdBuC4AAAAA:XvCeNxVJ0VhCppO0-gI6_kP2JgixLiwqoj2nEBfwFxc2AZhDyFEfC-vWv083nm3ZtYIBA0raPG8 . [ DOI ] [ PubMed ] [ Google Scholar ]

- 30. Hekimi S, Lapointe J, Wen Y. Taking a “good” look at free radicals in the aging process. Trends Cell Biol
2011; 21: 569–576. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 31. Rattan SIS. Hormesis in aging. Ageing Res Rev
2008; 7: 63–78. [ DOI ] [ PubMed ] [ Google Scholar ]

- 32. Bar-yam Y
Dynamics Of Complex Systems. CRC Press, 2019. [ Google Scholar ]

- 33. May RM, Levin SA, Sugihara G. Complex systems: Ecology for bankers. Nature. 2008. doi: 10.1038/451893a. [ DOI ] [ PubMed ] [ Google Scholar ]

- 34. Ladyman J, Lambert J, Wiesner K. What is a complex system?
European Journal for Philosophy of Science. 2013; 3: 33–67. [ Google Scholar ]

- 35. Bitto A, Wang AM, Bennett CF, Kaeberlein M. Biochemical genetic pathways that modulate aging in multiple species. Cold Spring Harb Perspect Med
2015. doi: 10.1101/cshperspect.a025114. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 36. Javorka M, Czippelova B, Turianikova Z, Lazarova Z, Tonhajzerova I, Faes L. Causal analysis of short-term cardiovascular variability: state-dependent contribution of feedback and feedforward mechanisms. Med Biol Eng Comput
2017; 55: 179–190. [ DOI ] [ PubMed ] [ Google Scholar ]

- 37. Ren J-L, Pan J-S, Lu Y-P, Sun P, Han J. Inflammatory signaling and cellular senescence. Cell Signal
2009; 21: 378–383. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 38. Freund A, Orjalo AV, Desprez PY, Campisi J. Inflammatory networks during cellular senescence: causes and consequences. Trends in Molecular Medicine. 2010. doi: 10.1016/j.molmed.2010.03.003. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 39. West GB. The importance of quantitative systemic thinking in medicine. Lancet
2012; 379: 1551–1559. [ DOI ] [ PubMed ] [ Google Scholar ]

- 40. Kuo PL, Schrack JA, Shardell MD, Levine M, Moore AZ, An Y
et al. 
A roadmap to build a phenotypic metric of ageing: insights from the Baltimore Longitudinal Study of Aging. Journal of Internal Medicine. 2020. doi: 10.1111/joim.13024. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 41. Fried LP, Cohen AA, Xue Q-L, Walston J, Bandeen-Roche K, Varadhan R. The physical frailty syndrome as a transition from homeostatic symphony to cacophony. Nature Aging
2021; 1: 36–46. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 42. Csete ME, Doyle JC. Reverse engineering of biological complexity. Science
2002; 295: 1664–1669. [ DOI ] [ PubMed ] [ Google Scholar ]

- 43. Kitano H
Systems Biology: A Brief Overview. Science
2002; 295: 1662–1664. [ DOI ] [ PubMed ] [ Google Scholar ]

- 44. Kitano H
Computational systems biology. Nature
2002; 420: 206–210. [ DOI ] [ PubMed ] [ Google Scholar ]

- 45. Csete M, Doyle J. Bow ties, metabolism and disease. Trends Biotechnol
2004. doi: 10.1016/j.tibtech.2004.07.007. [ DOI ] [ PubMed ] [ Google Scholar ]

- 46. Ivanov PC, Liu KKL, Bartsch RP. Focus on the emerging new fields of Network Physiology and Network Medicine. New J Phys
2016; 18. doi: 10.1088/1367-2630/18/10/100201. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 47. Dobzhansky T
Nothing in Biology Makes Sense Except in the Light of Evolution. ambt
2013; 75: 87–91. [ Google Scholar ]

- 48. Cannon WB. The wisdom of the body. Am J Med Sci
1932; 184: 864. [ Google Scholar ]

- 49. Sterling P
Principles of allostasis: optimal design, predictive regulation, pathophysiology, and rational therapeutics. Allostasis, homeostasis, and the costs of physiological adaptation
2004; : 17–64. [ Google Scholar ]

- 50. Cohen AA, Martin LB, Wingfield JC, McWilliams SR, Dunne JA. Physiological regulatory networks: ecological roles and evolutionary constraints. Trends Ecol Evol
2012; 27: 428–435. [ DOI ] [ PubMed ] [ Google Scholar ]

- 51. Kitano H
Towards a theory of biological robustness. Mol Syst Biol
2007; 3: 137. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 52. Ukraintseva S, Yashin AI, Arbeev KG. Resilience Versus Robustness in Aging. J Gerontol A Biol Sci Med Sci
2016; 71: 1533–1534. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 53. Leveille SG, Kiel DP, Jones RN, Roman A, Hannan MT, Sorond FA
et al. 
The MOBILIZE Boston Study: design and methods of a prospective cohort study of novel risk factors for falls in an older population. BMC Geriatr
2008; 8: 16. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 54. Galatzer-Levy RM. Emergence. Psychoanalytic Inquiry
2002; 22: 708–727. [ Google Scholar ]

- 55. Janssens GE, Veenhoff LM. Evidence for the hallmarks of human aging in replicatively aging yeast. Microb Cell Fact
2016; 3: 263–274. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 56. Jin M, Li Y, O’Laughlin R, Bittihn P, Pillus L, Tsimring LS
et al. 
Divergent Aging of Isogenic Yeast Cells Revealed through Single-Cell Phenotypic Dynamics. Cell Syst
2019; 8: 242–253.e3. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 57. Li Y, Jin M, O’Laughlin R, Bittihn P, Tsimring LS, Pillus L
et al. 
Multigenerational silencing dynamics control cell aging. Proc Natl Acad Sci U S A
2017; 114: 11253–11258. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 58. Li Y, Jiang Y, Paxman J, O’Laughlin R, Klepin S, Zhu Y
et al. 
A programmable fate decision landscape underlies single-cell aging in yeast. Science
2020; 369: 325–329. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 59. Kaeberlein M, Kirkland KT, Fields S, Kennedy BK. Sir2-independent life span extension by calorie restriction in yeast. PLoS Biol
2004; 2: E296. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 60. Nijhout HF, Sadre-Marandi F, Best J, Reed MC. Systems Biology of Phenotypic Robustness and Plasticity. Integr Comp Biol
2017; 57: 171–184. [ DOI ] [ PubMed ] [ Google Scholar ]

- 61. Kriete A. Robustness and aging—a systems-level perspective. Biosystems
2013; 112: 37–48. [ DOI ] [ PubMed ] [ Google Scholar ]

- 62. Osawa Y, Studenski SA, Ferrucci L. Knee extension rate of velocity development affects walking performance differently in men and women. Exp Gerontol
2018; 112: 63–67. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 63. Massey AC, Kaushik S, Sovak G, Kiffin R, Cuervo AM. Consequences of the selective blockage of chaperone-mediated autophagy. Proc Natl Acad Sci U S A
2006; 103: 5805–5810. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 64. Bartlett D, O’Toole S. Tooth wear and aging. Aust Dent J
2019; 64
Suppl 1: S59–S62. [ DOI ] [ PubMed ] [ Google Scholar ]

- 65. Epel ES, Blackburn EH, Lin J, Dhabhar FS, Adler NE, Morrow JD
et al. 
Accelerated telomere shortening in response to life stress. Proc Natl Acad Sci U S A
2004; 101: 17312–17315. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 66. Baylis D, Ntani G, Edwards MH, Syddall HE, Bartlett DB, Dennison EM
et al. 
Inflammation, Telomere Length, and Grip Strength: A 10-year Longitudinal Study. Calcif Tissue Int
2014; 95: 54–63. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 67. Balan S, Saxena M, Bhardwaj N. Dendritic cell subsets and locations. Int Rev Cell Mol Biol
2019; 348: 1–68. [ DOI ] [ PubMed ] [ Google Scholar ]

- 68. Lal H, Cunningham AL, Godeaux O, Chlibek R, Diez-Domingo J, Hwang S-J
et al. 
Efficacy of an adjuvanted herpes zoster subunit vaccine in older adults. N Engl J Med
2015; 372: 2087–2096. [ DOI ] [ PubMed ] [ Google Scholar ]

- 69. McLaughlin JM, Jiang Q, Isturiz RE, Sings HL, Swerdlow DL, Gessner BD
et al. 
Effectiveness of 13-Valent Pneumococcal Conjugate Vaccine Against Hospitalization for Community-Acquired Pneumonia in Older US Adults: A Test-Negative Design. Clin Infect Dis
2018; 67: 1498–1506. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 70. Baden LR, El Sahly HM, Essink B, Kotloff K, Frey S, Novak R
et al. 
Efficacy and Safety of the mRNA-1273 SARS-CoV-2 Vaccine. N Engl J Med
2021; 384: 403–416. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 71. Haffner SM. The Metabolic Syndrome: Inflammation, Diabetes Mellitus, and Cardiovascular Disease. Am J Cardiol
2006; 97: 3–11. [ DOI ] [ PubMed ] [ Google Scholar ]

- 72. Cohen AA, Milot E, Li Q, Bergeron P, Poirier R, Dusseault-Belanger F
et al. 
Detection of a novel, integrative aging process suggests complex physiological integration. PLoS One
2015; 10: e0116489. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 73. Van Der Maaten L, Hinton G. Visualizing data using t-SNE. J Mach Learn Res
2008. [ Google Scholar ]

- 74. Sebastiani P
Predicting aging patterns with profiles of biomarkers in Long-Life Family Study participants. Orlando, FL, 2015. [ Google Scholar ]

- 75. Howlett SE, Rutenberg AD, Rockwood K. The degree of frailty as a translational measure of health in aging. Nature Aging
2021; 1: 651–665. [ DOI ] [ PubMed ] [ Google Scholar ]

- 76. May RM. Will a large complex system be stable?
Nature
1972; 238: 413–414. [ DOI ] [ PubMed ] [ Google Scholar ]

- 77. Pimm SL. Food webs. In: Pimm SL (ed). Food Webs. Springer; 
Netherlands: Dordrecht, 1982, pp 1–11. [ Google Scholar ]

- 78. Allesina S, Tang S. Stability criteria for complex ecosystems. Nature
2012; 483: 205–208. [ DOI ] [ PubMed ] [ Google Scholar ]

- 79. Gravel D, Massol F, Leibold MA. Stability and complexity in model meta-ecosystems. Nat Commun
2016; 7: 12457. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 80. Klein B, Holmér L, Smith KM, Johnson MM, Swain A, Stolp L
et al. 
A computational exploration of resilience and evolvability of protein–protein interaction networks. Communications Biology
2021; 4: 1–11. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 81. Ukraintseva S, Arbeev K, Duan M, Akushevich I, Kulminski A, Stallard E
et al. 
Decline in biological resilience as key manifestation of aging: Potential mechanisms and role in health and longevity. Mech Ageing Dev
2021; 194: 111418. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 82. Schosserer M, Banks G, Dogan S, Dungel P, Fernandes A, Marolt Presen D
et al. 
Modelling physical resilience in ageing mice. Mech Ageing Dev
2019; 177: 91–102. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 83. Hadley EC, Kuchel GA, Newman AB, Workshop Speakers and Participants. Report: NIA Workshop on Measures of Physiologic Resiliencies in Human Aging. J Gerontol A Biol Sci Med Sci
2017; 72: 980–990. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 84. Gijzel SMW, Van De Leemput IA, Scheffer M, Roppolo M, Olde Rikkert MGM, Melis RJF. Dynamical Resilience Indicators in Time Series of Self-Rated Health Correspond to Frailty Levels in Older Adults. Journals of Gerontology - Series A Biological Sciences and Medical Sciences
2017; 72: 991–996. [ DOI ] [ PubMed ] [ Google Scholar ]

- 85. Liu M, Legault V, Fülöp T, Côté A-M, Gravel D, Blanchet FG
et al. 
Prediction of Mortality in Hemodialysis Patients Using Moving Multivariate Distance. Front Physiol
2021; 12: 612494. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 86. Varadhan R, Seplaki CL, Xue QL, Bandeen-Roche K, Fried LP. Stimulus-response paradigm for characterizing the loss of resilience in homeostatic regulation associated with frailty. Mech Ageing Dev
2008; 129: 666–670. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 87. Kalyani RR, Varadhan R, Weiss CO, Fried LP, Cappola AR. Frailty status and altered glucose-insulin dynamics. J Gerontol A Biol Sci Med Sci
2012; 67: 1300–1306. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 88. Le NP, Varadhan R, Fried LP, Cappola AR. Cortisol and Dehydroepiandrosterone Response to Adrenocorticotropic Hormone and Frailty in Older Women. J Gerontol A Biol Sci Med Sci
2020. doi: 10.1093/gerona/glaa134. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 89. Gijzel SMW, van de Leemput IA, Scheffer M, van Bon GEA, Weerdesteyn V, Eijsvogels TMH
et al. 
Dynamical Indicators of Resilience in Postural Balance Time Series Are Related to Successful Aging in High-Functioning Older Adults. J Gerontol A Biol Sci Med Sci
2019; 74: 1119–1126. [ DOI ] [ PubMed ] [ Google Scholar ]

- 90. Nakazato Y, Sugiyama T, Ohno R, Shimoyama H, Leung DL, Cohen AA
et al. 
Estimation of homeostatic dysregulation and frailty using biomarker variability: a principal component analysis of hemodialysis patients. Sci Rep
2020; 10: 1–12. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 91. Barabási AL. Network Science. Cambridge University Press: Cambridge, UK, 2016. [ Google Scholar ]

- 92. Barabási A-L, Oltvai ZN. Network biology: understanding the cell’s functional organization. Nat Rev Genet
2004; 5: 101–113. [ DOI ] [ PubMed ] [ Google Scholar ]

- 93. Bashan A, Bartsch RP, Kantelhardt JW, Havlin S, Ivanov PC. Network physiology reveals relations between network topology and physiological function. Nat Commun
2012. doi: 10.1038/ncomms1705. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 94. Huttlin EL, Bruckner RJ, Paulo JA, Cannon JR, Ting L, Baltier K
et al. 
Architecture of the human interactome defines protein communities and disease networks. Nature
2017; 545: 505–509. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 95. Tieri P, Grignolio A, Zaikin A, Mishto M, Remondini D, Castellani GC
et al. 
Network, degeneracy and bow tie integrating paradigms and architectures to grasp the complexity of the immune system. Theor Biol Med Model
2010. doi: 10.1186/1742-4682-7-32. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 96. Friedlander T, Mayo AE, Tlusty T, Alon U. Evolution of bow-tie architectures in biology. PLoS Comput Biol
2015; 11: e1004055. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 97. Cohen AA, Legault V, Fülöp T. What if there’s no such thing as “aging”?
Mech Ageing Dev
2020; 192: 111344. [ DOI ] [ PubMed ] [ Google Scholar ]

- 98. de Magalhaes JP, Wuttke D, Wood SH, Plank M, Vora C. Genome-environment interactions that modulate aging: powerful targets for drug discovery. Pharmacol Rev
2012; 64: 88–101. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 99. Barzilai N, Huffman DM, Muzumdar RH, Bartke A. The critical role of metabolic pathways in aging. Diabetes
2012; 61: 1315–1322. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 100. Karonitsch T, Kandasamy RK, Kartnig F, Herdy B, Dalwigk K, Niederreiter B
et al. 
mTOR Senses Environmental Cues to Shape the Fibroblast-like Synoviocyte Response to Inflammation. Cell Rep
2018; 23: 2157–2167. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 101. Temiz-Resitoglu M, Kucukkavruk SP, Guden DS, Cecen P, Sari AN, Tunctan B
et al. 
Activation of mTOR/IκB-α/NF-κB pathway contributes to LPS-induced hypotension and inflammation in rats. Eur J Pharmacol
2017; 802: 7–19. [ DOI ] [ PubMed ] [ Google Scholar ]

- 102. Vachharajani VT, Liu T, Wang X, Hoth JJ, Yoza BK, McCall CE. Sirtuins Link Inflammation and Metabolism. J Immunol Res
2016; 2016: 8167273. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 103. Wagner A
Causality in Complex Systems. Biology and Philosophy
1999; 14: 83–101. [ Google Scholar ]

- 104. Łopatniuk P, Witkowski JM. Conventional calpains and programmed cell death. Acta Biochim Pol
2011; 58: 287–296. [ PubMed ] [ Google Scholar ]

- 105. Greer EL, Brunet A. Different dietary restriction regimens extend lifespan by both independent and overlapping genetic pathways in C. elegans. Aging Cell
2009; 8: 113–127. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 106. Xie K, Fuchs H, Scifo E, Liu D, Aziz A, Pimentel JAA- et al. 
Deep Phenotyping and Lifetime Trajectories Reveal Limited Effects of Longevity Regulators on the Aging Process in C57BL/6J Mice. bioRxiv doi: 10.1101/2022.03.25.485824. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 107. Drummond E, Wisniewski T. Alzheimer’s disease: experimental models and reality. Acta Neuropathol
2017; 133: 155–175. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 108. Zhong O, Wang J, Tan Y, Lei X, Tang Z. Effects of NAD+ precursor supplementation on glucose and lipid metabolism in humans: a meta-analysis. Nutr Metab
2022; 19: 20. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 109. Li J, Kim SG, Blenis J. Rapamycin: one drug, many effects. Cell Metab
2014; 19: 373–379. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 110. Richardson A, Rapamycin, anti-aging, and avoiding the fate of Tithonus. J. Clin. Invest
2013; 123: 3204–3206. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 111. Langfelder P, Horvath S. WGCNA: an R package for weighted correlation network analysis. BMC Bioinformatics
2008; 9: 559–559. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 112. Liu Z, Leung D, Thrush K, Zhao W, Ratliff S, Tanaka T
et al. 
Underlying features of epigenetic aging clocks in vivo and in vitro. Aging Cell
2020; 19: e13229. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 113. McInnes L, Healy J, Melville J. UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction. arXiv [stat.ML]. 2018. http://arxiv.org/abs/1802.03426 . [ Google Scholar ]

- 114. Moon KR, van Dijk D, Wang Z, Gigante S, Burkhardt DB, Chen WS
et al. 
Visualizing structure and transitions in high-dimensional biological data. Nat Biotechnol
2019; 37: 1482–1492. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 115. Alfego D, Kriete A. Simulation of Cellular Energy Restriction in Quiescence (ERiQ)-A Theoretical Model for Aging. Biology
2017; 6. doi: 10.3390/biology6040044. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 116. Vural DC, Morrison G, Mahadevan L. Aging in complex interdependency networks. Phys Rev E Stat Nonlin Soft Matter Phys
2014; 89: 022811. [ DOI ] [ PubMed ] [ Google Scholar ]

- 117. Stroustrup N, Anthony WE, Nash ZM, Gowda V, Gomez A, López-Moyado IF
et al. 
The temporal scaling of Caenorhabditis elegans ageing. Nature
2016. doi: 10.1038/nature16550. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 118. Farrell SG, Mitnitski AB, Rockwood K, Rutenberg AD. Network model of human aging: Frailty limits and information measures. Phys Rev E
2016; 94: 052409. [ DOI ] [ PubMed ] [ Google Scholar ]

- 119. Farrell S, Mitnitski A, Rockwood K, Rutenberg A. Generating synthetic aging trajectories with a weighted network model using cross-sectional data. Sci Rep
2020; 10: 19833. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 120. Friston KJ, Preller KH, Mathys C, Cagnan H, Heinzle J, Razi A
et al. 
Dynamic causal modelling revisited. Neuroimage
2019; 199: 730–744. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 121. Farrell S, Mitnitski A, Rockwood K, Rutenberg AD. Interpretable machine learning for high-dimensional trajectories of aging health. PLoS Comput Biol
2022; 18: e1009746. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 122. Noble D
The rise of computational biology. Nat Rev Mol Cell Biol
2002; 3: 459–463. [ DOI ] [ PubMed ] [ Google Scholar ]

- 123. Kohl P, Crampin EJ, Quinn TA, Noble D. Systems biology: an approach. Clin Pharmacol Ther
2010; 88: 25–33. [ DOI ] [ PubMed ] [ Google Scholar ]

- 124. Barardo D, Thornton D, Thoppil H, Walsh M, Sharifi S, Ferreira S
et al. 
The DrugAge database of aging-related drugs. Aging Cell
2017; 16: 594–597. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 125. Tacutu R, Craig T, Budovsky A, Wuttke D, Lehmann G, Taranukha D
et al. 
Human Ageing Genomic Resources: integrated databases and tools for the biology and genetics of ageing. Nucleic Acids Res
2013; 41: D1027–33. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 126. Cohen AA. Complex systems dynamics in aging: new evidence, continuing questions. Biogerontology
2016; 17: 205–220. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 127. West GB, Bergman A. Toward a systems biology framework for understanding aging and health span. J Gerontol A Biol Sci Med Sci
2009; 64: 205–208. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 128. Witten M
A return to time, cells, systems and aging: II. Relational and reliability theoretic approaches to the study of senescence in living systems. Mech Ageing Dev
1984; 27: 323–340. [ DOI ] [ PubMed ] [ Google Scholar ]

- 129. Fried LP, Xue Q-LL, Cappola AR, Ferrucci L, Chaves P, Varadhan R
et al. 
Nonlinear multisystem physiological dysregulation associated with frailty in older women: implications for etiology and treatment. J Gerontol A Biol Sci Med Sci
2009; 64: 1049–1057. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 130. Song R, Sarnoski EA, Acar M. The Systems Biology of Single-Cell Aging. iScience
2018; 7: 154–169. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 131. Morrisette-Thomas V, Cohen AA, Fulop T, Riesco E, Legault V, Li Q
et al. 
Inflamm-aging does not simply reflect increases in pro-inflammatory markers. Mech Ageing Dev
2014; 139: 49–57. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 132. Kriete A, Bosl WJ, Booker G. Rule-based cell systems model of aging using feedback loop motifs mediated by stress responses. PLoS Comput Biol
2010; 6: e1000820–e1000820. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 133. Dansereau G, Wey TW, Legault V, Brunet MA, Kemnitz JW, Ferrucci L
et al. 
Conservation of physiological dysregulation signatures of aging across primates. Aging Cell
2019; 18. doi: 10.1111/acel.12925. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 134. Zhang B, Gaiteri C, Bodea L-G, Wang Z, McElwee J, Podtelezhnikov AA
et al. 
Integrated systems approach identifies genetic nodes and networks in late-onset Alzheimer’s disease. Cell
2013; 153: 707–720. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 135. Janssens GE, Meinema AC, González J, Wolters JC, Schmidt A, Guryev V
et al. 
Protein biogenesis machinery is a driver of replicative aging in yeast. Elife
2015; 4: e08527. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 136. Rutenberg AD, Mitnitski AB, Farrell SG, Rockwood K. Unifying aging and frailty through complex dynamical networks. Experimental Gerontology. 2018. doi: 10.1016/j.exger.2017.08.027. [ DOI ] [ PubMed ] [ Google Scholar ]

- 137. Livingston G, Huntley J, Sommerlad A, Ames D, Ballard C, Banerjee S
et al. 
Dementia prevention, intervention, and care: 2020 report of the Lancet Commission. Lancet
2020; 396: 413–446. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 138. Tanaka T, Sue F, Morimura H. Feed-forward activation and feed-back inhibition of pyruvate kinase type L of rat liver. Biochem Biophys Res Commun
1967; 29: 444–449. [ DOI ] [ PubMed ] [ Google Scholar ]

- 139. Cohen AA, Leblanc S, Roucou X. Robust physiological metrics from sparsely sampled networks. Front Physiol; 12: 624097. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 140. Manu, Surkova S, Spirov AV, Gursky VV, Janssens H, Kim A-R
et al. 
Canalization of gene expression and domain shifts in the Drosophila blastoderm by dynamical attractors. PLoS Comput Biol
2009; 5: e1000303. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 141. Huang S, Eichler G, Bar-Yam Y, Ingber DE. Cell fates as high-dimensional attractor states of a complex gene regulatory network. Phys Rev Lett
2005; 94: 128701. [ DOI ] [ PubMed ] [ Google Scholar ]

- 142. Ito Y, Hoare M, Narita M. Spatial and Temporal Control of Senescence. Trends Cell Biol
2017; 27: 820–832. [ DOI ] [ PubMed ] [ Google Scholar ]