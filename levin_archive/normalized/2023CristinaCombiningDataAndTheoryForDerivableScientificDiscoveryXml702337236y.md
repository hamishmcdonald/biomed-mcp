---
title: "Combining data and theory for derivable scientific discovery with AI-Descartes"
year: "2023"
doi: "10.1038/s41467-023-37236-y"
source_format: "xml"
source_path: "levin_archive/papers/2023CristinaCombiningDataAndTheoryForDerivableScientificDiscovery.xml"
quality: "ok"
quality_reasons: ""
---

# Combining data and theory for derivable scientific discovery with AI-Descartes

## Abstract

Scientists aim to discover meaningful formulae that accurately describe experimental data. Mathematical models of natural phenomena can be manually created from domain knowledge and fitted to data, or, in contrast, created automatically from large datasets with machine-learning algorithms. The problem of incorporating prior knowledge expressed as constraints on the functional form of a learned model has been studied before, while finding models that are consistent with prior knowledge expressed via general logical axioms is an open problem. We develop a method to enable principled derivations of models of natural phenomena from axiomatic knowledge and experimental data by combining logical reasoning with symbolic regression. We demonstrate these concepts for Kepler’s third law of planetary motion, Einstein’s relativistic time-dilation law, and Langmuir’s theory of adsorption. We show we can discover governing laws from few data points when logical reasoning is used to distinguish between candidate formulae having similar error on the data.

## Introduction

Artificial neural networks (NN) and statistical regression are commonly used to automate the discovery of patterns and relations in data. NNs return “black-box” models, where the underlying functions are typically used for prediction only. In standard regression, the functional form is determined in advance, so model discovery amounts to parameter fitting. In symbolic regression (SR){{cite key="CR1" label="1." text="Koza, 1992"}}, {{cite key="CR2" label="2." text="Koza, 1994"}}, the functional form is not determined in advance, but is instead composed from operators in a given list (e.g., + , − , × , and ÷) and calculated from the data. SR models are typically more “interpretable” than NN models, and require less data. Thus, for discovering laws of nature in symbolic form from experimental data, SR may work better than NNs or fixed-form regression{{cite key="CR3" doi="10.1126/science.1165893" pmid="19342586" label="3." text="Schmidt et al., 2009"}}; integration of NNs with SR has been a topic of recent research in neuro-symbolic AI{{cite key="CR4" label="4." text="4."}}–{{cite key="CR6" doi="10.1126/sciadv.aay2631" pmid="32426452" label="6." text="6."}}. A major challenge in SR is to identify, out of many models that fit the data, those that are scientifically meaningful. Schmidt and Lipson{{cite key="CR3" doi="10.1126/science.1165893" pmid="19342586" label="3." text="Schmidt et al., 2009"}} identify meaningful functions as those that balance accuracy and complexity. However many such expressions exist for a given dataset, and not all are consistent with the known background theory.

Another approach would be to start from the known background theory, but there are no existing practical reasoning tools that generate theorems consistent with experimental data from a set of known axioms. Automated Theorem Provers (ATPs), the most widely-used reasoning tools, instead solve the task of proving a conjecture for a given logical theory. Computational complexity is a major challenge for ATPs; for certain types of logic, proving a conjecture is undecidable. Moreover, deriving models from a logical theory using formal reasoning tools is especially difficult when arithmetic and calculus operators are involved (e.g., see the work of Grigoryev et al.{{cite key="CR7" doi="10.17323/1609-4514-2002-2-4-647-679" label="7." text="Grigoryev et al., 2002"}} for the case of inequalities). Machine-learning techniques have been used to improve the performance of ATPs, for example, by using reinforcement learning to guide the search process{{cite key="CR8" label="8." text="8."}}. This research area has received much attention recently{{cite key="CR9" label="9." text="9."}}–{{cite key="CR11" label="11." text="11."}}.

Models that are derivable, and not merely empirically accurate, are appealing because they are arguably correct, predictive, and insightful. We attempt to obtain such models by combining a novel mathematical-optimization-based SR method with a reasoning system. This yields an end-to-end discovery system, which extracts formulas from data via SR, and then furnishes either a formal proof of derivability of the formula from a set of axioms, or a proof of inconsistency. We present novel measures that indicate how close a formula is to a derivable formula, when the model is provably non-derivable, and we calculate the values of these measures using our reasoning system. In earlier work combining machine learning with reasoning, Marra et al.{{cite key="CR12" label="12." text="12."}} use a logic-based description to constrain the output of a GAN neural architecture for generating images. Scott et al.{{cite key="CR13" label="13." text="13."}} and Ashok et al.{{cite key="CR14" doi="10.1609/aaai.v35i18.17873" label="14." text="Ashok et al., 2021"}} combine machine-learning tools and reasoning engines to search for functional forms that satisfy prespecified constraints. They augment the initial dataset with new points in order to improve the efficiency of learning methods and the accuracy of the final model. Kubalik et al.{{cite key="CR15" label="15." text="15."}} also exploit prior knowledge to create additional data points. However, these works only consider constraints on the functional form to be learned, and do not incorporate general background-theory axioms (logic constraints that describe the other laws and unmeasured variables that are involved in the phenomenon).

## Results

## Discovery as a formal mathematical problem

Our automated scientific discovery method aims to discover an unknown *symbolic model**y* = *f* *(**x**) (bold letters indicate vectors) where **x** is the vector (*x*1, …, *x**n*) of independent variables, and *y* is the dependent variable. The discovered model *f* (an approximation of *f* *) should fit a collection of *m* data points, ((**X**1, *Y* 1), ⋯  , (**X***m*, *Y**m*)), be derivable from a background theory, have low complexity and bounded prediction error. More specifically, the inputs to our system are 4-tuples \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \langle {{{{{{{\mathcal{B}}}}}}}},{{{{{{{\mathcal{C}}}}}}}},{{{{{{{\mathcal{D}}}}}}}},{{{{{{{\mathcal{M}}}}}}}}\rangle⟨B,C,D,M⟩ as follows.Background Knowledge \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B: a set of domain-specific axioms expressed as logic formulae. They involve **x**, *y*, and possibly more variables that are necessary to formulate the background theory. In this work we focus mainly on first-order-logic formulae with equality, inequality and basic arithmetic operators. We assume that the background theory \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B is *complete*, that is, it contains all the axioms necessary to comprehensively explain the phenomena under consideration, and *consistent*, that is, the axioms do not contradict one another. These two assumptions guarantee that there exists a unique derivable function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}fB that logically represents the variable of interest *y*. Note that although the derivable function is unique, there may exist different functional forms that are equivalent on the domain of interest. Considering the domain with two points {0, 1} for a variable *x*, the two functional forms *f* (*x*) = *x* and *f* (*x*) = *x*2 both define the same function.A Hypothesis Class \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{C}}}}}}}}C: a set of admissible symbolic models defined by a grammar, a set of invariance constraints to avoid redundant expressions (e.g., *A* + *B* is equivalent to *B* + *A*) and constraints on the functional form (e.g., monotonicity).Data \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{D}}}}}}}}D: a set of *m* examples, each providing certain values for *x*1, …, *x**n*, and *y*.Modeler Preferences \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{M}}}}}}}}M: a set of numerical parameters (e.g., error bounds on accuracy).

## Generalized notion of distance

In general, there may not exist a function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 f\in {{{{{{{\mathcal{C}}}}}}}}f∈C that fits the data exactly and is derivable from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B. This could happen because the symbolic model generating the data might not belong to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{C}}}}}}}}C, the sensors used to collect the data might give noisy measurements, or the background knowledge might be inaccurate or incomplete. To quantify the compatibility of a symbolic model with data and background theory, we introduce the notion of *distance* between a model *f* and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B. Roughly, it reflects the error between the predictions of *f* and the predictions of a formula \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}fB derivable from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B (thus, the distance equals zero when *f* is derivable from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B). Figure 1 provides a visualization of these two notions of distance for the problem of learning Kepler’s third law of planetary motion from solar-system data and background theory.Fig. 1Visualization of relevant sets and their distances.The numerical data, background theory, and a discovered model are depicted for Kepler’s third law of planetary motion giving the orbital period of a planet in the solar system. The data consists of measurements (*m*1, *m*2, *d*, *p*) of the mass of the sun *m*1, the orbital period *p* and mass *m*2 for each planet and its distance *d* from the sun. The background theory amounts to Newton’s laws of motion, i.e., the formulae for centrifugal force, gravitational force, and equilibrium conditions. The 4-tuples (*m*1, *m*2, *d*, *p*) are projected into (*m*1 + *m*2, *d*, *p*). The blue manifold represents solutions of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}fB, which is the function derivable from the background-theory axioms that represents the variable of interest. The gray manifold represents solutions of the discovered model *f*. The double arrows indicate the distances *β* ( *f* ) and *ε*( *f* ).

## Integration of statistical and symbolic AI

Our system consists mainly of an SR module and a reasoning module. The SR module returns multiple candidate symbolic models (or formulae) expressing *y* as a function of *x*1, …, *x**n* and that fit the data. For each of these models, the system outputs the distance *ε*( *f* ) between *f* and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{D}}}}}}}}D and the distance *β*( *f* ) between *f* and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B. We will also be referring to *ε*( *f* ) and *β*( *f* ) as errors.

These functions are also tested to see if they satisfy the specified constraints on the functional form (in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{C}}}}}}}}C) and the modeler-specified level of accuracy and complexity (in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{M}}}}}}}}M). When the models are passed to the reasoning module (along with the background theory \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B), they are tested for derivability. If a model is found to be derivable from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B, it is returned as the chosen model for prediction; otherwise, if the reasoning module concludes that no candidate model is derivable, it is necessary to either collect additional data or add constraints. In this case, the reasoning module will return a quality assessment of the input set of candidate hypotheses based on the distance *β*, removing models that do not satisfy the modeler-specified bounds on *β*. The distance (or error) *β* is computed between a function (or formula) *f*, derived from numerical data, and the derivable function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}fB which is implicitly defined by the set of axioms in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B and is logically represented by the variable of interest *y*. The distance between the function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}fB and any other formula *f* depends only on the background theory and the formula *f* and not on any particular functional form of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}fB. Moreover, the reasoning module can prove that a model is not derivable by returning counterexample points that satisfy \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B but do not fit the model.

## Interplay between data and theory in AI-Descartes

SR is typically solved with genetic programming (GP){{cite key="CR1" label="1." text="Koza, 1992"}}–{{cite key="CR3" doi="10.1126/science.1165893" pmid="19342586" label="3." text="Schmidt et al., 2009"}}, {{cite key="CR16" label="16." text="16."}}, however methods based on mixed-integer nonlinear programming (MINLP) have recently been proposed{{cite key="CR17" label="17." text="17."}}–{{cite key="CR19" doi="10.1007/s10107-018-1289-x" label="19." text="Cozad et al., 2018"}}. In this work, we develop a new MINLP-based SR solver (described in the Supplementary Information). The input consists of a subset of the operators {\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 +,-, \times , \div ,\, \sqrt {\,} , \log ,\exp+,−,×,÷,,log,exp}, an upper bound on expression complexity, and an upper bound on the number of constants used that do not equal 1. Given a dataset, the system formulates multiple MINLP instances to find an expression that minimizes the least-square error. Each instance is solved approximately, subject to a time limit. Both linear and nonlinear constraints can be imposed. In particular, dimensional consistency is imposed when physical dimensions of variables are available.

We use KeYmaera X{{cite key="CR20" label="20." text="20."}} as a reasoning tool; it is an ATP for hybrid systems and combines different types of reasoning: deductive, real-algebraic, and computer-algebraic reasoning. We also use Mathematica{{cite key="CR21" label="21." text="21."}} for certain types of analysis of symbolic expressions. While a formula found by any grammar-based system (such as an SR system) is syntactically correct, it may contradict the axioms of the theory or not be derivable from them. In some cases, a formula may not be derivable as the theory may not have enough axioms; the formula may be provable under an extended axiom set or an alternative one (e.g., using a relativistic set of axioms rather than a “Newtonian” one).

An overview of our system seen as a discovery cycle is shown in Fig. 2. Our discovery cycle is inspired by Descartes who advanced the scientific method and emphasized the role that logical deduction, and not empirical evidence alone, plays in forming and validating scientific discoveries. Our present approach differs from implementations of the scientific method that obtain hypotheses from theory and then check them against data; instead we obtain hypotheses from data and assess them against theory. A more detailed schematic of the system is depicted in Fig. 3, where the colored components correspond to the system we present in this work, and the gray components refer to standard techniques for scientific discovery that we have not yet integrated into our current implementation.Fig. 2An interpretation of the scientific method as implemented by our system.The colors match the respective components of the system in Fig. 3.Fig. 3System overview.Colored components correspond to our system, and gray components indicate standard techniques for scientific discovery (human-driven or artificial) that have not been integrated into the current system. The colors match the respective components of the discovery cycle of Fig. 2. The present system generates hypotheses from data using symbolic regression, which are posed as conjectures to an automated deductive reasoning system, which proves or disproves them based on background theory or provides reasoning-based quality measures.

## Experimental validation

We tested the different capabilities of our system on three problems (more details in the Methods section). First, we considered the problem of deriving Kepler’s third law of planetary motion, providing reasoning-based measures to analyze the quality and generalizablity of the generated formulae. Extracting this law from experimental data is challenging, especially when the masses involved are of very different magnitudes. This is the case for the solar system, where the solar mass is much larger than the planetary masses. The reasoning module helps in choosing between different candidate formulae and identifying the one that generalizes well: using our data and theory integration we were able to re-discover Kepler’s third law. We then considered Einstein’s time-dilation formula. Although we did not recover this formula from data, we used the reasoning module to identify the formula that generalizes best. Moreover, analyzing the reasoning errors with two different sets of axioms (one with “Newtonian” assumptions and one relativistic), we were able to identify the theory that better explains the phenomenon. Finally, we considered Langmuir’s adsorption equation, whose background theory contains material-dependent coefficients. By relating these coefficients to the ones in the SR-generated models via existential quantification, we were able to logically prove one of the extracted formulae.

## Discussion

We have demonstrated the value of combining logical reasoning with symbolic regression in obtaining meaningful symbolic models of physical phenomena, in the sense that they are consistent with background theory and generalize well in a domain that is significantly larger than the experimental data. The synthesis of regression and reasoning yields better models than can be obtained by SR or logical reasoning alone.

Improvements or replacements of individual system components and introduction of new modules such as abductive reasoning or experimental design{{cite key="CR22" label="22." text="22."}} (not described in this work for the sake of brevity) would extend the capabilities of the overall system. A deeper integration of reasoning and regression can help synthesize models that are both data driven and based on first principles, and lead to a revolution in the scientific discovery process. The discovery of models that are consistent with prior knowledge will accelerate scientific discovery, and enable going beyond existing discovery paradigms.

## Methods

We next describe in detail the methodologies used to address the three problems studied to validate our method: Kepler’s third law of planetary motion, relativistic time dilation, and Langmuir’s adsorption equation.

## Kepler’s third law of planetary motion

Kepler’s law relates the distance *d* between two bodies (e.g., the sun and a planet in the solar system) and their orbital periods. It can be expressed as1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p=\sqrt{\frac{4{\pi }^{2}{d}^{3}}{G\left({m}_{1}+{m}_{2}\right)}} \,,p=4π2d3Gm1+m2,where *p* is the period, *G* is the gravitational constant, and *m*1 and *m*2 are the two masses. It can be derived using the following axioms of the background theory \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B, describing the center of mass (axiom K1), the distance between bodies (axiom K2), the gravitational force (axiom K3), the centrifugal force (axiom K4), the force balance (axiom K5), and the period (axiom K6):2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{array}{lll}{{{{{{{\rm{K}}}}}}}}1.\quad \,{{\mbox{Center of mass}}}\,\quad \hfill && {m}_{1}{d}_{1}={m}_{2}{d}_{2}\hfill\\ {{{{{{{\rm{K}}}}}}}}2.\quad \,{{\mbox{Distance between bodies}}}\, \hfill && d={d}_{1}+{d}_{2}\hfill\\ {{{{{{{\rm{K}}}}}}}}3.\quad \,{{\mbox{Gravitational force}}}\,\hfill && {F}_{g}=\frac{G{m}_{1}{m}_{2}}{{d}^{2}}\hfill\\ {{{{{{{\rm{K}}}}}}}}4.\quad \,{{\mbox{Centrifugal force}}}\,\quad \hfill && {F}_{c}={m}_{2}{d}_{2}{w}^{2}\hfill\\ {{{{{{{\rm{K}}}}}}}}5.\quad \,{{\mbox{Force balance}}}\,\quad \hfill && {F}_{g}={F}_{c}\hfill\\ {{{{{{{\rm{K}}}}}}}}6.\quad \,{{\mbox{Period definition}}}\,\quad \hfill && p=\frac{2\pi }{w}\hfill\\ {{{{{{{\rm{K}}}}}}}}7.\quad \,{{\mbox{Positivity constraints}}}\, \hfill && {m}_{1} \, > \, 0,\, {m}_{2} \, > \, 0,\, p \, > \, 0,\, {d}_{1} \, > \, 0,\, {d}_{2} \, > \, 0.\end{array}K1.Center of massm1d1=m2d2K2.Distance between bodiesd=d1+d2K3.Gravitational forceFg=Gm1m2d2K4.Centrifugal forceFc=m2d2w2K5.Force balanceFg=FcK6.Period definitionp=2πwK7.Positivity constraintsm1>0,m2>0,p>0,d1>0,d2>0.

We consider three real-world datasets: planets of the solar system (from the NASA Planetary Fact Sheet{{cite key="CR23" label="23." text="23."}}), the solar-system planets along with exoplanets from Trappist-1 and the GJ 667 system (from the NASA exoplanet archive{{cite key="CR24" label="24." text="24."}}), and binary stars{{cite key="CR25" label="25." text="Novaković, 2007"}}. These datasets contain measurements of pairs of masses (a sun and a planet for the first two, and two suns for the third), the distance between them, and the orbital period of the planet around its sun in the first two datasets or the orbital period around the common center of mass in the third dataset. The data we use is given in the Supplementary Information. Note that the dataset does not contain measurements for a number of variables in the axiom system, such as *d*1, *d*2, *F**g*, etc.

The goal is to recover Kepler’s third law (Eq. (1)) from the data, that is, to obtain *p* as the above-stated function of *d*, *m*1 and *m*2.

The SR module takes as input the set of operators {\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 +,-, \times , \div ,+,−,×,÷,√ } and outputs a set of candidate formulas. None of the formulae obtained via SR are derivable, though some are close approximations to derivable formulae. We evaluate the quality of these formulae by writing a logic program for calculating the error *β* of a formula with respect to a derivable formula. We use three measures, defined below, to assess the correctness of a data-driven formula from a reasoning viewpoint: the *pointwise reasoning error*, the *generalization reasoning error*, and *variable dependence*.

## Pointwise reasoning error

The key idea is to compute a distance between a formula generated from the numerical data and some derivable formula that is implicitly defined by the axiom set. The distance is measured by the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {l}_{2}l2 or \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {l}_{\infty}l∞ norm applied to the differences between the values of the numerically-derived formula and a derivable formula at the points in the dataset. This definition can be extended to other norms.

We compute the relative error of numerically derived formula *f* (**x**) applied to the *m* data points **X***i* (*i* = 1, …, *m*) with respect to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{\bf{x}}}}}}}})fB(x), derivable from the axioms via the following expressions:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{2}^{r}=\sqrt{\mathop{\sum }\limits_{i=1}^{m}{\left(\frac{f({{{{{{{{\bf{X}}}}}}}}}^{i})-{f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{{\bf{X}}}}}}}}}^{i})}{{f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{{\bf{X}}}}}}}}}^{i})}\right)}^{2}}\quad \,{{\mbox{and}}}\,\quad {\beta }_{\infty }^{r}=\mathop{\max }\limits_{1\le i\le m}\left\{\frac{|\, f({{{{{{{{\bf{X}}}}}}}}}^{i})-{f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{{\bf{X}}}}}}}}}^{i})|}{|\, {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{{\bf{X}}}}}}}}}^{i})|}\right\}β2r=∑i=1mf(Xi)−fB(Xi)fB(Xi)2andβ∞r=max1≤i≤m∣f(Xi)−fB(Xi)∣∣fB(Xi)∣where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{{\bf{X}}}}}}}}}^{i})fB(Xi) denotes a derivable formula for the variable of interest *y* evaluated at the data point **X***i*.

The KeYmaera formulation of these two measures for the first formula of Table 1 can be found in the Supplementary Information. Absolute-error variants of the first and second expressions in Eq. (3) are denoted by \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{2}^{a},{\beta }_{\infty }^{a}β2a,β∞a, respectively. The numerical (data) error measures \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{r}ε∞r are defined by replacing \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{{\bf{X}}}}}}}}}^{i})fB(Xi) by *Y**i* in Eq. (3). Analogous to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{2}^{a}β2a and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty }^{a}β∞a, we also define absolute-numerical-error measures \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{a}ε2a and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{a}ε∞a.Table 1Error values of candidate solutions for the Kepler dataset12345678910DatasetCandidate formulanumerical errorpoint. reas. err.gen. reas. errordependencies*p* =\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{r}ε∞r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{2}^{r}β2r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty }^{r}β∞r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{r}β∞,Sr*m*1*m*2*d*Solar\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{0.1319{d}^{3}}0.1319d30.01290.00640.01460.00520.0052001\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{0.1316({d}^{3}+d)}0.1316(d3+d)1.93481.74981.93851.75331.7559000(0.03765*d*3 + *d*2)/(2 + *d*)0.31020.27660.30950.27580.2758000Exoplanet\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{0.1319{d}^{3}/{m}_{1}}0.1319d3/m10.08450.08190.02310.00520.0052001\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{{m}_{1}^{2}{m}_{2}^{3}/d+0.1319\,{d}^{3}/{m}_{1}}m12m23/d+0.1319d3/m10.19880.16360.13200.1097>550000\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{(1-0.7362{m}_{1}){d}^{3}/2}(1−0.7362m1)d3/21.22460.46971.24180.46860.4686001Binary stars\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 1/({d}^{2}{m}_{1}^{2})+1/(d{m}_{2}^{2})-{m}_{1}^{3}{m}_{2}^{2}+\sqrt{0.4787{d}^{3}/{m}_{2}+{d}^{2}{m}_{2}^{2}}1/(d2m12)+1/(dm22)−m13m22+0.4787d3/m2+d2m220.00230.00150.00590.0050Timeout000\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 (\sqrt{{d}^{3}}+{m}_{1}^{3}{m}_{2}/\sqrt{d})/\sqrt{{m}_{1}+{m}_{2}}(d3+m13m2/d)/m1+m20.00320.00310.00380.0031Timeout000\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{{d}^{3}/(0.9967{m}_{1}+{m}_{2})}d3/(0.9967m1+m2)0.00580.00530.00140.00080.0020111Numerical error values, pointwise reasoning error values, and generalization error values are shown. We also give an analysis of the variable dependence of candidate solutions. For simplicity of notation, in the table we use the variables *d*, *m*1, *m*2 and *p*, while referring to the scaled counterparts. We assume that all the errors are relative.

Table 1 reports in columns 5 and 6 the values of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{2}^{r}β2r and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty }^{r}β∞r, respectively. It also reports the relative numerical errors \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{r}ε∞r in columns 3 and 4, measured by the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {l}_{2}l2 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {l}_{\infty}l∞ norms, respectively, for the candidate expressions given in column 2 when evaluated on the points in the dataset. We minimize the absolute \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {l}_{2}l2 error \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{a}ε2a (and not the relative error \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r), when obtaining candidate expressions via symbolic regression.

The pointwise reasoning errors *β*2 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty }β∞ are not very informative if SR yields a low-error candidate expression (measured with respect to the data), and the data itself satisfies the background theory up to a small error, which indeed is the case with the data we use; the reasoning errors and numerical errors are very similar.

## Generalization reasoning error

Even when one can find a function that fits given data points well, it is challenging to obtain a function that generalizes well, that is, one which yields good results at points of the domain not equal to the data points. Let \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{r}β∞,Sr be calculated for a candidate formula *f* (**x**) over a domain *S* that is not equal to the original set of data points as follows:4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{r}=\mathop{\max }\limits_{{{{{{{{\bf{x}}}}}}}}\in S}\left\{\frac{|\, f({{{{{{{\bf{x}}}}}}}})-{f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{\bf{x}}}}}}}})|}{|\, {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{\bf{x}}}}}}}})|}\right\} \, ,β∞,Sr=maxx∈S∣f(x)−fB(x)∣∣fB(x)∣,where we consider the relative error and, as before, the function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{\bf{x}}}}}}}})fB(x) is not known, but is implicitly defined by the axioms in the background theory. We call this measure the *relative generalization reasoning error*. If we do not divide by \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}_{{{{{{{{\mathcal{B}}}}}}}}}({{{{{{{\bf{x}}}}}}}})fB(x) in the above expression, we get the corresponding *absolute* version \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{a}β∞,Sa. For the Kepler dataset, we let *S* be the smallest multi-dimensional interval (or Cartesian product of intervals on the real line) containing all data points. In column 7 of Table 1, we show the relative generalization reasoning error \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{r}β∞,Sr on the Kepler datasets with *S* defined as above. If this error is roughly the same as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty }^{r}β∞r the pointwise relative reasoning error for \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {l}_{\infty}l∞ (e.g., for the solar system dataset) then the formula extracted from the numerical data is as accurate at points in *S* as it is at the original data points.

## Variable dependence

In order to check if the functional dependence of a candidate formula on a specific variable is accurate, we compute the generalization error over a domain \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {S}^{{\prime} }S′ where the domain of this variable is extended by an order of magnitude beyond the smallest interval containing the values of the variable in the dataset. Thus we can check whether there exist special conditions under which the formula does not hold. We modify the endpoints of an interval by one order of magnitude, one variable at a time. If we notice an increase in the generalization reasoning error while modifying intervals for one variable, we deem the candidate formula as missing a dependency on that variable. A missing dependency might occur, for example, because the exponent for a variable is incorrect, or that variable is not considered at all when it should be. One can get further insight into the type of dependency by analyzing how the error varies (e.g., linearly or exponentially). Table 1 provides, in columns 8–10, results regarding the candidate formulae for Kepler’s third law. For each formula, the dependencies on *m*1, *m*2, and *d* are indicated by 1 or 0 (for correct or incorrect dependency). For example, the candidate formula \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p=\sqrt{0.1319{d}^{3}}p=0.1319d3 for the solar system does not depend on either mass, and the dependency analysis suggests that the formula approximates well the phenomenon in the solar system, but not for larger masses.

The best formula for the binary-star dataset, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{{d}^{3}/(0.9967{m}_{1}+{m}_{2})}d3/(0.9967m1+m2), has no missing dependency (all ones in columns 8–10), that is, it generalizes well; increasing the domain along any variable does not increase the generalized reasoning error.

Figure 4 provides a visualization of the two errors \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{2}^{r}β2r for the first three functions of Table 1 (solar-system dataset) and the ground truth \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}^{*}f*.Fig. 4Depiction of symbolic models for Kepler’s third law of planetary motion giving the orbital period of a planet in the solar system.The models produced by our SR system are represented by points (*ε*, *β*), where *ε* represents distance to data, and *β* represents distance to background theory. Both distances are computed with an appropriate norm on the scaled data.

## Relativistic time dilation

Einstein’s theory of relativity postulates that the speed of light is constant, and implies that two observers in relative motion to each other will experience time differently and observe different clock frequencies. The frequency \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\mathcal{f}}}}f for a clock moving at speed *v* is related to the frequency \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{f}}}}}_{0}f0 of a stationary clock by the formula5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{{{{\mathcal{f}}}}}-{{{{\mathcal{f}}}}}_{0}}{{{{{\mathcal{f}}}}}_{0}}=\sqrt{1-\frac{{v}^{2}}{{c}^{2}}}-1 \,,f−f0f0=1−v2c2−1,where *c* is the speed of light. This formula was recently confirmed experimentally by Chou et al.{{cite key="CR26" doi="10.1126/science.1192720" pmid="20929843" label="26." text="Chou et al., 2010"}} using high precision atomic clocks. We test our system on the experimental data reported by Chou et al.{{cite key="CR26" doi="10.1126/science.1192720" pmid="20929843" label="26." text="Chou et al., 2010"}} which consists of measurements of *v* and associated values of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 (\;{{{\mathcal{f}}}}-{{{{{\mathcal{f}}}}}_{0}})/{{{{{\mathcal{f}}}}}_{0}}(f−f0)/f0, reproduced in the Supplementary Information. We take the axioms for derivation of the time dilation formula from the work of Behroozi{{cite key="CR27" doi="10.1119/1.4895356" label="27." text="Behroozi, 2014"}} and Smith{{cite key="CR28" doi="10.1088/0143-0807/32/6/012" label="28." text="Smith, 2011"}}. These are also listed in the Supplementary Information and involve variables that are not present in the experimental data.

In Table 2 we give some functions obtained by our SR module (using {\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 +,-, \times , \div ,+,−,×,÷,√ } as the set of input operators) along with the numerical errors of the associated functions and generalization reasoning errors. The sixth column gives the set *S* as an interval for *v* for which our reasoning module can verify that the absolute generalization reasoning error of the function in the first column is at most 1. The last column gives the interval for *v* for which we can verify a relative generalization reasoning error of at most 2%. Even though the last function has low relative error according to this metric, it can be ruled out as a reasonable candidate if one assumes the target function should be continuous (it has a singularity at *v* = 1). Thus, even though we cannot obtain the original function, we obtain another which generalizes well, as it yields excellent predictions for a very large range of velocities.Table 2Candidate functions derived from time dilation data, and associated error valuesCandidateNumerical Error AbsoluteNumerical Error Relative*S* s.t. Absolute*S* s.t. RelativeformulaGen. Reas. ErrorGen. Reas. Error\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\mathcal{f}}}}f =\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{a}ε2a\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{a}ε∞a\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{r}ε∞r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{a}\le 1β∞,Sa≤1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }_{\infty,S}^{r}\le .02β∞,Sr≤.02−0.00563*v*20.38220.30671.08110.001837 ≤ *v* ≤ 11537 ≤ *v* ≤ 108\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{v}{1+0.00689v}-vv1+0.00689v−v0.31520.20971.01250.006937 ≤ *v* ≤ 4937 ≤ *v* ≤ 38\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 -0.00537\frac{{v}^{2}\sqrt{v+{v}^{2}}}{(v-1)}−0.00537v2v+v2(v−1)0.30270.22991.25440.002137 ≤ *v* ≤ 9837 ≤ *v* ≤ 109\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 -0.00545\frac{{v}^{4}}{\sqrt{{v}^{2}+{v}^{-2}}(v-1)}−0.00545v4v2+v−2(v−1)0.32380.25311.13080.001037 ≤ *v* ≤ 12637 ≤ *v* ≤ 107The values of *v* are defined in *m*/*s*.

In this case, our system can also help rule out alternative axioms. Consider replacing the axiom that the speed of light is a constant value *c* by a “Newtonian” assumption that light behaves like other mechanical objects: if emitted from an object with velocity *v* in a direction perpendicular to the direction of motion of the object, it has velocity \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{{v}^{2}+{c}^{2}}v2+c2. Replacing *c* by \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sqrt{{v}^{2}+{c}^{2}}v2+c2 (in axiom R2 in the Supplementary Information to obtain R2’) produces a self-consistent axiom system (as confirmed by the theorem prover), albeit one leading to no time dilation. Our reasoning module concludes that none of the functions in Table 2 is compatible with this updated axiom system: the absolute generalization reasoning error is greater than 1 even on the dataset domain, as well as the pointwise reasoning error. Consequently, the data is used indirectly to discriminate between axiom systems relevant for the phenomenon under study; SR poses only accurate formulae as conjectures.

## Langmuir’s adsorption equation

The Langmuir adsorption equation (Nobel Prize in Chemistry, 1932){{cite key="CR29" doi="10.1021/ja02242a004" label="29." text="Langmuir, 1918"}} describes a chemical process in which gas molecules contact a surface, and relates the loading *q* on the surface to the pressure *p* of the gas:6\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 q=\frac{{q}_{\max }{K}_{{{{{{{{\rm{a}}}}}}}}}p}{1+{K}_{{{{{{{{\rm{a}}}}}}}}}p} \, .q=qmaxKap1+Kap.

The constants \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{\max }qmax and *K**a* characterize the maximum loading and the adsorption strength, respectively. A similar model for a material with two types of adsorption sites yields:7\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 q=\frac{{q}_{\max\!,1}{K}_{{{{{{{{\rm{a}}}}}}}},1}p}{1+{K}_{{{{{{{{\rm{a}}}}}}}},1}p}+\frac{{q}_{\max\!,2}{K}_{{{{{{{{\rm{a}}}}}}}},2}p}{1+{K}_{{{{{{{{\rm{a}}}}}}}},2}p} \,,q=qmax,1Ka,1p1+Ka,1p+qmax,2Ka,2p1+Ka,2p,with parameters for maximum loading and adsorption strength on each type of site. The parameters in Eqs. (6) and (7) fit experimental data using linear or nonlinear regression, and depend on the material, gas, and temperature.

We used data from Langmuir’s 1918 publication{{cite key="CR29" doi="10.1021/ja02242a004" label="29." text="Langmuir, 1918"}} for methane adsorption on mica at a temperature of 90 K, and also data from the work of Sun et al.{{cite key="CR30" doi="10.1021/jp9730196" label="30." text="Sun et al., 1998"}} (Table 1) for isobutane adsorption on silicalite at a temperature of 277 K. In both cases, observed values of *q* are given for specific values of *p*; the goal is to express *q* as a function of *p*. We give the SR module the operators { + , − , × , ÷}, and obtain the best fitting functions with two and four constants. The code ran for 20 minutes on 45 cores, and seven of these functions are displayed for each dataset.

To encode the background theory, following Langmuir’s original theory{{cite key="CR29" doi="10.1021/ja02242a004" label="29." text="Langmuir, 1918"}}, we elicited the following set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{A}}}}}}}}A of axioms:8\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{array}{lll}{{{{{{{\rm{L}}}}}}}}1.\quad \,{{\mbox{Site balance}}}\,\hfill &&{S}_{0}=S+{S}_{{{{{{{{\rm{a}}}}}}}}} \hfill \\ {{{{{{{\rm{L}}}}}}}}2.\quad \,{{\mbox{Adsorption rate model}}}\,\hfill &&{r}_{{{{{{{{\rm{ads}}}}}}}}}={k}_{{{{{{{{\rm{ads}}}}}}}}}pS \hfill \\ {{{{{{{\rm{L}}}}}}}}3.\quad \,{{\mbox{Desorption rate model}}}\,\hfill &&{r}_{{{{{{{{\rm{des}}}}}}}}}={k}_{{{{{{{{\rm{des}}}}}}}}}{S}_{{{{{{{{\rm{a}}}}}}}}} \hfill \\ {{{{{{{\rm{L}}}}}}}}4.\quad \,{{\mbox{Equilibrium assumption}}}\,\hfill &&{r}_{{{{{{{{\rm{ads}}}}}}}}}={r}_{{{{{{{{\rm{des}}}}}}}}} \hfill \\ {{{{{{{\rm{L}}}}}}}}5.\quad \,{{\mbox{Mass balance on}}}\,q \hfill &&q={S}_{{{{{{{{\rm{a}}}}}}}}}. \hfill\end{array}L1.Site balanceS0=S+SaL2.Adsorption rate modelrads=kadspSL3.Desorption rate modelrdes=kdesSaL4.Equilibrium assumptionrads=rdesL5.Mass balance onqq=Sa.

Here, *S*0 is the total number of sites, of which *S* are unoccupied and *S**a* are occupied (L1). The adsorption rate *r*ads is proportional to the pressure *p* and the number of unoccupied sites (L2). The desorption rate *r*des is proportional to the number of occupied sites (L3). At equilibrium, *r*ads = *r*des (L4), and the total amount adsorbed, *q*, is the number of occupied sites (L5) because the model assumes each site adsorbs at most one molecule. Langmuir solved these equations to obtain9\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 q=\frac{{S}_{0}({k}_{{{{{{{{\rm{ads}}}}}}}}}/{k}_{{{{{{{{\rm{des}}}}}}}}})p}{1+({k}_{{{{{{{{\rm{ads}}}}}}}}}/{k}_{{{{{{{{\rm{des}}}}}}}}})p} \,,q=S0(kads/kdes)p1+(kads/kdes)p,which corresponds to Eq. (6), where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{\max }={S}_{0}qmax=S0 and *K*a = *k*ads/*k*des. An axiomatic formulation for the multi-site Langmuir expression is described in the Supplementary Information. Additionally, constants and variables are constrained to be positive (e.g., *S*0 > 0, *S* > 0, and *S*a > 0) or non-negative (e.g., *q* ≥ 0).

The logic formulation to prove is:10\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 ({{{{{{{\mathcal{C}}}}}}}}\wedge {{{{{{{\mathcal{A}}}}}}}})\to f \,,(C∧A)→f,where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{C}}}}}}}}C is the conjunction of the non-negativity constraints, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{A}}}}}}}}A is a conjunction of the axioms, the union of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{C}}}}}}}}C and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{A}}}}}}}}A constitutes the background theory \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{B}}}}}}}}B, and *f* is the formula we wish to prove.

SR can only generate numerical expressions involving the (dependent and independent) variables occurring in the input data, with certain values for constants; for example, the expression *f* = *p*/(0.709*p* + 0.157). The expressions built from variables and constants from the background theory, such as Eq. (9), involve the constants (in their symbolic form) explicitly: for example, *k*ads and *k*des appear explicitly in Eq. (9) while SR only generates a numerical instance of the ratio of these constants. Thus, we cannot use Formula (10) directly to prove formulae generated from SR. Instead, we replace each numerical constant of the formula by a logic variable *c**i* : for example, the formula *f* = *p*/(0.709*p* + 0.157) is replaced by \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}^{{\prime} }=p/({c}_{1}p+{c}_{2})f′=p/(c1p+c2), introducing two new variables *c*1 and *c*2. We then quantify the new variables existentially, and define a new set of non-negativity constraints \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{{\mathcal{C}}}}}}}}}^{{\prime} }C′. In the example above we will have \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{{\mathcal{C}}}}}}}}}^{{\prime} }={c}_{1} \, > \, 0\,\wedge \,{c}_{2} \, > \, 0C′=c1>0∧c2>0.

The final formulation to prove is:11\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \exists {c}_{1}\cdots \exists {c}_{n} ({{{{{{{\mathcal{C}}}}}}}}\wedge {{{{{{{\mathcal{A}}}}}}}})\to (\,{f}^{{\prime} }\wedge {{{{{{{{\mathcal{C}}}}}}}}}^{{\prime} }).∃c1⋯∃cn(C∧A)→(f′∧C′).

For example, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}^{{\prime} }=\, p/({c}_{1}p+{c}_{2})f′=p/(c1p+c2) is proved true if the reasoner can prove that there exist values of *c*1 and *c*2 such that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {f}^{{\prime} }f′ satisfies the background theory \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{A}}}}}}}}A and the constraints \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{C}}}}}}}}C. Here *c*1 and *c*2 can be functions of constants *k*ads, *k*des, *S*0, and/or real numbers, but not the variables *q* and *p*.

We also consider background knowledge in the form of a list of desired properties of the relation between *p* and *q*, which helps trim the set of candidate formulae. Thus, we define a collection \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{K}}}}}}}}K of constraints on *f*, where *q* = *f* ( *p*), enforcing monotonicity or certain types of limiting behavior (see Supplementary Information). We use Mathematica{{cite key="CR21" label="21." text="21."}} to verify that a candidate function satisfies the constraints in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{K}}}}}}}}K.

In Table 3, column 1 gives the data source, and column 2 gives the “hyperparameters” used in our SR experiments: we allow either two or four constants in the derived expressions. Furthermore, as the first constraint C1 from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{K}}}}}}}}K can be modeled by simply adding the data point *p* = *q* = 0, we also experiment with an “extra point”.Table 3Results on two datasets for the Langmuir problem1234567DataConditionCandidate formulaNumerical ErrorKeYmaera\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{K}}}}}}}}K*q* =\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{r}ε∞rprovabilityconstr.Langmuir{{cite key="CR29" doi="10.1021/ja02242a004" label="29." text="Langmuir, 1918"}} (Table IX)2 const.*f*1:   (*p*2 + 2*p* − 1)/(0.00888*p*2 + 0.118*p*)0.06310.0486Timeout2/5*f*2:   *p*/(0.00927*p* + 0.0759) *0.17990.1258Yes5/54 const.*f*3:   (*p*2 − 10.5*p* − 15)/(0.00892*p*2 − 1.23)0.04430.0295Timeout2/5*f*4:   (8.86*p* + 13.9)/(0.0787*p* + 1)0.06580.0465No4/5*f*5:   *p*2/(0.00895*p*2 + 0.0934*p* − 0.0860)0.07590.0496No2/54 const. extra-point*f*6:   (*p*2 + *p*)/(0.00890*p*2 + 0.106*p* −0.0311)0.06830.0470Timeout2/5*f*7:   (112*p*2 − *p*)/(*p*2 + 10.4*p* − 9.66)0.07710.0532Timeout3/5Sun et al.{{cite key="CR30" doi="10.1021/jp9730196" label="30." text="Sun et al., 1998"}} (Table 1)2 const.*g*1:   (*p* + 3)/(0.584*p* + 4.01)0.16250.1007No4/5*g*2:   *p*/(0.709*p* + 0.157)0.96800.5120Yes5/54 const.*g*3:   (0.0298*p*2 + 1)/(0.0185*p*2 + 1.16) − 0.000905/*p*20.10530.0538Timeout2/5*g*4:   1/(*p*2 + 1) + (2.53*p* − 1)/(1.54*p* + 2.77)0.13000.0725Timeout3/54 const. extra-point*g*5:   (1.74*p*2 + 7.61*p*)/(*p*2 + 9.29*p* + 0.129)0.11190.0996Timeout5/5*g*6:   (0.226*p*2 + 0.762*p* − 7.62 ⋅ 10−4)/(0.131*p*2 + *p*)0.15400.0935Timeout2/5*g*7:   (4.78*p*2 + 26.6*p*)/(2.71*p*2 + 30.4*p* + 1)0.12390.1364Timeout5/5(* This expression is also generated when using four constants, and also when the extra point (0, 0) is added).

Column 3 displays a derived expression, while columns 4 and 5 give, respectively, the relative numerical errors \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{2}^{r}ε2r and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\varepsilon }_{\infty }^{r}ε∞r. If the expression can be derived from our background theory, then we indicate that in column 6. These results are visualized in Fig. 5. Column 7 indicates the number of constraints from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\mathcal{K}}}}}}}}K that each expression satisfies, verified by Mathematica. Among the top two-constant expressions, *f*1 fits the data better than *f*2, which is derivable from the background theory, whereas *f*1 is not.Fig. 5Symbolic regression solutions to two adsorption datasets.Fig. 5**a** refers to the methane adsorption on mica at a temperature of 90 K, while Fig. 5**b** refers to the isobutane adsorption on silicalite at a temperature of 277 K. *f*2 and *g*2 are equivalent to the single-site Langmuir equation; *g*5 and *g*7 are equivalent to the two-site Langmuir equation.

When we search for four-constant expressions{{cite key="CR29" doi="10.1021/ja02242a004" label="29." text="Langmuir, 1918"}}, we get much smaller errors than Eq. (6) or even Eq. (7), but we do not obtain the two-site formula (Eq. (7)) as a candidate expression. For the dataset from Sun et al.{{cite key="CR30" doi="10.1021/jp9730196" label="30." text="Sun et al., 1998"}}, *g*2 has a form equivalent to Langmuir’s one-site formula, and *g*5 and *g*7 have forms equivalent to Langmuir’s two-site formula, with appropriate values of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{\max \!,i}qmax,i and *K**a*,*i* for *i* = 1, 2.

## System limitations and future improvements

Our results on three problems and associated data are encouraging and provide the foundations of a new approach to automated scientific discovery. However our work is only a first, although crucial, step towards completing the missing links in automating the scientific method.

One limitation of the reasoning component is the assumption of correctness and completeness of the background theory. The incompleteness could be partially solved by the introduction of abductive reasoning{{cite key="CR31" label="31." text="31."}} (as depicted in Fig. 3). Abduction is a logic technique that aims to find explanations of an (or a set of) observation, given a logical theory. The explanation axioms are produced in a way that satisfy the following: (1) the explanation axioms are consistent with the original logical theory and (2) the observation can be deduced by the new enhanced theory (the original logical theory combined with the explanation axioms). In our context the logical theory corresponds to the set of background knowledge axioms that describe a scientific phenomenon, the observation is one of the formulas extracted from the numerical data and the explanations are the missing axioms in the incomplete background theory.

However the availability of background theory axioms in machine readable format for physics and other natural sciences is currently limited. Acquiring axioms could potentially be automated (or partially automated) using knowledge extraction techniques. Extraction from technical books or articles that describe a natural science phenomenon can be done by, for example, deep learning methods (e.g. the work of Pfahler and Morik{{cite key="CR32" label="32." text="32."}}, Alexeeva et al.{{cite key="CR33" label="33." text="33."}}, or Wang and Liu{{cite key="CR34" doi="10.1007/s10032-020-00360-2" label="34." text="Wang et al., 2021"}}) both from NL plain text or semi-structured text such as LateX or HTML. Despite the recent advancements in this research field, the quality of the existing tools remains quite inadequate with respect to the scope of our system.

Another limitation of our system, that heavily depends on the tools used, is the scaling behavior. Excessive computational complexity is a major challenge for automated theorem provers (ATPs): for certain types of logic (including the one that we use), proving a conjecture is undecidable. Deriving models from a logical theory using formal reasoning tools is even more difficult when using complex arithmetic and calculus operators. Moreover, the run-time variance of a theorem prover is very large: the system can at times solve some “large” problems while having difficulties with some “smaller” problems. Recent developments in the neuro-symbolic area use deep-learning techniques to enhance standard theorem provers (e.g., see Crouse et al.{{cite key="CR8" label="8." text="8."}}). We are still at the early stages of this research and there is still a lot that can be done. We envision that the performance and capability (in terms of speed and expressivity) of theorem provers will improve with time. Symbolic regression tools, including the one based on solving mixed-integer nonlinear programs (MINLP) that we developed, often take an excessive amount of time to explore the space of possible symbolic expressions and find one that has low error and expression complexity, especially with noisy data. In practice, the worst-case solution time for MINLP solvers (including BARON) grows exponentially with input data encoding size (additional details in the Supplementary Information). However, MINLP solver performance and genetic programming based symbolic regression solvers are active areas of research.

Our proposed system could benefit from other improvements in individual components (especially in the functionality available). For example, Keymaera only supports differential equations in time and not in other variables and does not support higher order logic; BARON cannot handle differential equations.

Beyond improving individual components, our system can be improved by introducing techniques such as experimental design (not described in this work but envisioned in Fig. 3). A fundamental question in the holistic view of the discovery process is what data should be collected to give us maximum information regarding the underlying model. The goal of optimal experimental design (OED) is to find an optimal sequence of data acquisition steps such that the uncertainty associated with the inferred parameters, or some predicted quantity derived from them, is minimized with respect to a statistical or information theoretic criterion. In many realistic settings, experimentation may be restricted or costly, providing limited support for any given hypothesis as to the underlying functional form. It is therefore critical at times to incorporate an effective OED framework. In the context of model discovery, a large body of work addresses the question of experimental design for predetermined functional forms, and another body of research addresses the selection of a model (functional form) out of a set of candidates. A framework that can deal with both the functional form and the continuous set of parameters that define the model behavior is obviously desirable{{cite key="CR22" label="22." text="22."}}; one that consistently accounts for logical derivability or knowledge-oriented considerations{{cite key="CR35" doi="10.1088/0266-5611/24/5/055012" label="35." text="Haber et al., 2008"}} would be even better.

## Supplementary information

Supplementary Information
Peer Review File

## Bibliography

- {{cite key="CR1" label="1." text="Koza et al., 1992"}} Koza (1992).  Genetic Programming: On the Programming of Computers by Means of Natural Selection
- {{cite key="CR2" label="2." text="Koza et al., 1994"}} Koza (1994).  Genetic Programming II: Automatic Discovery of Reusable Programs
- {{cite key="CR3" doi="10.1126/science.1165893" pmid="19342586" label="3." text="Schmidt et al., 2009"}} Schmidt, Lipson (2009). Distilling free-form natural laws from experimental data Science
- {{cite key="CR4" label="4." text="4."}}  ().
- {{cite key="CR5" doi="10.1103/PhysRevLett.124.010508" pmid="31976717" label="5." text="5."}}  ().
- {{cite key="CR6" doi="10.1126/sciadv.aay2631" pmid="32426452" label="6." text="6."}}  ().
- {{cite key="CR7" doi="10.17323/1609-4514-2002-2-4-647-679" label="7." text="Grigoryev et al., 2002"}} Grigoryev, Hirsch, Pasechnik (2002). Complexity of semialgebraic proofs Moscow Math. J.
- {{cite key="CR8" label="8." text="8."}}  ().
- {{cite key="CR9" label="9." text="9."}}  ().
- {{cite key="CR10" label="10." text="10."}}  ().
- {{cite key="CR11" label="11." text="11."}}  ().
- {{cite key="CR12" label="12." text="12."}}  ().
- {{cite key="CR13" label="13." text="13."}}  ().
- {{cite key="CR14" doi="10.1609/aaai.v35i18.17873" label="14." text="Ashok et al., 2021"}} Ashok, Scott, Wetzel et al. (2021). Logic guided genetic algorithms (student abstract) Proceedings of the AAAI Conference on Artificial Intelligence
- {{cite key="CR15" label="15." text="15."}}  ().
- {{cite key="CR16" label="16." text="16."}}  ().
- {{cite key="CR17" label="17." text="17."}}  ().
- {{cite key="CR18" label="18." text="18."}}  ().
- {{cite key="CR19" doi="10.1007/s10107-018-1289-x" label="19." text="Cozad et al., 2018"}} Cozad, Sahinidis (2018). A global MINLP approach to symbolic regression Math. Program. Ser. B
- {{cite key="CR20" label="20." text="20."}}  ().
- {{cite key="CR21" label="21." text="21."}}  ().
- {{cite key="CR22" label="22." text="22."}}  ().
- {{cite key="CR23" label="23." text="23."}}  ().
- {{cite key="CR24" label="24." text="24."}}  ().
- {{cite key="CR25" label="25." text="Novaković et al., 2007"}} Novaković (2007). Orbits of five visual binary stars Baltic Astronomy
- {{cite key="CR26" doi="10.1126/science.1192720" pmid="20929843" label="26." text="Chou et al., 2010"}} Chou, Hume, Rosenband et al. (2010). Optical clocks and relativity Science
- {{cite key="CR27" doi="10.1119/1.4895356" label="27." text="Behroozi et al., 2014"}} Behroozi (2014). A simple derivation of time dilation and length contraction in special relativity Phys. Teach.
- {{cite key="CR28" doi="10.1088/0143-0807/32/6/012" label="28." text="Smith et al., 2011"}} Smith (2011). A simple electromagnetic model for the light clock of special relativity Eur. J. Phys.
- {{cite key="CR29" doi="10.1021/ja02242a004" label="29." text="Langmuir et al., 1918"}} Langmuir (1918). The adsorption of gases on plane surfaces of glass, mica and platinum J. Amer. Chem. Soc.
- {{cite key="CR30" doi="10.1021/jp9730196" label="30." text="Sun et al., 1998"}} Sun, Shah, Xu et al. (1998). Adsorption equilibria of C1 to C4 alkanes, CO2, and SF6 on silicalite J. Phys. Chem.
- {{cite key="CR31" label="31." text="31."}}  ().
- {{cite key="CR32" label="32." text="32."}}  ().
- {{cite key="CR33" label="33." text="33."}}  ().
- {{cite key="CR34" doi="10.1007/s10032-020-00360-2" label="34." text="Wang et al., 2021"}} Wang, Liu (2021). Translating math formula images to LaTeX sequences using deep neural networks with sequence-level training Int. J. Document Anal. Recognit.
- {{cite key="CR35" doi="10.1088/0266-5611/24/5/055012" label="35." text="Haber et al., 2008"}} Haber, Horesh, Tenorio (2008). Numerical methods for experimental design of large-scale linear ill-posed inverse problems Inverse Problems
- {{cite key="CR36" doi="10.1038/s41467-023-37236-y" pmid="37045814" label="36." text="36."}}  ().
