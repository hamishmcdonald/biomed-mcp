---
title: "Adapting machine-learning algorithms to design gene circuits"
year: "2019"
doi: "10.1186/s12859-019-2788-3"
source_format: "xml"
source_path: "levin_archive/papers/2019TomAdaptingMachineLearningAlgorithmsToDesignGeneCircuits.xml"
quality: "ok"
quality_reasons: ""
---

# Adapting machine-learning algorithms to design gene circuits

## Abstract

Gene circuits are important in many aspects of biology, and perform a wide variety of different functions. For example, some circuits oscillate (e.g. the cell cycle), some are bistable (e.g. as cells differentiate), some respond sharply to environmental signals (e.g. ultrasensitivity), and some pattern multicellular tissues (e.g. Turing’s model). Often, one starts from a given circuit, and using simulations, asks what functions it can perform. Here we want to do the opposite: starting from a prescribed function, can we find a circuit that executes this function? Whilst simple in principle, this task is challenging from a computational perspective, since gene circuit models are complex systems with many parameters. In this work, we adapted machine-learning algorithms to significantly accelerate gene circuit discovery.

We use gradient-descent optimization algorithms from machine learning to rapidly screen and design gene circuits. With this approach, we found that we could rapidly design circuits capable of executing a range of different functions, including those that: (1) recapitulate important in vivo phenomena, such as oscillators, and (2) perform complex tasks for synthetic biology, such as counting noisy biological events.

Our computational pipeline will facilitate the systematic study of natural circuits in a range of contexts, and allow the automatic design of circuits for synthetic biology. Our method can be readily applied to biological networks of any type and size, and is provided as an open-source and easy-to-use python module, GeneNet.

The online version of this article (10.1186/s12859-019-2788-3) contains supplementary material, which is available to authorized users.

## Background

Biological networks – sets of carefully regulated and interacting components – are essential for the proper functioning of biological systems [{{cite key="CR1" doi="10.1038/nrg1272" pmid="14735121" label="1." text="Barabasi et al., 2004"}}, {{cite key="CR2" doi="10.1101/gad.1528707" pmid="17473168" label="2." text="Zhu et al., 2007"}}]. Networks coordinate many different processes within a cell, facilitating a vast array of complex cell behaviors that are robust to noise yet highly sensitive to environmental cues. For example, transcription factor networks program the differentiation of cells into different cell types [{{cite key="CR3" doi="10.1016/j.devcel.2016.01.024" pmid="26923725" label="3." text="Goode, 2016"}}–{{cite key="CR5" doi="10.1016/j.cell.2014.07.020" pmid="25126793" label="5." text="Cahan, 2014"}}], orchestrate the patterning of intricate structures during development [{{cite key="CR6" doi="10.1038/nature09645" pmid="21164479" label="6." text="Davidson, 2010"}}, {{cite key="CR7" doi="10.1016/j.celrep.2014.08.038" pmid="25242320" label="7." text="Rhee, 2014"}}], and allow cells to respond to dynamic and combinatorial inputs from their external environment [{{cite key="CR8" doi="10.1038/nrg2398" pmid="18591982" label="8." text="Lopez-Maury et al., 2008"}}, {{cite key="CR9" doi="10.1073/pnas.2133841100" pmid="14530388" label="9." text="Mangan et al., 2003"}}]. In addition to transcriptional regulation, many other processes form biological networks, including protein-protein interactions [{{cite key="CR10" doi="10.1016/j.cell.2005.08.029" pmid="16169070" label="10." text="Stelzl, 2005"}}], post-translational modifications [{{cite key="CR11" doi="10.1038/msb.2012.31" pmid="22806145" label="11." text="Minguez, 2012"}}], phosphorylation [{{cite key="CR12" doi="10.1016/j.cell.2007.05.052" pmid="17570479" label="12." text="Linding, 2007"}}] and metabolism [{{cite key="CR13" doi="10.1038/35036627" pmid="11034217" label="13." text="Jeong, 2000"}}, {{cite key="CR14" doi="10.1002/cfg.82" pmid="18628911" label="14." text="Fiehn, 2001"}}].

Understanding how these networks execute biological functions is central to many areas of modern biology, including cell biology, development and physiology. Whilst the network components differ between these disciplines, the principles of network function are often remarkably similar. This manifests itself as the recurrence of common network designs (“network motifs”) in transcriptional, metabolic, neuronal and even social networks [{{cite key="CR15" doi="10.1038/nrg2102" pmid="17510665" label="15." text="Alon, 2007"}}–{{cite key="CR19" doi="10.1016/s0022-2836(02)00994-4" pmid="12417193" label="19." text="Rosenfeld et al., 2002"}}]. For example, negative feedback is a network design that achieves homeostasis and noise resilience, whether that be in the regulation of glucose levels, body temperature [{{cite key="CR20" doi="10.1152/physrev.1986.66.2.235" pmid="3008202" label="20." text="Simon et al., 1986"}}], stem cell number [{{cite key="CR21" doi="10.1073/pnas.0404782102" pmid="15728365" label="21." text="Shraiman, 2005"}}], or gene expression levels [{{cite key="CR22" doi="10.1038/nature09333" pmid="20829788" label="22." text="Lestas et al., 2010"}}].

A major challenge to understand and ultimately engineer biological networks is that they are complex dynamical systems, and therefore difficult to predict and highly non-intuitive [{{cite key="CR23" label="23." text="23."}}]. Consequently, for anything other than the simplest networks, verbal descriptions are insufficient, and we rely on computational models, combined with quantitative data to make progress. For example, after decades of genetics, biochemistry, quantitative microscopy and mathematical modeling, a fairly complete, and predictive, description of *Drosophila* anterior-posterior patterning is emerging [{{cite key="CR24" doi="10.1016/j.cell.2008.01.053" pmid="18423206" label="24." text="Fowlkes, 2008"}}–{{cite key="CR29" doi="10.1371/journal.pcbi.1000303" pmid="19282965" label="29." text="29."}}].

Quantitative approaches have also proven useful in the rational design of circuits for synthetic biology [{{cite key="CR30" doi="10.1038/nrg2697" pmid="19898500" label="30." text="Mukherji et al., 2009"}}, {{cite key="CR31" doi="10.1038/nrg2775" pmid="20395970" label="31." text="Khalil et al., 2010"}}]. If we are to successfully engineer biological processes (e.g. for the production of biomaterials, for use as biosensors in synthetic biology, or for regenerative medicine [{{cite key="CR31" doi="10.1038/nrg2775" pmid="20395970" label="31." text="Khalil et al., 2010"}}, {{cite key="CR32" doi="10.1242/dev.144196" pmid="28351865" label="32." text="Davies, 2017"}}]), then we need clear design principles to construct networks. This requires formal rules that determine which components to use and how they should interact. Mathematical models, combined with an expanding molecular biology toolkit, have enabled the construction of gene circuits that oscillate [{{cite key="CR33" doi="10.1038/35002125" pmid="10659856" label="33." text="Elowitz et al., 2000"}}], have stable memory [{{cite key="CR34" doi="10.1038/35002131" pmid="10659857" label="34." text="Gardner et al., 2000"}}], or form intricate spatial patterns [{{cite key="CR35" doi="10.1126/science.1209042" pmid="21998392" label="35." text="Liu, 2011"}}].

One approach to analyze and design gene circuits is to propose a network and, through computational analysis, ask whether it (i) fits some observed data, or (ii) performs some desired function; and if not, modify parameters until it can. For example, Elowitz and Leibler [{{cite key="CR33" doi="10.1038/35002125" pmid="10659856" label="33." text="Elowitz et al., 2000"}}] proposed the repressilator circuit, used simulations to show it should oscillate, and demonstrated its successful operation in *E. coli*. This approach critically relies on starting with a “good” network, i.e. one that is likely to succeed. How do you choose a “good” network? In the study of natural networks, this can be guided by what is known mechanistically about the system (e.g. from chromatin immunoprecipitation sequencing data). However, often the complete network is either unknown or too complicated to model and therefore researchers must make an educated guess for which parts of the network are relevant. For synthetic circuits, one can emulate natural designs and/or use intuition and mathematical modeling to guide network choice. In both cases, these approaches start from a single network – either based on some understanding of the mechanism, or on some intuition of the researcher, or both – and then ask what function this network performs. (Note, throughout we use the term “function” to refer to two things: (1) some real biological function, e.g. patterning the *Drosophila* embryo, or (2) some engineered function in synthetic biology, e.g. an oscillator circuit.)

Here we aim to do the exact opposite, namely to ask: given a prescribed function, what network(s) can perform this function? Equivalently, this means considering the most general network architecture possible (i.e. all genes can activate/repress all other genes), and then determining for what parameters (i.e. what strengths of activation/repression) the network executes the desired function. Such numerical screens have discovered a wide range of interesting gene circuits, including: fold change detectors [{{cite key="CR36" doi="10.1016/j.cels.2016.12.009" pmid="28089543" label="36." text="Adler, 2017"}}], robust oscillators [{{cite key="CR37" doi="10.1016/j.cels.2017.06.013" pmid="28750200" label="37." text="Li et al., 2017"}}], stripe-forming motifs [{{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}], polarization generators [{{cite key="CR39" doi="10.1016/j.cell.2012.08.040" pmid="23039994" label="39." text="Chau, 2012"}}], robust morphogen patterning [{{cite key="CR40" doi="10.1038/nature01061" pmid="12239569" label="40." text="Eldar, 2002"}}], networks that can adapt [{{cite key="CR41" doi="10.1016/j.cell.2009.06.013" pmid="19703401" label="41." text="Ma, 2009"}}], gradients that scale [{{cite key="CR42" doi="10.1038/nature07059" pmid="18580943" label="42." text="Ben-Zvi, 2008"}}] and biochemical timers [{{cite key="CR43" doi="10.1016/j.cels.2019.07.008" pmid="31521602" label="43." text="43."}}].

These studies demonstrate that unbiased and comprehensive in silico screens of gene circuits can generate novel and useful insights into circuit function. However, the drawback of such an approach is that it is computationally expensive, and becomes prohibitively slow as the network size is increased, due to the high dimensional parameter spaces involved. For example, consider a gene circuit consisting of *N* genes, where each gene can activate or repress any other gene. There are then *N*2 interactions in this network, i.e. at least *N*2 parameters. It is therefore challenging to scan through this high dimensional parameter space to find parameter regimes where the network performs well.

This motivates more efficient algorithms to search through parameter space. One example is Monte Carlo methods and their extensions, which randomly change parameters and then enrich for changes that improve network performance [{{cite key="CR44" doi="10.1371/journal.pcbi.0020051" pmid="16710449" label="44." text="Perkins, 2006"}}, {{cite key="CR45" doi="10.1371/journal.pcbi.1002589" pmid="22807664" label="45." text="Crombach, 2012"}}]. Another approach that has had great success is evolutionary algorithms [{{cite key="CR46" doi="10.1016/j.semcdb.2014.06.012" pmid="24956562" label="46." text="Francois, 2014"}}]. Here, populations of gene circuits are ‘evolved’ in an process that mimics natural selection in silico, whereby at each step of the algorithm, there is (1) selection of the ‘fittest’ networks (those that best perform the desired function), followed by (2) mutation / random changes to the circuit parameters. Evolutionary algorithms have been successfully used to design circuits that exhibit oscillations, bistability, biochemical adaptation and even form developmental patterns [{{cite key="CR47" doi="10.1088/1478-3975/5/2/026009" pmid="18577806" label="47." text="Francois et al., 2008"}}–{{cite key="CR51" doi="10.1186/s12918-017-0499-9" pmid="29197394" label="51." text="Smith et al., 2017"}}].

Here we designed an alternative approach inspired by gradient-descent algorithms, which underpin many of the advances in modern machine learning. We find that such approaches can significantly accelerate the computational screening of gene circuits, allowing for the design of larger circuits that can perform more complex functions. In machine learning, complex models (typically ‘neural networks’) with a large number of parameters (typically millions) are fit to data to perform some prescribed function [{{cite key="CR52" doi="10.1126/science.1127647" pmid="16873662" label="52." text="Hinton et al., 2006"}}, {{cite key="CR53" doi="10.1038/nature14539" pmid="26017442" label="53." text="LeCun et al., 2015"}}]. For example, in computer vision, this function could be to detect a human face in a complex natural scene [{{cite key="CR54" label="54." text="Li et al., 2015"}}]. Many of the successes in machine learning have been underpinned by advances in the algorithms to fit parameters to data in high dimensions. Central to these algorithms is the principle of “gradient descent”, where instead of exhaustively screening parameter space, or randomly moving within it, parameters are changed in the direction that most improves the model performance [{{cite key="CR55" label="55." text="Amari, 1993"}}]. An analogy for gradient descent is to imagine you are walking on a mountain range in the fog and wish to descend quickly. An effective strategy is to walk in the direction of steepest downhill, continuously changing direction as the terrain varies, until you reach the base. Analogously, gradient descent works by iteratively changing parameters in the “steepest” direction with respect to improving model performance.

A major challenge is to efficiently compute these directions in high dimensions. This relies on being able to differentiate the outputs of a complex model with respect to its many parameters. A key advance in this regard has been to perform differentiation *automatically* using software packages such as Theano [{{cite key="CR56" label="56." text="56."}}] and Tensorflow [{{cite key="CR57" label="57." text="57."}}]. Here, gradients are not calculated using pen and paper, but instead algorithmically, and therefore can be computed for models of arbitrary complexity.

We realized that training neural networks is in many ways similar to designing biological circuits. Specifically, we start with some prescribed function (or data), and we then must fit a model with a large number of parameters to perform the function (fit the data). We thus reasoned that we could use exactly the same tools as in machine learning to design gene circuits, namely advanced gradient-descent, Adam [{{cite key="CR58" label="58." text="58."}}], to fit parameters, and automatic differentiation with Theano/Tensorflow to calculate gradients. We found that such an approach could effectively and rapidly generate circuits that perform a range of different functions, using a fairly simple python module, “GeneNet”, which we make freely available.

## Results

## Algorithm overview

We seek an algorithm that can robustly fit parameters of complex gene circuits models. We start by considering a simple, but generic model of a transcriptional gene circuit that has been well-studied across a range of biological contexts [{{cite key="CR26" doi="10.1534/genetics.104.027334" pmid="15342511" label="26." text="Jaeger, 2004"}}, {{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}, {{cite key="CR59" doi="10.1371/journal.pcbi.1003290" pmid="24367245" label="59." text="Molinelli, 2013"}}]. (Later, we will show that our algorithm works just as well for different models). The model comprises *N* transcription factors, whose concentrations are represented by the *N*-component vector, **y**. We assume that all interactions between genes are possible; this is parameterized by a *N* x *N* matrix, **W***.* Thus each element *W**ij* specifies how the transcription of gene *i* is affected by gene *j –* if *W**ij* is positive, then *j* activates *i;* if *W**ij* is negative, then *j* inhibits *i.* We further assume that each gene is degraded with rate *k**i*. Together this specifies an ordinary differential equation (ODE) model of the network:1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{d{y}_i}{dt}=\phi \left({\sum}_j{W}_{ij}{y}_j\right)+{I}_i-{k}_i{y}_i dyidt=ϕ∑jWijyj+Ii−kiyi

Here, *ϕ*(*x*) is a nonlinear function, ensuring that transcription rates are always positive, and saturate at high levels of the input. The task of network design is thus to find the parameters **W** and **k** such that the network operates as desired, translating the input **I** to a specified output.

To fit Eq. 1, we start with an analogy to neural networks. Neural networks are highly flexible models with large numbers of parameters that are capable of performing functions of arbitrary complexity [{{cite key="CR60" label="60." text="Hornik et al., 1989"}}], whose parameters must be fit to ensure the network performs some designed function. In fact, this correspondence is more than an analogy if one considers recurrent neural networks (RNNs) [{{cite key="CR61" label="61." text="61."}}]. RNNs differ from canonical feedforward neural networks, in that connections between the nodes form a directed cycle, allowing the representation of dynamic behavior (e.g. the leaky-integrate-and-fire RNN model which is similar to Eq. 1). Therefore, we wondered whether the algorithms used to fit RNNs could be straightforwardly adapted to fit gene circuit parameters.

To do this, we start with the simplest example where we wish the network to compute some input-output function, *y* = *f*(*x*). In this case, we allow one of the genes *y*1 ≡ *x*, to respond to external input, and examine the output of another gene, *y**N* ≡ *y*. We then define a “cost”, *C*, which tracks how closely the actual output of the network, *y*, matches the desired output of the network, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat{y} y^. First, this involves specifying what the desired output is; as our first example, we consider the case where we want the network output to respond in an ultrasensitive, switch-like manner to the level of some input, *x*, i.e. *y* = 0 for *x* < *x*∗ and *y* = 1 for *x* > *x*∗, as in Fig. 1a. Then, we choose the mean squared error as the form of our cost, i.e. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 C={\sum}_x{\left(y(x)-\widehat{y}(x)\right)}^2 C=∑xyx−y^x2.Fig. 1Overview of GeneNet. **a** The optimization algorithm consists of three parts: defining a cost function (left), updating parameters to minimize the cost via gradient descent (middle), and analyzing the learned networks (right). **b** Regularization selects networks with varying degrees of complexity. **c** Final design of an ultrasensitive switch. Upper: the final values of each of the three genes as a function of different levels of input. Lower: time traces illustrating network dynamics for three representative values for the input level

The goal is then to find the parameters that minimize this cost and therefore specify the network that best gives the desired output. To do this rapidly and efficiently in high dimensional parameter spaces, we use gradient descent. In gradient descent, parameters, *p**i* are updated in the direction that maximally reduces the cost, i.e. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {p}_i=-{l}_r{\partial}_{p_i}C δpi=−lr∂piC, where *l**r* is the learning rate. Intuitively, for a two-dimensional parameter set, this corresponds to moving directly “downhill” on the cost surface (Fig. 1a).

For classic gradient descent, the learning rate *l**r* is set to a constant value. However, this can present problems when optimizing a highly complex cost function in high dimensions. Intuitively, and as shown in Fig. 2, we would like the learning rate to adapt as optimization proceeds (and also to be different for each parameter). A more sophisticated version of gradient descent, Adaptive moment estimation, or Adam [{{cite key="CR58" label="58." text="58."}}], has been established to overcome these difficulties and is being widely used to fit complex neural network models [{{cite key="CR62" label="62." text="62."}}]. For this reason, we choose Adam as our default optimization algorithm, which we will later show to be effective for the examples considered in this manuscript.Fig. 2Adam is an effective gradient descent algorithm for ODEs. **a** Using a constant learning rate in gradient descent creates difficulties in the optimization process. If the learning rate is too low (upper schematic), the algorithm ‘gets stuck’ in plateau regions with a shallow gradient (saddle points in high dimensions). If instead the learning rate is too high (lower schematic), important features are missed and/or the learning algorithm won’t converge. **b** An adaptive learning rate substantially improves optimization (schematic). Intuitively, learning speeds up when traversing a shallow, but consistent, gradient. **c** Cost minimization plotted against iteration number, comparing classic gradient descent (red) with the Adam algorithm (blue). Left: an ultrasensitive switch. Right: a medium pass filter

Minimizing the cost is, in principle, exactly the same whether training neural networks or screening gene circuits. The difference arises when computing the gradient of the cost function with respect to the parameters. For the algebraic equations in feedforward neural networks, the computation is fairly straightforward and can be written down explicitly. For a gene circuit ODE model, however, this is much more difficult. One approach is to estimate gradients using a finite difference procedure [{{cite key="CR63" doi="10.1371/journal.pcbi.1005331" pmid="28114351" label="63." text="Frohlich, 2017"}}, {{cite key="CR64" doi="10.15252/msb.20145882" pmid="26174932" label="64." text="Uzkudun et al., 2015"}}], in which you compare the model output when each of the system parameters is changed by a small amount. Alternatively, forward sensitivity analysis specifies the time-evolution of the gradients as a set of coupled ODEs. However, both these approaches scale poorly as the number of parameters increases [{{cite key="CR63" doi="10.1371/journal.pcbi.1005331" pmid="28114351" label="63." text="Frohlich, 2017"}}].

We realized that machine learning libraries, such as Theano and Tensorflow, could provide a much faster and more direct way of computing gradients, since they permit automatic (or “algorithmic”) differentiation of computer programs. Specifically, by implementing a simple differential equation solver in Theano/Tensorflow, we can “differentiate” the solver in a single line of code and thereby compute gradients rapidly, even in high dimensions. Moreover, whilst Eq. 1 resembles a neural network model, this is not at all necessary. Rather, *any* dynamics that can be specified algorithmically (in code) can be accommodated. The general procedure is to write an ODE solver/simulator for the model, in Theano/Tensorflow code. Since the solver algorithm consists of many elementary operations (addition, multiplication) combined, each of which can be differentiated, then the entire solver can be differentiated by automatically combining these using the product and chain rule. Automatic differentiation in Theano/Tensorflow is analogous to calculating the adjoint state in adjoint sensitivity analysis [{{cite key="CR63" doi="10.1371/journal.pcbi.1005331" pmid="28114351" label="63." text="Frohlich, 2017"}}], but with the advantage that it can be algorithmically calculated for any model.

Together, the gene network model, the cost function, and the gradient descent algorithm define a procedure to design gene circuits (see Methods). We first tested our pipeline by asking it to generate an ultrasensitive switch, a circuit that is seen in vivo [{{cite key="CR65" doi="10.1016/s0955-0674(03)00017-6" pmid="12648679" label="65." text="Tyson et al., 2003"}}], and has also been rationally engineered [{{cite key="CR66" doi="10.1038/msb.2011.13" pmid="21451590" label="66." text="Palani et al., 2011"}}]. Indeed, we find that as we step through repeated iterations of the gradient descent, we efficiently minimize the cost function, and so generate parameters of a gene network model that responds sensitively to its input (Fig. 1a).

To train this circuit, we have used a sophisticated version of gradient descent, Adam. Could a simpler algorithm – namely classic gradient descent with constant learning rate – also work? As shown in Fig. 2, we find that we can generate ultrasensitive switches using classic gradient descent, albeit more slowly and after some fine tuning of the learning rate parameter. We emphasize that, in contrast, Adam works well with default parameters. Furthermore, we find that as we consider functions of increasing complexity, classic gradient descent fails to learn, whilst Adam still can. These results echo outputs from the machine learning community, where Adam (and other related algorithms) significantly outperforms gradient descent [{{cite key="CR58" label="58." text="58."}}].

Whilst the network in Fig. 1a performs well, its main drawback is that it is complicated and has many parameters. Firstly, this makes it difficult to interpret exactly what the network is doing, since it is not obvious which interactions are critical for forming the switch. Secondly, it would make engineering such a network more complicated. Therefore, we modified the cost in an attempt to simplify gene networks, inspired by the techniques of “regularization” to simplify neural networks [{{cite key="CR61" label="61." text="61."}}]. Specifically, we find that if we add the L1 norm of the parameter sets to the cost, i.e. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 C={\sum}_x{\left(y(x)-\widehat{y}(x)\right)}^2+\lambda {\sum}_{p_i}\left|{p}_i\right| C=∑xyx−y^x2+λ∑pipi, we can simplify networks without significantly compromising their performance. Intuitively, the extra term penalizes models that have many non-zero parameters, i.e. more complex models [{{cite key="CR67" doi="10.1073/pnas.1517384113" pmid="27035946" label="67." text="Brunton et al., 2016"}}]. By varying the strength of the regularization, *λ*, we find networks of varying degrees of complexity (Fig. 1b).

The final output of our algorithm is a simplified gene network that defines a dynamical system whose response is a switch-like function of its inputs (Fig. 1c). Therefore, we have demonstrated that machine-learning algorithms can successfully train gene networks to perform a certain task. In the remainder of this work, we show the utility of our pipeline by designing more realistic and complex biological circuits.

## Applications

First, we consider three design objectives for which there already exist known networks, so that we can be sure our algorithm is working well. We find that we can rapidly and efficiently design gene circuits for each of the three objectives by modifying just a few lines of code that specify the objective, and without changing any details or parameters of the learning algorithm. Further, we can screen for functional circuits within several minutes of compute time on a laptop. In each case, the learned network is broadly similar to the networks described previously, lending support to our algorithm.

## French-flag circuit

The first design objective is motivated from the French-Flag model of patterning in developmental biology [{{cite key="CR68" doi="10.1016/s0022-5193(69)80016-0" pmid="4390734" label="68." text="Wolpert, 1969"}}]. Here, a stripe of gene expression must be positioned at some location within a tissue or embryo, in response to the level of some input. This input is typically a secreted molecule, or “morphogen”, which is produced at one location, and forms a gradient across the tissue. In order to form a stripe, cells must then respond to intermediate levels of the input. To identify gene circuits capable of forming stripes, we ran our algorithm using the desired final state as shown in Fig. 3a. The algorithm converges on a fairly simple network, where the input directly represses, and indirectly activates, the output, thus responding at intermediate levels of the input (Fig. 3a). Exactly the same network was described in a large-scale screen of stripe-forming motifs [{{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}], and has been observed in early *Drosophila* patterning [{{cite key="CR69" doi="10.1038/nature02189" pmid="14685241" label="69." text="Clyde, 2003"}}], suggesting that our learned design may be a common strategy.Fig. 3Using GeneNet to learn gene circuits. **a** A French-Flag circuit responds to intermediate levels of input to generate a stripe. The red node corresponds to the output gene, and the blue node the input. **b** A “duration-detector” which is irreversibly activated when stimulated by pulses exceeding a certain critical duration. As above, the red node corresponds to the output gene, and the blue node the input. **c** An oscillator

## Pulse detection

In our second example, we consider a more complicated type of input, namely pulses of varying duration. In many cases, cells respond not just to the level of some input, but also to the duration [{{cite key="CR70" doi="10.1073/pnas.71.10.4135" pmid="4530290" label="70." text="Hopfield, 1974"}}, {{cite key="CR71" doi="10.1016/j.jmb.2003.09.049" pmid="14607112" label="71." text="Mangan et al., 2003"}}]. We sought a circuit design to measure duration, such that once an input exceeding a critical duration is received, the output is irreversibly activated (Fig. 3b). As before, by changing a few lines of code, and within a few minutes of laptop compute time, we can efficiently design such a circuit (Fig. 3b). This circuit shares features (such as double inhibition and positive feedback) with networks identified in a comprehensive screen of duration detection motifs [{{cite key="CR43" doi="10.1016/j.cels.2019.07.008" pmid="31521602" label="43." text="43."}}].

## Oscillator

Our third example takes a somewhat different flavor, where instead of training a network to perform a specific input/output function, we train a network to self-generate a certain dynamical pattern – oscillations [{{cite key="CR72" doi="10.1038/nrm2530" pmid="18971947" label="72." text="Novak et al., 2008"}}, {{cite key="CR73" doi="10.1038/nature07389" pmid="18971928" label="73." text="Stricker, 2008"}}]. In this case, the cost is not just dependent on the final state, but on the entire dynamics, and is implemented by the equation *C* = ∑*t*(*y*(*t*) − *A* cos(*ωt*))2, where *A* is the amplitude and *ω* the frequency of the oscillator. Minimizing this cost yields a network that gives sustained oscillations, and is reminiscent of the repressilator network motif that first demonstrated synthetic oscillations [{{cite key="CR33" doi="10.1038/35002125" pmid="10659856" label="33." text="Elowitz et al., 2000"}}]. Interestingly, when plotting how the cost changed in the minimization algorithm, we saw a precipitous drop at a certain point (Additional file 1: Figure S1), demonstrating visually the transition through a bifurcation to produce oscillations.

## Extensions

## Networks of increased size

To illustrate the scalability of GeneNet, we considered larger networks (up to 9 nodes, with 81 parameters) and asked whether they could also be successfully screened. As shown in Fig. 4a, we find that the median number of iterations required to train a French Flag circuit is largely insensitive to the network size, demonstrating that GeneNet is scalable to models of increased complexity.Fig. 4Performance and generality of GeneNet. **a** Scalability of GeneNet. Left: schematic of N(C) – the number of iterations required to reach a given network performance. Right: For the same desired circuit function as in Figure 3A, we train networks of varying sizes and provide a boxplot of the number of iterations required to achieve a cost, *C = 0.4*. The median is roughly constant. **b** Example output after training a 2-node network oscillator using the equation provided. **c** Example output, and circuit, after training a 3-node French Flag circuit using the independent repressor circuit. **d** A switch-like network is learned by minimizing the negative cross-entropy function. **e** Comparing computational efficiencies of different circuit design algorithms: GeneNet, evolutionary algorithms and comprehensive enumeration. Each algorithm is run 10 times; the shaded area corresponds to the mean ± standard deviation of the cost value. We see that the cost is rapidly, and reproducibly minimized by GeneNet

## More complex / realistic ODE models

Whilst Equation 1 is a good description for transcriptional gene circuits [{{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}], we asked whether different molecular interactions and model complexities could be incorporated into our pipeline. One simple extension is to allow pairs of molecules to bind, facilitating their degradation; this has been shown to be useful when evolving oscillator circuits in silico [{{cite key="CR48" doi="10.1073/pnas.0304532101" pmid="14704282" label="48." text="Francois et al., 2004"}}]. To include dimerization-based decay, we modified Eq. 1 to the following:2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{d{y}_i}{dt}=\phi \left({\sum}_j{W}_{ij}{y}_j\right)-{k}_i{y}_i-{\varGamma}_{ij}{y}_i{y}_j dyidt=ϕ∑jWijyj−kiyi−Γijyiyj

Here, *Γ**ij* is a symmetric matrix that represents the degradation rates of each dimer pair possible. We find that, without modifying the optimization algorithm, we can train this more complicated gene circuit model; an example output for training an oscillator is shown in Fig. 4b.

Another possibility is that the additive input model specified in Eq. 1 must be extended, since gene circuits often rely on the coincidence of multiple independent events. Therefore, we considered a rather different type of circuit, built of multiple, independent repressors. In this case, circuit dynamics are described by a product of Hill functions:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{d{y}_i}{dt}={\prod}_j\frac{1}{1+{\left({W}_{ij}{y}_j\right)}^n}+{I}_i-{k}_i{y}_i dyidt=∏j11+Wijyjn+Ii−kiyiwhere we set the Hill coefficient, n, to be 3. Again, without modifying neither the structure nor the parameters of the learning algorithm, GeneNet is capable of designing a co-operative, repressor-only medium pass (French Flag) circuit (Fig. 4c).

Together, these results suggest that GeneNet can be straightforwardly adapted to work on a range of different biological models.

## Alternative cost functions

The final extension we consider is the form of the cost function. We have so far focused on the mean squared error as our measure of the model’s goodness-of-fit. However, there are other options, and work from the field of evolutionary algorithms suggests that the choice of cost function can have an impact on the efficacy of circuit design [{{cite key="CR46" doi="10.1016/j.semcdb.2014.06.012" pmid="24956562" label="46." text="Francois, 2014"}}]. To determine if GeneNet can be modified to work with different cost functions, we trained a switch-like circuit using the negative cross-entropy cost function, commonly used in image classification problems. Again, without changing the optimization algorithm, we can efficiently learn circuit parameters (Fig. 4d).

## Comparison to other algorithms

As outlined in the introduction, there are several other methods for in silico circuit design, including: (1) comprehensive enumeration of circuit parameters / topologies; and (2) evolutionary algorithms. How does our method compare?

Firstly, it is worth noting that there are key shared features. For each approach, one defines: (1) an ODE-based model of a gene circuit, and (2) a cost function that selects networks to execute a specific function. Therefore, these methods can be used somewhat interchangeably. However, differences arise in exactly how the algorithms select the networks with high performance.

Comprehensive screens consider all possible parameters and then identify those that (globally) minimize the cost. The advantage of an exhaustive screen is that one can be certain to find the global optimal solution; however, this comes with the drawback of being computationally expensive, and prohibitively slow for larger gene circuits.

In contrast, evolutionary algorithms iteratively improve circuit performance by randomly mutating parameters across a population of circuits, and retaining circuits with the highest cost. This approach can generate functioning circuits with fewer computations than a comprehensive screen, and has the added advantage of providing some insight into how gene circuits might evolve during natural selection.

GeneNet is neither exhaustive, nor does it provide an insight into the evolvability of gene circuits. However, its key advantage is speed; in particular, its excellent scalability to larger networks (Fig. 4a) and thus a capacity to train circuits to execute more complicated functions. We performed a side-by-side comparison in training a French Flag circuit for each of the three approaches (comprehensive screens, evolutionary algorithms and GeneNet) and, consistent with our expectation, see that GeneNet significantly outperforms the other two in terms of speed (Fig. 4e). To demonstrate the real utility of our approach, we end by considering a more complicated design objective.

## A more complex circuit: a robust biological counter

In our final example, we attempt a more ambitious design– a biological counter – to demonstrate that GeneNet can also design circuits to perform more complex computations and functions. Whilst counters are found in some biological systems (such as in telomere length regulation [{{cite key="CR74" doi="10.1126/science.275.5302.986" pmid="9020083" label="74." text="Marcand et al., 1997"}}]), we focus our aim on designing a counter for synthetic biology. There are numerous applications for such counters, two of which are: (1) a safety mechanism programming cell death after a specified number of cell cycles, (2) biosensors that non-invasively count the frequency of certain stimuli, particularly low frequency events [{{cite key="CR75" doi="10.1126/science.1172005" pmid="19478183" label="75." text="Friedland, 2009"}}].

We consider an analog counter, where we wish some input set of pulses to result in an output equal (or proportional) to the number of pulses (Fig. 5a). For example, the “input” here could be the level of a cell cycle related protein to count divisions [{{cite key="CR76" doi="10.1073/pnas.1508521112" pmid="26598662" label="76." text="Slomovic et al., 2015"}}]. As is shown in Fig. 5b, the simplest way to count would be simply to integrate over time the levels of the input. One implementation of this used an analog memory device driven by CRISPR mutagenesis [{{cite key="CR77" doi="10.1126/science.aag0511" pmid="27540006" label="77." text="77."}}], i.e. when the stimulus is present, Cas9 is active and mutations arise. However, a major shortcoming of such a circuit is that it is unreliable and sensitive to variations in pulse amplitude and duration that are often present (Fig. 5b).Fig. 5Designing a robust biological counter using GeneNet. **a** Desired input/output function of a robust biological counter. **b** Simply integrating the input over time yields an analog counter with significant error, as shown by the spread in the input/output function (upper) and the relative errors between the two (lower). **c** GeneNet learns an “off-detector” network (left), with substantially reduced error rates (right). Inspection of gene dynamics (middle) shows that an excitable “digital” pulse of green activity is initiated at the end of the input pulse (shaded blue line)

Therefore, we sought to systematically design a novel gene circuit to count pulses that would be robust to their amplitude and duration. To do this, we provided a complex ensemble of input stimuli, each containing a different number of pulses, of varying amplitudes and durations. For each input we then defined the desired output to be equal to the number of pulses present, and trained the network to minimize the mean squared error cost, as before.

Strikingly, this procedure uncovers a network that is highly robust in counting pulse number (Fig. 5c).

Looking more deeply into the network, we see that it has learned a very interesting way to count, with two key ingredients. Firstly, it acts as an “off-detector”. Specifically, examining the dynamic time traces reveals that the network responds *after* the pulse has occurred, as it turns off. Mechanistically, when the input increases, this allows build up of the purple node and repression of the orange node. However, activation of the downstream green node is only possible once the input pulse has ended, and the repression from the purple node has been alleviated. In this way, the circuit responds to the termination of the pulse, and is thus robust to its duration.

Secondly, the network uses “digital encoding” to be robust to the level of the input. This is achieved by having the green node undergo an “excitable pulse” of stereotyped amplitude and duration, which is then integrated over time by the red node to complete the counter. By using “digital” pulses of activity with an excitable system, the circuit is therefore insensitive to the precise levels of the input. Together, this forms a circuit that reliably counts despite large variations in input stimulus.

We emphasize that these behaviors have not been hard-coded by rational design, but rather have emerged when training the network to perform a complex task. This example therefore shows that a more challenging design objective can be straightforwardly accommodated into our gene network framework, and that it is possible to learn rather unexpected and complex designs.

## Discussion

By combining ODE-based models of gene networks with the optimization methods of machine learning, we present an approach to efficiently design gene circuits. Whilst we have focused on gene networks and transcriptional regulation as a proof of principle, our algorithm is rather general and could easily be extended to learn other networks, such as phosphorylation, protein-protein interaction and metabolic networks, so long as they are described by ordinary differential equations. Further, whilst the networks we have focused on are relatively small and have been trained on a personal laptop, our Theano/Tensorflow pipelines can be easily adapted to run much faster on GPUs, and therefore we expect that large networks could also be trained effectively [{{cite key="CR56" label="56." text="56."}}].

Our approach could also be extended to incorporate other types of differential equation, such as partial differential equations. This would allow us to understand how networks operate in a spatial, multicellular context, throughout an entire tissue, and thus provide useful insights into how different structures and patterns are formed during development [{{cite key="CR32" doi="10.1242/dev.144196" pmid="28351865" label="32." text="Davies, 2017"}}]. Other extensions would be to use real data as inputs to the learning algorithm, in which case more sophisticated algorithms would be required to deal with parameter uncertainty [{{cite key="CR78" doi="10.1038/nprot.2014.025" pmid="24457334" label="78." text="Liepe, 2014"}}, {{cite key="CR79" label="79." text="79."}}].

One drawback of our approach is that it selects only a single gene circuit out of many, and thus may ignore alternative circuits that may also be useful or relevant. A natural extension would therefore be to combine the speed of GeneNet’s parameter optimization with a comprehensive enumeration of different network topologies, thus generating a complete ‘atlas’ of gene circuits [{{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}].

Finally, one concern with machine learning methods is that the intuition behind the models is hidden within a “black box” and opaque to researchers, i.e. the machine, not the researcher, learns. We would like to offer a slightly different perspective. Instead of replacing the researcher, our algorithm acts as a highly efficient way to screen models. In this sense, one shouldn’t view it as a tool to solve problems, but rather as an efficient way to generate new hypotheses. The role of the scientist is then to: (1) cleverly design the screen (i.e. the cost) such that the algorithm can effectively learn the desired function, and (2) to carefully analyze the learned circuits and the extent to which they recapitulate natural phenomena. The distinct advantage of our approach over neural networks is that we learn real biological models – gene circuits – which are both directly interpretable as mechanism, and provide specific assembly instructions for synthetic circuits.

## Conclusions

In this work, we have developed an algorithm to learn gene circuits that perform complex tasks (e.g. count pulses), compute arbitrary functions (e.g. detect pulses of a certain duration) or resemble some real biological phenomenon (e.g. a French-flag circuit). We have demonstrated that these networks can be trained efficiently on a personal laptop, and require neither fine-tuning of algorithm parameters nor extensive coding to adapt to different network designs. This ease-of-use means that researchers addressing questions in basic biology can quickly generate models and hypotheses to explain their data, without investing a lot of time carefully building and simulating specific models. Equally, our approach should also allow synthetic biologists to rapidly generate circuit designs for a variety of purposes.

## Methods

## Gene network model

We considered the following set of coupled ODEs as our gene circuit model, motivated by [{{cite key="CR26" doi="10.1534/genetics.104.027334" pmid="15342511" label="26." text="Jaeger, 2004"}}, {{cite key="CR27" doi="10.1038/nature02678" pmid="15254541" label="27." text="Jaeger, 2004"}}, {{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}]:\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{d{y}_i}{dt}={k}_i\left(\phi \left({\sum}_j{W}_{ij}{y}_j\right)+{I}_i-{y}_i\right) dyidt=kiϕ∑jWijyj+Ii−yi

Here, *y**i* denotes the concentration of gene *i*, where *i* = 1 … *N* for an N-node network. *W**ij* is a matrix correspond to network weights: *W**ij* > 0 means that gene *i* activates gene *j*, and *W**ij* < 0 means that gene *i* represses gene *j*. *k**i* is a vector that represents the (assumed linear) degradation of gene *i*. *I**i* is the prescribed input to the system, which we assume directly causes transcription of gene *i*. The function *ϕ* is a nonlinearity chosen such that the gene network saturates; we choose *ϕ*(*x*) = 1/(exp(*x*) − 1), as in [{{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}}]. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {y}_i^0 yi0 represent the initial conditions of the system. Note, this is a non-dimensionalized version of Eq. 1, whereby gene concentrations are normalized to their maximal level. Note, also, that we add further terms for Fig. 4b and c as discussed in the text.

## Algorithm details

We coded the algorithm using python v2.7.5, and the machine-learning library, Theano v0.8.2, which performs static optimizations for speed and permits automatic differentiation. (We also provide an implementation on Tensorflow).

The key steps in the algorithm are:Define an ODE solver

We choose a simple Euler integration method, whereby the differential equation \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \dot{y}=f\left(y,t\right) y˙=fyt is solved iteratively: *y**n* + 1 = *y**n* + *f*(*y**n*, *t**n*)*δt*. We set *δt* = 0.01. We implement the solver using the theano.scan feature, which optimizes the computation of loops. Note, that it is straightforward to implement other solvers, e.g. stiff solvers or adaptive sizes.2.Define the desired function of the network

This consists of two items: (1) a collection of different inputs to train the network on, and (2) for each input, a desired output. For example, in Fig. 3b, we must include inputs of varying durations, and a function that computes whether the pulse exceeds some critical duration. The input can be static in time (as in Fig. 2a), dynamic in time (as in Fig. 3b) or zero (as in Fig. 3c). The desired output can be the final state of the network (as in Fig. 3b), or the complete time dynamics of the network (Fig. 3c). See Additional file 2: Table S1 for further details.3.Define the cost to be minimized

As discussed in the main text, we use the mean squared error as the cost. Since we are often not concerned with absolute levels of any gene, but rather the relative levels, we modify the cost such that the network output can be rescaled by a factor *A*, which is a learnable parameter, i.e. *y* → *Ay*. For regularization, we add a term *λ*∑*i*, *j*|*W**ij*| to the cost, with the aim of simplifying the network matrix *W**ij*.4.Define the parameters that are to be fit

For all simulations, we fit the network weights, *W**ij* to the data. For Figs. 1, 3a, b, we do not allow *k**i* to change, and instead set *k**i* = 1. For Figs. 3c and 4c, we use the *k**i* as learnable parameters. For Fig. 3c, we must allow the initial conditions of the network to be learned, such that the oscillator has the correct phase.5.Define the optimization algorithm

We use the Adam optimizer [{{cite key="CR58" label="58." text="58."}}] with parameters *l**r* = 0.1, *b*1 = 0.02, *b*2 = 0.001, *e* = 10−8 in all cases.6.Initialize the model parameters

We set *k**i* to be one and the network weights to be a normally distributed random number with mean zero and standard deviation 0.1. Initial conditions (except for Fig 3c) are set as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {y}_i^0=0.1 yi0=0.1.7.Train the network

We iteratively perform the optimization procedure to update parameters, initially setting *λ* = 0. At each step, we train the network using a subset of total input/output data, using a “batch” of *B* input/output pairs. The idea is that batching the data in this way adds stochasticity to the optimization and therefore avoids local minima.8.Regularize the network

Once a network has been trained, we now regularize it by increasing *λ* and re-implementing the optimization procedure. A range of different *λ* values is used until a network of desired complexity is achieved.9.“Prune” the network

In the final step, we retrain a simplified network. Specifically, starting from the regularized network, we set any small network weights to be exactly zero, i.e. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {W}_{ij}^{\left(\mathrm{prune}\right)}=0\kern5mm \forall i,j:{W}_{ij}<\epsilon Wij(prune)=0∀i,j:Wij<ϵ, and then optimize over the remaining weights, using *λ* = 0.10.Save parameters

See Additional file 2: Table S1 for the parameter values for the networks learned.

## Implementation details

Networks were designed was performed on a Macbook air, 1.3GHz Intel Core i5, with 8GB 1600 MHz DDR3 RAM. We repeated the learning algorithm for each of the designs in the paper several times, with different regularization levels *λ*, and found similar, or often identical, network topologies to be learned in each case. In the figures we report a representative network, where *λ* has been chosen manually to give a minimal network that still performs the function well.

Additional file 2: Table S2 gives details of the algorithm implementation specific to the networks learned.

For the comparative and extension studies in Fig. 4, we developed a TensorFlow implementation of an evolutionary algorithm and compared its speed to the Tensorflow implementation of GeneNet, using the same cost function. We repeated this for a Tensorflow implementation of a comprehensive screen, for which we randomly sample parameters and retain the (global) minimum cost value. These were performed on a MacBook Pro, 2.7 GHz Intel Core i5, with 8 GB 1867 MHz DDR3 RAM.

## Additional files

Additional file 1:**Figure S1.** Cost minimization. Example traces of the cost minimization during the optimization procedure. Note, in all cases (and particularly in the oscillator), there are sharp drop-offs in cost, which are likely reflecting bifurcation points in the dynamics. (PDF 177 kb)
Additional file 2:**Table S1.** Parameter values for networks learned in the main text. **Table S2.** Algorithm implementation parameters. **Table S3.** Speed tests. (DOCX 70 kb)

## Bibliography

- {{cite key="CR1" doi="10.1038/nrg1272" pmid="14735121" label="1." text="Barabasi et al., 2004"}} Barabasi, Oltvai (2004). Network biology: understanding the cell's functional organization Nat Rev Genet
- {{cite key="CR2" doi="10.1101/gad.1528707" pmid="17473168" label="2." text="Zhu et al., 2007"}} Zhu, Gerstein, Snyder (2007). Getting connected: analysis and principles of biological networks Genes Dev
- {{cite key="CR3" doi="10.1016/j.devcel.2016.01.024" pmid="26923725" label="3." text="Goode et al., 2016"}} Goode (2016). Dynamic gene regulatory networks drive hematopoietic specification and differentiation Dev Cell
- {{cite key="CR4" doi="10.1038/nrg2955" pmid="21415849" label="4." text="Plath et al., 2011"}} Plath, Lowry (2011). Progress in understanding reprogramming to the induced pluripotent state Nat Rev Genet
- {{cite key="CR5" doi="10.1016/j.cell.2014.07.020" pmid="25126793" label="5." text="Cahan et al., 2014"}} Cahan (2014). CellNet: network biology applied to stem cell engineering Cell
- {{cite key="CR6" doi="10.1038/nature09645" pmid="21164479" label="6." text="Davidson et al., 2010"}} Davidson (2010). Emerging properties of animal gene regulatory networks Nature
- {{cite key="CR7" doi="10.1016/j.celrep.2014.08.038" pmid="25242320" label="7." text="Rhee et al., 2014"}} Rhee (2014). Transcription factor networks in Drosophila melanogaster Cell Rep
- {{cite key="CR8" doi="10.1038/nrg2398" pmid="18591982" label="8." text="Lopez-Maury et al., 2008"}} Lopez-Maury, Marguerat, Bahler (2008). Tuning gene expression to changing environments: from rapid responses to evolutionary adaptation Nat Rev Genet
- {{cite key="CR9" doi="10.1073/pnas.2133841100" pmid="14530388" label="9." text="Mangan et al., 2003"}} Mangan, Alon (2003). Structure and function of the feed-forward loop network motif Proc Natl Acad Sci U S A
- {{cite key="CR10" doi="10.1016/j.cell.2005.08.029" pmid="16169070" label="10." text="Stelzl et al., 2005"}} Stelzl (2005). A human protein-protein interaction network: a resource for annotating the proteome Cell
- {{cite key="CR11" doi="10.1038/msb.2012.31" pmid="22806145" label="11." text="Minguez et al., 2012"}} Minguez (2012). Deciphering a global network of functionally associated post-translational modifications Mol Syst Biol
- {{cite key="CR12" doi="10.1016/j.cell.2007.05.052" pmid="17570479" label="12." text="Linding et al., 2007"}} Linding (2007). Systematic discovery of in vivo phosphorylation networks Cell
- {{cite key="CR13" doi="10.1038/35036627" pmid="11034217" label="13." text="Jeong et al., 2000"}} Jeong (2000). The large-scale organization of metabolic networks Nature
- {{cite key="CR14" doi="10.1002/cfg.82" pmid="18628911" label="14." text="Fiehn et al., 2001"}} Fiehn (2001). Combining genomics, metabolome analysis, and biochemical modelling to understand metabolic networks Comp Funct Genomics
- {{cite key="CR15" doi="10.1038/nrg2102" pmid="17510665" label="15." text="Alon et al., 2007"}} Alon (2007). Network motifs: theory and experimental approaches Nat Rev Genet
- {{cite key="CR16" doi="10.1126/science.1089072" pmid="14512615" label="16." text="Alon et al., 2003"}} Alon (2003). Biological networks: the tinkerer as an engineer Science
- {{cite key="CR17" doi="10.1038/ng881" pmid="11967538" label="17." text="Shen-Orr et al., 2002"}} Shen-Orr (2002). Network motifs in the transcriptional regulation network of Escherichia coli Nat Genet
- {{cite key="CR18" doi="10.1126/science.298.5594.824" pmid="12399590" label="18." text="Milo et al., 2002"}} Milo (2002). Network motifs: simple building blocks of complex networks Science
- {{cite key="CR19" doi="10.1016/s0022-2836(02)00994-4" pmid="12417193" label="19." text="Rosenfeld et al., 2002"}} Rosenfeld, Elowitz, Alon (2002). Negative autoregulation speeds the response times of transcription networks J Mol Biol
- {{cite key="CR20" doi="10.1152/physrev.1986.66.2.235" pmid="3008202" label="20." text="Simon et al., 1986"}} Simon, Pierau, Taylor (1986). Central and peripheral thermal control of effectors in homeothermic temperature regulation Physiol Rev
- {{cite key="CR21" doi="10.1073/pnas.0404782102" pmid="15728365" label="21." text="Shraiman et al., 2005"}} Shraiman (2005). Mechanical feedback as a possible regulator of tissue growth Proc Natl Acad Sci U S A
- {{cite key="CR22" doi="10.1038/nature09333" pmid="20829788" label="22." text="Lestas et al., 2010"}} Lestas, Vinnicombe, Paulsson (2010). Fundamental limits on the suppression of molecular fluctuations Nature
- {{cite key="CR23" label="23." text="23."}}  ().
- {{cite key="CR24" doi="10.1016/j.cell.2008.01.053" pmid="18423206" label="24." text="Fowlkes et al., 2008"}} Fowlkes (2008). A quantitative spatiotemporal atlas of gene expression in the Drosophila blastoderm Cell
- {{cite key="CR25" doi="10.1016/j.cell.2007.05.026" pmid="17632061" label="25." text="Gregor et al., 2007"}} Gregor (2007). Stability and nuclear dynamics of the bicoid morphogen gradient Cell
- {{cite key="CR26" doi="10.1534/genetics.104.027334" pmid="15342511" label="26." text="Jaeger et al., 2004"}} Jaeger (2004). Dynamical analysis of regulatory interactions in the gap gene system of Drosophila melanogaster Genetics
- {{cite key="CR27" doi="10.1038/nature02678" pmid="15254541" label="27." text="Jaeger et al., 2004"}} Jaeger (2004). Dynamic control of positional information in the early Drosophila embryo Nature
- {{cite key="CR28" doi="10.1371/journal.pbio.1000049" pmid="19750121" label="28." text="28."}}  (2009). Canalization of gene expression in the Drosophila blastoderm by gap gene cross regulation PLoS Biol
- {{cite key="CR29" doi="10.1371/journal.pcbi.1000303" pmid="19282965" label="29." text="29."}}  (2009). Canalization of gene expression and domain shifts in the Drosophila blastoderm by dynamical attractors PLoS Comput Biol
- {{cite key="CR30" doi="10.1038/nrg2697" pmid="19898500" label="30." text="Mukherji et al., 2009"}} Mukherji, van Oudenaarden (2009). Synthetic biology: understanding biological design from synthetic circuits Nat Rev Genet
- {{cite key="CR31" doi="10.1038/nrg2775" pmid="20395970" label="31." text="Khalil et al., 2010"}} Khalil, Collins (2010). Synthetic biology: applications come of age Nat Rev Genet
- {{cite key="CR32" doi="10.1242/dev.144196" pmid="28351865" label="32." text="Davies et al., 2017"}} Davies (2017). Using synthetic biology to explore principles of development Development
- {{cite key="CR33" doi="10.1038/35002125" pmid="10659856" label="33." text="Elowitz et al., 2000"}} Elowitz, Leibler (2000). A synthetic oscillatory network of transcriptional regulators Nature
- {{cite key="CR34" doi="10.1038/35002131" pmid="10659857" label="34." text="Gardner et al., 2000"}} Gardner, Cantor, Collins (2000). Construction of a genetic toggle switch in Escherichia coli Nature
- {{cite key="CR35" doi="10.1126/science.1209042" pmid="21998392" label="35." text="Liu et al., 2011"}} Liu (2011). Sequential establishment of stripe patterns in an expanding cell population Science
- {{cite key="CR36" doi="10.1016/j.cels.2016.12.009" pmid="28089543" label="36." text="Adler et al., 2017"}} Adler (2017). Optimal regulatory circuit topologies for fold-change detection Cell Syst
- {{cite key="CR37" doi="10.1016/j.cels.2017.06.013" pmid="28750200" label="37." text="Li et al., 2017"}} Li, Liu, Yang (2017). Incoherent inputs enhance the robustness of biological oscillators Cell Syst
- {{cite key="CR38" doi="10.1038/msb.2010.74" pmid="21045819" label="38." text="Cotterell et al., 2010"}} Cotterell, Sharpe (2010). An atlas of gene regulatory networks reveals multiple three-gene mechanisms for interpreting morphogen gradients Mol Syst Biol
- {{cite key="CR39" doi="10.1016/j.cell.2012.08.040" pmid="23039994" label="39." text="Chau et al., 2012"}} Chau (2012). Designing synthetic regulatory networks capable of self-organizing cell polarization Cell
- {{cite key="CR40" doi="10.1038/nature01061" pmid="12239569" label="40." text="Eldar et al., 2002"}} Eldar (2002). Robustness of the BMP morphogen gradient in Drosophila embryonic patterning Nature
- {{cite key="CR41" doi="10.1016/j.cell.2009.06.013" pmid="19703401" label="41." text="Ma et al., 2009"}} Ma (2009). Defining network topologies that can achieve biochemical adaptation Cell
- {{cite key="CR42" doi="10.1038/nature07059" pmid="18580943" label="42." text="Ben-Zvi et al., 2008"}} Ben-Zvi (2008). Scaling of the BMP activation gradient in Xenopus embryos Nature
- {{cite key="CR43" doi="10.1016/j.cels.2019.07.008" pmid="31521602" label="43." text="43."}}  ().
- {{cite key="CR44" doi="10.1371/journal.pcbi.0020051" pmid="16710449" label="44." text="Perkins et al., 2006"}} Perkins (2006). Reverse engineering the gap gene network of Drosophila melanogaster PLoS Comput Biol
- {{cite key="CR45" doi="10.1371/journal.pcbi.1002589" pmid="22807664" label="45." text="Crombach et al., 2012"}} Crombach (2012). Efficient reverse-engineering of a developmental gene regulatory network PLoS Comput Biol
- {{cite key="CR46" doi="10.1016/j.semcdb.2014.06.012" pmid="24956562" label="46." text="Francois et al., 2014"}} Francois (2014). Evolving phenotypic networks in silico Semin Cell Dev Biol
- {{cite key="CR47" doi="10.1088/1478-3975/5/2/026009" pmid="18577806" label="47." text="Francois et al., 2008"}} Francois, Siggia (2008). A case study of evolutionary computation of biochemical adaptation Phys Biol
- {{cite key="CR48" doi="10.1073/pnas.0304532101" pmid="14704282" label="48." text="Francois et al., 2004"}} Francois, Hakim (2004). Design of genetic networks with specified functions by evolution in silico Proc Natl Acad Sci U S A
- {{cite key="CR49" doi="10.1038/msb4100192" pmid="18091725" label="49." text="Francois et al., 2007"}} Francois, Hakim, Siggia (2007). Deriving structure from evolution: metazoan segmentation Mol Syst Biol
- {{cite key="CR50" doi="10.1371/journal.pone.0116258" pmid="25616055" label="50." text="Noman et al., 2015"}} Noman (2015). Evolving robust gene regulatory networks PLoS One
- {{cite key="CR51" doi="10.1186/s12918-017-0499-9" pmid="29197394" label="51." text="Smith et al., 2017"}} Smith, van Sluijs, Fleck (2017). Designing synthetic networks in silico: a generalised evolutionary algorithm approach BMC Syst Biol
- {{cite key="CR52" doi="10.1126/science.1127647" pmid="16873662" label="52." text="Hinton et al., 2006"}} Hinton, Salakhutdinov (2006). Reducing the dimensionality of data with neural networks Science
- {{cite key="CR53" doi="10.1038/nature14539" pmid="26017442" label="53." text="LeCun et al., 2015"}} LeCun, Bengio, Hinton (2015). Deep learning Nature
- {{cite key="CR54" label="54." text="Li et al., 2015"}} Li, Lin, Shen et al. (2015). A convolutional neural network cascade for face detection Proceedings of the IEEE conference on computer vision and pattern recognition
- {{cite key="CR55" label="55." text="Amari et al., 1993"}} Amari (1993). Backpropagation and stochastic gradient descent method Neurocomputing
- {{cite key="CR56" label="56." text="56."}}  ().
- {{cite key="CR57" label="57." text="57."}}  ().
- {{cite key="CR58" label="58." text="58."}}  ().
- {{cite key="CR59" doi="10.1371/journal.pcbi.1003290" pmid="24367245" label="59." text="Molinelli et al., 2013"}} Molinelli (2013). Perturbation biology: inferring signaling networks in cellular systems PLoS Comput Biol
- {{cite key="CR60" label="60." text="Hornik et al., 1989"}} Hornik, Stinchcombe, White (1989). Multilayer feedforward networks are universal approximators Neural Netw
- {{cite key="CR61" label="61." text="61."}}  ().
- {{cite key="CR62" label="62." text="62."}}  ().
- {{cite key="CR63" doi="10.1371/journal.pcbi.1005331" pmid="28114351" label="63." text="Frohlich et al., 2017"}} Frohlich (2017). Scalable parameter estimation for genome-scale biochemical reaction networks PLoS Comput Biol
- {{cite key="CR64" doi="10.15252/msb.20145882" pmid="26174932" label="64." text="Uzkudun et al., 2015"}} Uzkudun, Marcon, Sharpe (2015). Data-driven modelling of a gene regulatory network for cell fate decisions in the growing limb bud Mol Syst Biol
- {{cite key="CR65" doi="10.1016/s0955-0674(03)00017-6" pmid="12648679" label="65." text="Tyson et al., 2003"}} Tyson, Chen, Novak (2003). Sniffers, buzzers, toggles and blinkers: dynamics of regulatory and signaling pathways in the cell Curr Opin Cell Biol
- {{cite key="CR66" doi="10.1038/msb.2011.13" pmid="21451590" label="66." text="Palani et al., 2011"}} Palani, Sarkar (2011). Synthetic conversion of a graded receptor signal into a tunable, reversible switch Mol Syst Biol
- {{cite key="CR67" doi="10.1073/pnas.1517384113" pmid="27035946" label="67." text="Brunton et al., 2016"}} Brunton, Proctor, Kutz (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems Proc Natl Acad Sci U S A
- {{cite key="CR68" doi="10.1016/s0022-5193(69)80016-0" pmid="4390734" label="68." text="Wolpert et al., 1969"}} Wolpert (1969). Positional information and the spatial pattern of cellular differentiation J Theor Biol
- {{cite key="CR69" doi="10.1038/nature02189" pmid="14685241" label="69." text="Clyde et al., 2003"}} Clyde (2003). A self-organizing system of repressor gradients establishes segmental complexity in Drosophila Nature
- {{cite key="CR70" doi="10.1073/pnas.71.10.4135" pmid="4530290" label="70." text="Hopfield et al., 1974"}} Hopfield (1974). Kinetic proofreading: a new mechanism for reducing errors in biosynthetic processes requiring high specificity Proc Natl Acad Sci
- {{cite key="CR71" doi="10.1016/j.jmb.2003.09.049" pmid="14607112" label="71." text="Mangan et al., 2003"}} Mangan, Zaslaver, Alon (2003). The coherent feedforward loop serves as a sign-sensitive delay element in transcription networks J Mol Biol
- {{cite key="CR72" doi="10.1038/nrm2530" pmid="18971947" label="72." text="Novak et al., 2008"}} Novak, Tyson (2008). Design principles of biochemical oscillators Nat Rev Mol Cell Biol
- {{cite key="CR73" doi="10.1038/nature07389" pmid="18971928" label="73." text="Stricker et al., 2008"}} Stricker (2008). A fast, robust and tunable synthetic gene oscillator Nature
- {{cite key="CR74" doi="10.1126/science.275.5302.986" pmid="9020083" label="74." text="Marcand et al., 1997"}} Marcand, Gilson, Shore (1997). A protein-counting mechanism for telomere length regulation in yeast Science
- {{cite key="CR75" doi="10.1126/science.1172005" pmid="19478183" label="75." text="Friedland et al., 2009"}} Friedland (2009). Synthetic gene networks that count Science
- {{cite key="CR76" doi="10.1073/pnas.1508521112" pmid="26598662" label="76." text="Slomovic et al., 2015"}} Slomovic, Pardee, Collins (2015). Synthetic biology devices for in vitro and in vivo diagnostics Proc Natl Acad Sci U S A
- {{cite key="CR77" doi="10.1126/science.aag0511" pmid="27540006" label="77." text="77."}}  ().
- {{cite key="CR78" doi="10.1038/nprot.2014.025" pmid="24457334" label="78." text="Liepe et al., 2014"}} Liepe (2014). A framework for parameter estimation and model selection from experimental data in systems biology using approximate Bayesian computation Nat Protoc
- {{cite key="CR79" label="79." text="79."}}  ().
