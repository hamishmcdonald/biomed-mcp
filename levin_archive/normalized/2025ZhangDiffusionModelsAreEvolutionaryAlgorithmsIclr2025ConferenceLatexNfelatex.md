---
title: "Diffusion Models are Evolutionary Algorithms , ICLR 2025 conference paper (peer-reviewed)"
year: "2025"
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\2025ZhangDiffusionModelsAreEvolutionaryAlgorithmsIclr2025ConfeLatex"
quality: "ok"
quality_reasons: ""
license: ""
license_url: ""
license_source: "none"
redistribution: "unknown"
oa_status: ""
---

# Diffusion Models are Evolutionary Algorithms , ICLR 2025 conference paper (peer-reviewed)


## Abstract

In a convergence of machine learning and biology, we reveal that diffusion models are evolutionary algorithms. By considering evolution as a denoising process and reversed evolution as diffusion, we mathematically demonstrate that diffusion models inherently perform evolutionary algorithms, naturally encompassing selection, mutation, and reproductive isolation. Building on this equivalence, we propose the Diffusion Evolution method: an evolutionary algorithm utilizing iterative denoising -- as originally introduced in the context of diffusion models -- to heuristically refine solutions in parameter spaces. Unlike traditional approaches, Diffusion Evolution efficiently identifies multiple optimal solutions and outperforms prominent mainstream evolutionary algorithms. Furthermore, leveraging advanced concepts from diffusion models, namely latent space diffusion and accelerated sampling, we introduce Latent Space Diffusion Evolution, which finds solutions for evolutionary tasks in high-dimensional complex parameter space while significantly reducing computational steps. This parallel between diffusion and evolution not only bridges two different fields but also opens new avenues for mutual enhancement, raising questions about open-ended evolution and potentially utilizing non-Gaussian or discrete diffusion models in the context of Diffusion Evolution. 

## Introduction

At least two processes in the biosphere have been recognized as capable of generalizing and driving novelty: evolution, a slow variational process adapting organisms across generations to their environment through natural selection {{cite key="darwin1959origin" text="Darwin et al., 1959"}} {{cite key="dawkins2016selfish" text="Dawkins et al., 2016"}}; and learning, a faster transformational process allowing individuals to acquire knowledge and generalize from subjective experience during their lifetime {{cite key="kandel_principles_2013" text="Kandel et al., 2013"}} {{cite key="courville2006bayesian" text="Courville et al., 2006"}} {{cite key="holland2000emergence" text="Holland et al., 2000"}} {{cite key="dayan_theoretical_2001" text="Dayan et al., 2001"}}. These processes are intensively studied in distinct domains within artificial intelligence. Relatively recent work has started drawing parallels between the seemingly unrelated processes of evolution and learning {{cite key="watson2023collective" text="Watson et al., 2023"}} {{cite key="vanchurin2022toward" text="Vanchurin et al., 2022"}} {{cite key="levin2022technological" text="Levin et al., 2022"}} {{cite key="watson2022design" text="Watson et al., 2022"}} {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} {{cite key="watson2016can" text="Watson et al., 2016"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="power2015can" text="Power et al., 2015"}} {{cite key="hinton1987learning" text="Hinton et al., 1987"}} {{cite key="baldwin2018new" text="Baldwin et al., 2018"}}. We here argue that in particular diffusion models {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}} {{cite key="song2020score" text="Song et al., 2020"}} {{cite key="ho2020denoising" text="Ho et al., 2020"}} {{cite key="song2020denoising" text="Song et al., 2020"}}, where generative models trained to sample data points through incremental stochastic denoising, can be understood through evolutionary processes, inherently performing natural selection, mutation, and reproductive isolation.

The evolutionary process is fundamental to biology, enabling species to adapt to changing environments through mechanisms like natural selection, genetic mutations, and hybridizations {{cite key="rosen1991life" text="Rosen et al., 1991"}} {{cite key="wagner2015arrival" text="Wagner et al., 2015"}} {{cite key="dawkins1996blind" text="Dawkins et al., 1996"}}; this adaptive process introduces variations in organisms' genetic codes over time, leading to well-adapted and diverse individuals {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="gould2002structure" text="Gould et al., 2002"}} {{cite key="dennett1995darwin" text="Dennett et al., 1995"}} {{cite key="smith1997major" text="Smith et al., 1997"}} {{cite key="szathmary2015toward" text="Szathm{ 'a}ry et al., 2015"}}. Evolutionary algorithms utilize such biologically inspired variational principles to iteratively refine sets of numerical parameters that encode potential solutions to often rugged objective functions {{cite key="vikhar2016evolutionary" text="Vikhar et al., 2016"}} {{cite key="goldberg1989genetic" text="Golberg et al., 1989"}} {{cite key="grefenstette1993genetic" text="Grefenstette et al., 1993"}} {{cite key="holland1992adaptation" text="Holland et al., 1992"}}. Notably, recent breakthroughs in deep learning have led to the development of diffusion models--generative algorithms that iteratively refine data points to sample novel yet realistic data following complex target distributions: models like Stable Diffusion {{cite key="rombach2022high" text="Rombach et al., 2022"}} and Sora {{cite key="brooks2024video" text="Brooks et al., 2024"}} demonstrate remarkable realism and diversity in generating image and video. Notably, both evolutionary processes and diffusion models rely on iterative refinements that combine directed updates with undirected perturbations: in evolution, random genetic mutations introduce diversity while natural selection guides populations toward greater fitness, and in diffusion models, random noise is progressively transformed into meaningful data through learned denoising steps that steer samples toward the target distribution. This parallel raises fundamental questions: Are the mechanisms underlying evolution and diffusion models fundamentally connected? Is this similarity merely an analogy, or does it reflect a deeper mathematical duality between biological evolution and generative modeling?

To answer these questions, we first examine evolution from the perspective of generative models. By considering populations of species in the biosphere, the variational evolution process can also be viewed as a transformation of distributions: the distributions of genotypes and phenotypes. Over evolutionary time scales, mutation and selection collectively alter the shape of these distributions. Similarly, many biologically inspired evolutionary algorithms can be understood that way: they optimize an objective function by maintaining and iteratively changing a large population's distribution. This concept is central to most generative models: the transformation of distributions. Variational Autoencoders (VAEs) {{cite key="kingma2013auto" text="Kingma et al., 2013"}}, Generative Adversarial Networks (GANs) {{cite key="goodfellow2014generative" text="Goodfellow et al., 2014"}}, and diffusion models are all trained to transform simple distributions, typically standard Gaussian distributions, into complex distributions, where the samples represent meaningful images, videos, or audio, etc.

Driven by this intuition, we conduct a thorough investigation into the connections between diffusion models and evolutionary algorithms, discovering that these seemingly disparate concepts share the same mathematical foundations. This insight leads to a novel approach, the Diffusion Evolution algorithm, which directly utilizes the framework of diffusion models to perform evolutionary optimization. This can be obtained by inverting the diffusion process with the Bayesian method. Our analytical study of Diffusion Evolution reveals promising parallels to biological evolution, naturally incorporating concepts such as mutation, hybridization, and even reproductive isolation. 

This equivalence provides a new way of improving evolutionary algorithms and has the potential to unify developments in both fields. Mimicking biological evolution, evolutionary algorithms have shown promising results in numerical optimization, particularly for tasks that cannot be effectively trained using gradient-based methods {{cite key="wang2024neural" text="Wang et al., 2024"}} {{cite key="goodfellow2014generative" text="Goodfellow et al., 2014"}}. These algorithms thus excel in exploring complex, rugged search spaces and finding globally optimal or near-optimal solutions {{cite key="hansen2016cma" text="Hansen et al., 2016"}} {{cite key="hansen2001completely" text="Hansen et al., 2001"}} {{cite key="sehnke2010parameter" text="Sehnke et al., 2010"}}. While the biosphere exhibits extreme diversity in lifeforms, many evolutionary strategies, such as CMA-ES {{cite key="hansen2001completely" text="Hansen et al., 2001"}}, and PEPG {{cite key="sehnke2010parameter" text="Sehnke et al., 2010"}}, struggle to find diverse solutions {{cite key="lehman2011abandoning" text="Lehman et al., 2011"}}. However, our Diffusion Evolution algorithm offers a new approach. By naturally incorporating mutation, hybridization, and reproductive isolation, our algorithm can discover diverse solutions, mirroring the diversity of the biosphere, rather than converging on a single solution as is often the case with traditional methods. Since this parallel between diffusion and evolution exists naturally and is not imposed by our design, the two fields – diffusion models and evolutionary computing -- can mutually benefit from each other. For example, we demonstrate that the concepts of latent diffusion {{cite key="rombach2022high" text="Rombach et al., 2022"}} and accelerated sampling {{cite key="nichol2021improved" text="Nichol et al., 2021"}} can significantly improve the performance of our Diffusion Evolution algorithm.

Here, we focus on the theoretical foundations. In a complementary contribution {{cite key="hades" text="Hartl et al., 2024"}}, deep-learning-based diffusion models are employed in an analogous evolutionary setting to leverage conditional sampling for explicit guidance. This approach enables controlling 
desired outputs and conditioning on fitness, potentially accelerating optimization without additional shaping.

In the following sections, we will first review evolutionary strategies and diffusion models, introduce the mathematical connection between diffusion and evolution, and propose the Diffusion Evolution algorithm. Then, we will quantitatively compare our algorithm to conventional evolutionary strategies, demonstrating its capability to find multiple solutions, solve complex evolutionary tasks, and incorporate developments from diffusion model literature. Lastly, we will discuss the emerging connections between the derived algorithm and evolution, along with the potential implications of this finding and the limitations of our algorithm. Codes are available on Github.

## Background

### Evolutionary Algorithms

The principles of evolution extend far beyond biology, offering exceptional utility in addressing complex systems across various domains. The key components of this process -- imperfect replication with heredity and fitness-based selection -- are sufficiently general to find applications in diverse fields. In computer and data science, for instance, evolutionary algorithms play a crucial role in optimization {{cite key="vikhar2016evolutionary" text="Vikhar et al., 2016"}} {{cite key="grefenstette1993genetic" text="Grefenstette et al., 1993"}} {{cite key="goldberg1989genetic" text="Golberg et al., 1989"}} {{cite key="holland1992adaptation" text="Holland et al., 1992"}}. These heuristic numerical techniques, such as CMA-ES {{cite key="hansen2001completely" text="Hansen et al., 2001"}} and PEPG {{cite key="sehnke2010parameter" text="Sehnke et al., 2010"}}, maintain and optimize a population of genotypic parameters over successive generations through operations inspired by biological evolution, such as selection of the fittest, reproduction, genetic crossover, and mutations. The goal is to gradually adapt the parameters of the entire population in such a way that individual genotypic samples, or short individuals, perform well when evaluated against an objective- or fitness function. These algorithms harness the dynamics of evolutionary biology to discover optimal or near-optimal solutions within vast, complex, and otherwise intractable parameter spaces. The evaluated numerical fitness score of an individual correlates with its probability of survival and reproduction, ensuring that individuals with advantageous traits have a greater chance of passing their genetic information to the next generation, thus driving the evolutionary process toward more optimal solutions. Such approaches are particularly valuable when heuristic solutions are needed to explore extensive combinatorial and permutation landscapes.

Some evolutionary algorithms operate with discrete, others with continuous sets of parameters. Here, we focus on the latter since discrete tasks can be seen as a subcategory of continuous tasks. Typically, the structure of the parameter space is a priori unknown. Thus, the initial population is often sampled from a standard normal distribution. As explained above, this initially random population is successively adapted and refined, generation by generation, to perform well on an arbitrary objective function. Thus, initially randomized parameters are successively varied by evolutionary algorithms into sets of potentially highly structured parameters that perform well on the specified task, eventually (and hopefully) solving the designated problem by optimizing the objective function.

Thus, evolutionary algorithms can be understood as generative models that use heuristic information about already explored regions of the parameter space (at least from the previous generation) to sample potentially better-adapted offspring individuals for the next generation (c.f., CMA-ES {{cite key="hansen2003reducing" text="Hansen et al., 2003"}}, etc.). 

### Diffusion Models

Diffusion models, such as denoising diffusion probabilistic models (DDPM) {{cite key="ho2020denoising" text="Ho et al., 2020"}} and denoising diffusion implicit models (DDIM) {{cite key="song2020denoising" text="Song et al., 2020"}}, have shown promising generative capabilities in image, video, and even neural network parameters {{cite key="wang2024neural" text="Wang et al., 2024"}}. Similar to other generative approaches such as GANs, VAEs, and flow-based models {{cite key="dinh2016density" text="Dinh et al., 2016"}} {{cite key="chen2019residual" text="Chen et al., 2019"}}, diffusion models transform a simple distribution, often a Gaussian, into a more complex distribution that captures the characteristics of the training data. Diffusion models achieve this, in contrast to other techniques, via iterative denoising steps, progressively transforming noisy data into less noisy {{cite key="raya2024spontaneous" text="Raya et al., 2024"}}, more coherent representations {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}}. 

Diffusion models have two phases: diffusion and denoising. In the diffusion phase, we are blending original data points with some extent of Gaussian noise. Specifically, let $_0$ be the original data point and $_T$ be the fully distorted data, then the process of diffusion can be represented as:

 _t = _0 + ,

where the amount of total noise $ N(0,I)$ added to the data $_0$ at time step $t$ is controlled by $_t$ that is monotonously decreasing from $_0=1$ to $_T 0$. Thus, while $_0$ represents the original data, $_T$ will consist entirely of Gaussian noise. To restore such diffused data, a predictive model, typically a neural network $_$ with parameter $$, is trained to predict the added total noise given $_t$ and time step $t$. Thus, diffusion models can be trained by minimizing the loss function:

 L= E__0 p_, N(0,I) |_(_0+,t)- |^2,

where $p_$ is the distribution of training data. So, conventionally, diffusion models are understood as predicting the added noise during the diffusion process.

In the denoising phase, starting with a noisy pattern, the trained models are used to iteratively remove the predicted noise from current data: from $_T N(0,I)$, iteratively refine to $_T-1 , _T-2$, $$, until restoring the data $_0$. In the DDIM framework, this sampling process is given by:

_t-1=_t-1(_t-_(_t,t)) + 1-_t-1-_t^2_(_t,t)+_t ,

where $_t$ controls the amount of noise $ N(0,I)$ added during the denoising phase. Notably, the schedule of $_t$ and $_t$ will both affect the denoising process and can be chosen based on our needs under the DDIM framework. 

## Diffusion Models are Evolutionary Algorithms

Similar to the relationship between energy and probability in statistical physics, evolutionary search can be connected to generative tasks by mapping fitness to probability density: higher fitness corresponds to higher probability density. Thus, given a fitness function $f: ^n $, we can choose a mapping $g$ to transform $f$ into a probability density function $p() = g[f()]$. When aligning the denoising process in a diffusion model with evolution, we want $_0$ to follow this density function, i.e., $p(_0=)=g[f()]$. This requires an alternative view of diffusion models {{cite key="song2020denoising" text="Song et al., 2020"}}: diffusion models are directly predicting the original data samples from noisy versions of those samples at each time step. Given the diffusion process $_t = _0 + $, we can easily express $_0$ in terms of the noise $$, and vise versa:

 _0 =_t - = _t - _0.

In diffusion models, the error $$ between $_0$ and $_t$ is estimated by a neural network, i.e., $=_(_t,t)$. Thus, Equation provides an estimation $ _0$ for $_0$ when replacing $$ with $$. Hence, the sampling process of DDIM {{cite key="song2020denoising" text="Song et al., 2020"}} in Equation can be written as:

 _t-1 = _t-1 _0 + 1- _t-1 - _t^2 + _t .

Since the denoising step in diffusion models requires an estimation of $_0$, we need to derive it from sample $_t$ and the corresponding fitness $f(_t)$. The estimation of $_0$ can be expressed as a conditional probability $p( _0 =| _t )$. Using Bayes' theorem and $p(_0=)=g[f()]$ yields:

p(_0=|_t)=p(_t)=p(_t).

Here, $p( _t |_0=)$ can be computed easily by $ N( _t ; ,1- _t )$ given the design of the diffusion process, i.e., $_t = _0 + $. Since deep-learning-based diffusion models are trained using mean squared error loss, the $_0$ estimated by $_t$ should be the weighted average of the sample $$. Hence, the estimation function of $_0$ becomes:

 _0(_t, ,t)=_ p_() p(_0=|_t)=_ p_() g[f()] N(_t; , 1-_t)p(_t),
 

where $p_$ is the evaluation sample on which we compute the fitness score, here given by the current population $_t=(_t^(1),_t^(2),...,_t^(N))$ of $N$ individuals. Equation has three weight terms: The first term $g[f()]$ assigns larger weights to high fitness samples. For each individual sample $_t$, the second Gaussian term $ N(_t;,1-_t)$ makes each individual only sensitive to local neighbors of evaluation samples. The third term $p(_t)$ is a normalization term. Hence, $ _0$ can be simplified to:

 _0(_t,,t)=Z_ _t g[f()] N(_t; , 1-_t),

where $Z$ is the normalization term:

 Z = p(_t)=_ _t g[f()] N(_t; , 1-_t).

When substituting Equation into Equation we can express $$ as:

(_t,,t) = _t- , _0(_t,,t),

and by substituting Equations and into Equation , we derive the Diffusion Evolution algorithm: an evolutionary optimization procedure based on iterative error correction akin to diffusion models but without relying on neural networks at all, unlike previous works {{cite key="pmlr-v202-krishnamoorthy23a" text="Krishnamoorthy et al., 2023"}} {{cite key="emodm" text="Yan et al., 2024"}}. See the psuedocode of Diffusion Evolution in Algorithm . When inversely denoising, i.e., evolving from time $T$ to $0$, while increasing $_t$, the Gaussian term will initially have a high variance, allowing global exploration at first. As the evolution progresses, the variance decreases giving lower weight to distant populations, leads to local optimization (exploitation). Hence, the denoising process of diffusion models can be understood in an evolutionary manner: $_0$ represents an estimated high fitness parameter target. In contrast, $_t$ can be considered as diffused from high-fitness points. The first two parts in the Equation , i.e., $_t-1 _0 + 1- _t-1 - _t^2 ,$ guide the individuals towards high fitness targets in small steps. The last part of Equation , $_t $, is an integral part of diffusion models, perturbing the parameters in our approach similarly to random mutations.

[1]
 Population size $N$, parameter dimension $D$, fitness function $f$, density mapping function $g$, total evolution steps $T$, diffusion schedule $$ and noise schedule $$.
 $_0 1, _T 0, _i>_i+1, 0<_i<1-_i-1$

 $[_T^(1), _T^(2), ..., _T^(N)] N(0,I^N D)$ 

 $ i [1,N]: Q_i g[f(^(i)_t)]$ 
 
 $ Z _j=1^N Q_j N(^(i)_t;^(j)_t,1-_t)$
 $ _0Z_j=1^N Q_j N(^(i)_t;^(j)_t,1-_t)^(j)_t$
 $ N(0, I^D)$
 
 

Figure (a) demonstrates the detailed evolution process of a multi-target fitness landscape with two optimal points (see exact fitness function in Appendix ). Each individual estimates high fitness parameter targets and moves toward the target along with random mutations. The high fitness parameter targets $_0$ are estimated based on their neighbors' fitness scores (neighbors are shown in blue disks, with radius proportional to $/$, see Appendix ). The estimated targets $_0$ typically moving toward targets faster than the individuals while the individuals are successively refined in small denoising steps in the direction of the estimated target, see Figure (b). Although $_0$ often have higher fitness, they exhibit lower diversity, hence they are used as a goal of individuals instead of the final solutions. This difference also provides flexibility in balancing between more greedy and more diverse strategies. 

## Experiments

We conduct two sets of experiments to study Diffusion Evolution in terms of diversity and solving complex reinforcement learning tasks. Moreover, we utilize techniques from the diffusion models literature to improve Diffusion Evolution. In the first experiment, we adopt an accelerated sampling method {{cite key="nichol2021improved" text="Nichol et al., 2021"}} to significantly reduce the number of iterations. In the second experiment, we propose Latent Space Diffusion Evolution, inspired by latent space diffusion models {{cite key="rombach2022high" text="Rombach et al., 2022"}}, allowing us to deploy our approach to complex problems with high-dimensional parameter spaces by exploring a lower-dimensional latent space.

### Multi-target Evolution

To compare our method to selected mainstream evolutionary algorithms, we choose five different two-dimensional fitness landscapes as benchmarks: The Rosenbrock and Beale fitness functions have a single optimal point, while the Himmelblau, Ackley, and Rastrigin functions have multiple optimal solutions, see Appendix for more details; The experiments show that our Diffusion Evolution algorithm can find diverse solutions on the Himmelblau, Ackley, and Rastrigin functions. In contrast, CMA-ES and OpenES struggle, as they either focus on finding a single solution or get distracted by multiple high-fitness peaks, leading to sub-optimal results. Our experiments demonstrate that the Diffusion Evolution algorithm can identify high-fitness and diverse solutions and adapt to various fitness landscapes (see Figure and Table ). 

The most time-consuming part of evolutionary algorithms is often the fitness evaluation. In this experiment, we adopt an accelerated sampling method from the diffusion models literature to reduce the number of iterations. As proposed by {{cite key="nichol2021improved" text="Nichol et al., 2021"}}, instead of the default $_t$ scheduling of DDPM, a cosine scheduling $_t = ( t/T)/2 + 1/2$ leads to better performance when $T$ is small (see Appendix for a detailed comparison). With this, we can significantly reduce the number of fitness evaluations while maintaining sampling diversity and quality.

To systematically compare different methods, we repeated the evolution 100 times for each method. In all experiments, we rescaled the fitness functions to the range 0 to 1, with 1 representing the highest fitness (see Appendix ). Each experiment was conducted with a population of 512 for 25 iterations, except for the OpenES method, which requires 1000 steps to converge. To quantify diversity, we then calculated the Shannon entropy of the final population by gridding the space and counting the individuals in different grid cells (we select the top-64 fitness individuals, focusing solely on elite individuals). The results in Table show that our method consistently finds diverse solutions without sacrificing fitness performance. 

### Latent Space Diffusion Evolution

Here, we apply the Diffusion Evolution method to reinforcement learning tasks {{cite key="sutton1998reinforcement" text="Sutton et al., 1998"}} to train neural networks for controlling the cart-pole system {{cite key="barto1983neuronlike" text="Barto et al., 1983"}}, among other tasks (see Appendix ). This system has a cart with a hinged pole, and the objective is to keep the pole vertical as long as possible by moving the cart sideways while not exceeding a certain range, see Figure (d). The game is terminated if the pole angle exceeds $ 12^$ or the cart position exceeds $ 2.4$. Thus, longer duration yields higher fitness. We use a two-layer neural network of 58 parameters to control the cart, with inputs being the current position, velocity, pole angle, and pole angular velocity. The output of the neural network determines whether to move left or right. See more details about the neural network in Appendix . The task is considered solved when a fitness score (cumulative reward) of 500 is reached consistently over several episodes. 

To address this issue, we propose *Latent Space Diffusion Evolution*: inspired by the latent space diffusion model {{cite key="rombach2022high" text="Rombach et al., 2022"}}, we map individual parameters into a lower-dimensional latent space in which we perform the Diffusion Evolution algorithm. This approach significantly improves performance. This approach is motivated from analyzing the Gaussian term in Equation which we use to estimate the original points $ _0$. In higher dimensions, the increased pairwise distances between parameters cause the evolution process to become more localized and consequently slower. Moreover, the parameter or genotype space may have dimensions that do not effectively impact fitness, known as sloppiness {{cite key="gutenkunst2007universally" text="Gutenkunst et al., 2007"}}. Assigning random values to these dimensions often does not affect fitness, similar to genetic drift {{cite key="KIMURA1991" doi="10.1266/jjg.66.367" text="KIMURA, 1991"}} or neutral genes {{cite key="King&Jukes" doi="10.1126/science.164.3881.788" text="King et al., 1969"}}, suggesting the true high-fitness genotype distribution is lower-dimensional. The straightforward approach is directly denoising in a lower-dimensional latent space $$ and estimating high-quality targets $_0$ via:

 _0(_t, ,t)=_ p(|_t)=Z_ p_() g[f'()] N(_t; , 1-_t).

However, this approach requires a decoder and a new fitness function $f'$ for $$, which can be challenging to obtain. To circumvent this, we approximate latent diffusion by using the latent space only to calculate the distance between individuals. Although we do not know the exact distribution of $$ a priori, a random projection can often preserve distance relations between populations, as suggested by the Johnson-Lindenstrauss lemma {{cite key="johnson1984extensions" text="Johnson et al., 1984"}}. To this end, we change Equation to:

 _0(_t, ,t)=_ p_() p(|_t)Z_ p_() g[f()] N(_t; , 1-_t),

where $= $, $_ij N^(d,D)(0,1/D)$, $D$ is the dimension of $$, and $d$ is the latent space dimension {{cite key="johnson1984extensions" text="Johnson et al., 1984"}}, see Algorithm in the Appendix. Here we choose $d=2$ in our experiments for visualization purposes. ). We found that latent evolution remains effective even within a significantly higher-dimensional parameter space. For example, using a three-layer neural network with $17,410$ parameters, it still achieving strong performance, see Figure (b). By combining this approach with an accelerated sampling method, the cart-pole task can be solved in just $10$ generations, using a population size of $512$ and one fitness evaluation per individual. This highlights the potential of using tools and theories from the diffusion model domain in evolutionary optimization tasks and *vice versa*, opening up broad opportunities to improve and understand evolution from a new perspective.

## Discussion

By aligning diffusion models with evolutionary processes, we demonstrate that *diffusion models are evolutionary algorithms, and evolution can be viewed as a generative process*. The Diffusion Evolution process inherently includes mutation, selection, hybridization, and reproductive isolation, indicating that diffusion and evolution are *two sides of the same coin*. Our Diffusion Evolution algorithm leverages this theoretical connection to improve solution diversity without compromise quality too much compared to standard approaches. By integrating latent space diffusion and accelerated sampling, our method scales to high-dimensional spaces, enabling the training of neural network agents in reinforcement learning environments with exceptionally short training time.

This equivalence between the two fields offers valuable insights from both deep learning and evolutionary computation. Through the lens of machine learning, the evolutionary process can be viewed as nature's way of learning and optimizing strategies for survival of species over generations. Similarly, our Diffusion Evolution algorithm iteratively refines estimation of high-fitness parameters, continuously learning and adapting to the fitness landscape. 
This positions evolutionary algorithms not merely as optimization tools, but also as learning frameworks that enhance understanding and functionality through iterative refinement. Conversely, framing evolution as a diffusion process offers a concrete mathematical formulation. In contrast to previous work {{cite key="ao2005laws" text="Ao et al., 2005"}}, we provide an explicit and implementable evolutionary framework. 

The connection between diffusion and evolution enables mutual contributions between the two fields. Diffusion models are extensively studied in the contexts of controlling, optimization, and probability theory, offering robust tools to analyze and enhance evolutionary algorithms. In our experiments, leveraging concepts from diffusion models enabled flexible strategies while maintaining the effectiveness of evolutionary processes. For instance, accelerated sampling methods {{cite key="nichol2021improved" text="Nichol et al., 2021"}} can be applied seamlessly to Diffusion Evolution to accelerate the optimization process. Latent diffusion models {{cite key="rombach2022high" text="Rombach et al., 2022"}} inspired our Latent Space Diffusion Evolution, enabling evolution in high-dimensional spaces and substantially improving performance. Other advancements in the diffusion model field hold the potential to enhance our understanding of evolutionary processes. 

However, this parallel we draw here between evolution and diffusion models also gives rise to several challenges and open questions. Could other diffusion model implementations yield different evolutionary methods with diverse and unique features? Can advancements in diffusion models help introduce inductive biases into evolutionary algorithms? How do latent diffusion models correlate with neutral genes? Additionally, can insights from the field of evolution enhance diffusion models? These questions highlight the potential of this duality and synergy between diffusion and evolution.

## Acknowledgments

The authors acknowledge the Tufts University High Performance Compute Cluster and the Vienna Scientific Cluster which have been utilized for the research reported in this paper. M.L. gratefully acknowledges support via grant 62212
from the John Templeton Foundation, via grant TWCF0606 from the Templeton World Charity Foundation, and via a sponsored research agreement from Astonishing Labs. BH acknowledges an APART-MINT stipend by the Austrian Academy of Sciences. 

## Appendix

### Two-peaks models

We first apply our method to a simple two-dimensional fitness function, with two optimal points, to demonstrate its behavior and capability of finding multiple solutions. We choose a continuous mixed Gaussian density function. The fitness function is a mixed Gaussian density function with means located at $(1,1)$ and $(-1,-1)$. The fitness function is:

 f(x,y)=/2,

where $_1=(1,1)$ and $_2=(-1,-1)$. And the $=0.1$.

### Alpha and Noise Schedule

In our experiments, we tested three different schedules for $_t$, . The first is a simple linear schedule, used in the two-peaks demonstration:

 _t = 1 - T.

The second is the schedule used in DDPM {{cite key="ho2020denoising" text="Ho et al., 2020"}}, which can be approximated by:

 _t = (-_0 t - T),

where $_0$ and $$ are hyperparameters. These are calculated by constraining $_0 = 1 - $ and $_T = $, with $ = 10^-4$ as the default.

The third schedule is the cosine schedule proposed by {{cite key="nichol2021improved" text="Nichol et al., 2021"}} and is used in both Figures and :

 _t = 2 (T) + 2.

For $_t$, we follow the DDIM setting with a slight modification for better control:

 _t = _m 1 - _t-11 - _t 1 - _t-1,

where $0 _m 1$ is a hyperparameter to control the magnitude of noise. We use $_m = 1$ for most experiments, except for the experiment demonstrating the process in Figure , which requires a lower noise magnitude $_m=0.1$ for better visualization.

### Neighborhood of Individuals

In Figure , we use blue discs to represent the neighborhood of each individual. The mean and standard deviation of an individual's neighborhood can be derived from the Gaussian term in Equation . Transforming this term into an equivalent form with $$ as the variable and $_t$ as the parameter yields:

 N(_t;,1-_t)= N(;,_t).

Hence, this Gaussian term can be transformed into a form where $$ is the variable, which is more intuitive for identifying data points $$ as the neighbors of $_t / $. Thus, the neighborhood-discs are centered at $ = _t / $ and have a squared radius of $r^2 = (1 - _t) / _t$.

### Fitness Functions

To benchmark the solution diversity and performance, we choose eight different fitness functions to compare our method with other evolutionary strategies. All the functions depend on variable $$, with the objective being to minimize or maximize the function value. Specifically, we constrain the range of $_i$ to $(-4, 4)$ and set the objective of the Rastrigin function to be maximization instead of minimization to benchmark the capability of finding multiple solutions. .

#### Probability Mapping Function

To standardize the comparison, we apply the following fitness mapping function $g$ to convert target values to the highest fitness:

 (g f)()=e^-D(f(),f^*)/(sT)-g_1-g_

Here, $T$ is the temperature parameter used to control the sharpness of the probability density function, and $f^*$ is the target fitness value, with $s$ as the scale factor to make different functions comparable. The $D$ represents the distance function, defined as $D(x, y) = |x - y|$, and $D_$ is the maximum possible distance between the target fitness and the sampled fitness within the given parameter region. The $g_$ is defined as $(-D_/(sT))$, representing the minimal possible probability value before rescaling. For each fitness function, we determine $f^*$ as the minimal or maximal value, depending on the optimization objective. The scale factor is determined by the standard deviation of fitness around their optimal points, with ranges adjusted for different functions. After this transformation, the lowest fitness is zero, and the highest fitness is one.

#### Estimating Entropy to Quantify Diversity

To quantify the diversity of the solutions, we divided the $D$-dimensional space into $80^D$ grids and counted the frequencies of elite solutions within this space. We intentionally used this simple and coarse method to quantify entropy in order to eliminate the contribution of local diversity, focusing solely on the diversity of solutions across different basins. The entropy is calculated by:

 H=_i=1^N P_i_2 P_i,

where $P_i$ is the probability of having a sample in grid $i$.

### Reinforcement Learning Experiments

#### Neural Network

The controller of the cart-pole system has four observational inputs: the current position, velocity, pole angle, and pole angular velocity. The system accepts two actions: move left or right. To model the controller, we use artificial neural networks with an input layer of 4 neurons corresponding to the four observations and an output layer of 2 neurons corresponding to the two actions. The action is determined by which output neuron has the higher value.

Our standard experiment uses a one-hidden-layer neural network with the hidden layer of 8 neurons, resulting in $(4 8+8)+(8 2+2)=58$ parameters. We also use a deeper neural network with two hidden layers (each has 128 neurons), totaling $(4 128+128)+(128 128+128)+(128 2+2)=17,410$ parameters. Both neural networks use the ReLU activation function.

### Latent Space Diffusion Evolution

Following is the pseudocode for Latent Space Diffusion Evolution algorithm. The difference from the original Diffusion Evolution (Algorithm ) is indicated in light blue.

[1]
 Population size $N$, parameter dimension $D$, latent space dimension $d$, fitness function $f$, density mapping function $g$, total evolution steps $T$, diffusion schedule $$ and noise schedule $$.
 $_0 1, _T 0, _i>_i+1, 0<_i<1-_i-1$

 Initialize the random mapping
 $[_T^(1), _T^(2), ..., _T^(N)] N(0,I^N D)$ 

 $ i [1,N]: Q_i g[f(_t^(i))]$ 
 $ i [1,N]: _t^(i) _t^(i)$Encode individual parameters into latent space
 
 $ Z _j=1^N Q_j N(_t^(i);_t^(j),1-_t)$
 $ _0Z_j=1^N Q_j N(_t^(i);_t^(j),1-_t)_t^(j)$
 $ N(0, I^D)$
 $_t-1^(i) _t-1 _0 + 1-_t-1-_t^2_t^(i)- _0+_t $

## Bibliography

- {{cite key="darwin1959origin" text="Darwin et al., 1959"}} Darwin, Charles (1959). The Origin of Species, 1859-1959 Bios
- {{cite key="dawkins2016selfish" text="Dawkins et al., 2016"}} Dawkins, Richard (2016). The selfish gene
- {{cite key="kandel_principles_2013" text="Kandel et al., 2013"}} Kandel, Eric R. (2013). Principles of Neural Science, Fifth Edition
- {{cite key="courville2006bayesian" text="Courville et al., 2006"}} Courville, Aaron C and Daw, Nathaniel D and Touretzky, David S (2006). Bayesian theories of conditioning in a changing world Trends in cognitive sciences
- {{cite key="holland2000emergence" text="Holland et al., 2000"}} Holland, John H (2000). Emergence: From chaos to order
- {{cite key="dayan_theoretical_2001" text="Dayan et al., 2001"}} Dayan, Peter and Abbott, L. F. (2001). Theoretical neuroscience: computational and mathematical modeling of neural systems
- {{cite key="watson2023collective" text="Watson et al., 2023"}} Watson, Richard and Levin, Michael (2023). The collective intelligence of evolution and development Collective Intelligence
- {{cite key="vanchurin2022toward" text="Vanchurin et al., 2022"}} Vanchurin, Vitaly and Wolf, Yuri I and Katsnelson, Mikhail I and Koonin, Eugene V (2022). Toward a theory of evolution as multilevel learning Proceedings of the National Academy of Sciences
- {{cite key="levin2022technological" text="Levin et al., 2022"}} Levin, Michael (2022). Technological approach to mind everywhere: an experimentally-grounded framework for understanding diverse bodies and minds Frontiers in systems neuroscience
- {{cite key="watson2022design" text="Watson et al., 2022"}} Watson, Richard A and Levin, Michael and Buckley, Christopher L (2022). Design for an individual: connectionist approaches to the evolutionary transitions in individuality Frontiers in Ecology and Evolution
- {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} Kouvaris, Kostas and Clune, Jeff and Kounios, Loizos and Brede, Markus and Watson, Richard A (2017). How evolution learns to generalise: Using the principles of learning theory to understand the evolution of developmental organisation PLoS computational biology
- {{cite key="watson2016can" text="Watson et al., 2016"}} Watson, Richard A and Szathm{\'a}ry, E{\"o}rs (2016). How can evolution learn? Trends in ecology \& evolution
- {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} Watson, Richard A and Mills, Rob and Buckley, CL and Kouvaris, Kostas and Jackson, Adam and Powers, Simon T and Cox, Chris and Tudge, Simon and Davies, Adam and Kounios, Loizos and others (2016). Evolutionary connectionism: algorithmic principles underlying the evolution of biological organisation in evo-devo, evo-eco and evolutionary transitions Evolutionary biology
- {{cite key="power2015can" text="Power et al., 2015"}} Power, Daniel A and Watson, Richard A and Szathm{\'a}ry, E{\"o}rs and Mills, Rob and Powers, Simon T and Doncaster, C Patrick and Czapp, B{\l}a{\.Z}ej (2015). What can ecosystems learn? Expanding evolutionary ecology with learning theory Biology direct
- {{cite key="hinton1987learning" text="Hinton et al., 1987"}} Hinton, Geoffrey E and Nowlan, Steven J and others (1987). How learning can guide evolution Complex systems
- {{cite key="baldwin2018new" text="Baldwin et al., 2018"}} Baldwin, James Mark (2018). A new factor in evolution Diacronia
- {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}} Sohl-Dickstein, Jascha and Weiss, Eric and Maheswaranathan, Niru and Ganguli, Surya (2015). Deep unsupervised learning using nonequilibrium thermodynamics International conference on machine learning
- {{cite key="song2020score" text="Song et al., 2020"}} Song, Yang and Sohl-Dickstein, Jascha and Kingma, Diederik P and Kumar, Abhishek and Ermon, Stefano and Poole, Ben (2020). Score-based generative modeling through stochastic differential equations arXiv preprint arXiv:2011.13456
- {{cite key="ho2020denoising" text="Ho et al., 2020"}} Ho, Jonathan and Jain, Ajay and Abbeel, Pieter (2020). Denoising diffusion probabilistic models Advances in neural information processing systems
- {{cite key="song2020denoising" text="Song et al., 2020"}} Song, Jiaming and Meng, Chenlin and Ermon, Stefano (2020). Denoising diffusion implicit models arXiv preprint arXiv:2010.02502
- {{cite key="rosen1991life" text="Rosen et al., 1991"}} Rosen, Robert (1991). Life itself: a comprehensive inquiry into the nature, origin, and fabrication of life
- {{cite key="wagner2015arrival" text="Wagner et al., 2015"}} Wagner, Andreas (2015). Arrival of the fittest: How nature innovates
- {{cite key="dawkins1996blind" text="Dawkins et al., 1996"}} Dawkins, Richard (1996). The blind watchmaker: Why the evidence of evolution reveals a universe without design
- {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}} Mitchell, Kevin J and Cheney, Nick (2024). The Genomic Code: The genome instantiates a generative model of the organism arXiv preprint arXiv:2407.15908
- {{cite key="levin2023darwin" text="Levin et al., 2023"}} Levin, Michael (2023). Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology Cellular and Molecular Life Sciences
- {{cite key="gould2002structure" text="Gould et al., 2002"}} Gould, Stephen Jay (2002). The structure of evolutionary theory
- {{cite key="dennett1995darwin" text="Dennett et al., 1995"}} Dennett, Daniel C (1995). Darwin's dangerous idea The Sciences
- {{cite key="smith1997major" text="Smith et al., 1997"}} Smith, John Maynard and Szathmary, Eors (1997). The major transitions in evolution
- {{cite key="szathmary2015toward" text="Szathm{\'a}ry et al., 2015"}} Szathm{\'a}ry, E{\"o}rs (2015). Toward major evolutionary transitions theory 2.0 Proceedings of the National Academy of Sciences
- {{cite key="vikhar2016evolutionary" text="Vikhar et al., 2016"}} Vikhar, Pradnya A (2016). Evolutionary algorithms: A critical review and its future prospects 2016 International conference on global trends in signal processing, information computing and communication (ICGTSPICC)
- {{cite key="goldberg1989genetic" text="Golberg et al., 1989"}} Golberg, David E (1989). Genetic algorithms in search, optimization, and machine learning Addion wesley
- {{cite key="grefenstette1993genetic" text="Grefenstette et al., 1993"}} Grefenstette, John J (1993). Genetic algorithms and machine learning Proceedings of the sixth annual conference on Computational learning theory
- {{cite key="holland1992adaptation" text="Holland et al., 1992"}} Holland, John H (1992). Adaptation in natural and artificial systems: an introductory analysis with applications to biology, control, and artificial intelligence
- {{cite key="rombach2022high" text="Rombach et al., 2022"}} Rombach, Robin and Blattmann, Andreas and Lorenz, Dominik and Esser, Patrick and Ommer, Bj{\"o}rn (2022). High-resolution image synthesis with latent diffusion models Proceedings of the IEEE/CVF conference on computer vision and pattern recognition
- {{cite key="brooks2024video" text="Brooks et al., 2024"}} Brooks, Tim and Peebles, Bill and Holmes, Connor and DePue, Will and Guo, Yufei and Jing, Li and Schnurr, David and Taylor, Joe and Luhman, Troy and Luhman, Eric and others (2024). Video generation models as world simulators 2024-03-03]. https://openai. com/research/video-generation-modelsas-world-simulators
- {{cite key="kingma2013auto" text="Kingma et al., 2013"}} Kingma, Diederik P (2013). Auto-encoding variational bayes arXiv preprint arXiv:1312.6114
- {{cite key="goodfellow2014generative" text="Goodfellow et al., 2014"}} Goodfellow, Ian and Pouget-Abadie, Jean and Mirza, Mehdi and Xu, Bing and Warde-Farley, David and Ozair, Sherjil and Courville, Aaron and Bengio, Yoshua (2014). Generative adversarial nets Advances in neural information processing systems
- {{cite key="fields2020does" text="Fields et al., 2020"}} Fields, Chris and Levin, Michael (2020). Does evolution have a target morphology? Organisms. Journal of Biological Sciences
- {{cite key="ao2005laws" text="Ao et al., 2005"}} Ao, Ping (2005). Laws in Darwinian evolutionary theory Physics of life Reviews
- {{cite key="ping2014equivalent" text="Ping et al., 2014"}} Ping, Ao and others (2014). Equivalent formulations of “the equation of life” Chinese Physics. B
- {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} Hartl, Benedikt and Risi, Sebastian and Levin, Michael (2024). Evolutionary Implications of Self-Assembling Cybernetic Materials with Collective Problem-Solving Intelligence at Multiple Scales Entropy
- {{cite key="wang2024neural" text="Wang et al., 2024"}} Wang, Kai and Xu, Zhaopan and Zhou, Yukun and Zang, Zelin and Darrell, Trevor and Liu, Zhuang and You, Yang (2024). Neural network diffusion arXiv preprint arXiv:2402.13144
- {{cite key="hansen2016cma" text="Hansen et al., 2016"}} Hansen, Nikolaus (2016). The CMA evolution strategy: A tutorial arXiv preprint arXiv:1604.00772
- {{cite key="hansen2001completely" text="Hansen et al., 2001"}} Hansen, Nikolaus and Ostermeier, Andreas (2001). Completely derandomized self-adaptation in evolution strategies Evolutionary computation
- {{cite key="sehnke2010parameter" text="Sehnke et al., 2010"}} Sehnke, Frank and Osendorfer, Christian and R{\"u}ckstie{\ss}, Thomas and Graves, Alex and Peters, Jan and Schmidhuber, J{\"u}rgen (2010). Parameter-exploring policy gradients Neural Networks
- {{cite key="lehman2011abandoning" text="Lehman et al., 2011"}} Lehman, Joel and Stanley, Kenneth O (2011). Abandoning objectives: Evolution through the search for novelty alone Evolutionary computation
- {{cite key="nichol2021improved" text="Nichol et al., 2021"}} Nichol, Alexander Quinn and Dhariwal, Prafulla (2021). Improved denoising diffusion probabilistic models International conference on machine learning
- {{cite key="hades" text="Hartl et al., 2024"}} Benedikt Hartl and Yanbo Zhang and Hananel Hazan and Michael Levin (2024). Heuristically Adaptive Diffusion-Model Evolutionary Strategy
- {{cite key="hansen2003reducing" text="Hansen et al., 2003"}} Hansen, Nikolaus and M{\"u}ller, Sibylle D and Koumoutsakos, Petros (2003). Reducing the time complexity of the derandomized evolution strategy with covariance matrix adaptation (CMA-ES) Evolutionary computation
- {{cite key="dinh2016density" text="Dinh et al., 2016"}} Dinh, Laurent and Sohl-Dickstein, Jascha and Bengio, Samy (2016). Density estimation using real nvp arXiv preprint arXiv:1605.08803
- {{cite key="chen2019residual" text="Chen et al., 2019"}} Chen, Ricky TQ and Behrmann, Jens and Duvenaud, David K and Jacobsen, J{\"o}rn-Henrik (2019). Residual flows for invertible generative modeling Advances in Neural Information Processing Systems
- {{cite key="raya2024spontaneous" text="Raya et al., 2024"}} Raya, Gabriel and Ambrogioni, Luca (2024). Spontaneous symmetry breaking in generative diffusion models Advances in Neural Information Processing Systems
- {{cite key="pmlr-v202-krishnamoorthy23a" text="Krishnamoorthy et al., 2023"}} Krishnamoorthy, Siddarth and Mashkaria, Satvik Mehul and Grover, Aditya (2023). Diffusion Models for Black-Box Optimization Proceedings of the 40th International Conference on Machine Learning
- {{cite key="emodm" text="Yan et al., 2024"}} Yan, Xueming and Jin, Yaochu (2024). EmoDM: A Diffusion Model for Evolutionary Multi-objective Optimization arXiv preprint arXiv:2401.15931
- {{cite key="salimans2017evolution" text="Salimans et al., 2017"}} Salimans, Tim and Ho, Jonathan and Chen, Xi and Sidor, Szymon and Sutskever, Ilya (2017). Evolution strategies as a scalable alternative to reinforcement learning arXiv preprint arXiv:1703.03864
- {{cite key="mapelite" text="Mouret et al., 2015"}} Mouret, Jean-Baptiste and Clune, Jeff (2015). Illuminating search spaces by mapping elites arXiv preprint arXiv:1504.04909
- {{cite key="sutton1998reinforcement" text="Sutton et al., 1998"}} Sutton, Richard S and Barto, Andrew G (1998). Reinforcement learning: an introduction MIT Press Cambridge, MA
- {{cite key="barto1983neuronlike" text="Barto et al., 1983"}} Barto, Andrew G and Sutton, Richard S and Anderson, Charles W (1983). Neuronlike adaptive elements that can solve difficult learning control problems IEEE transactions on systems, man, and cybernetics
- {{cite key="gutenkunst2007universally" text="Gutenkunst et al., 2007"}} Gutenkunst, Ryan N and Waterfall, Joshua J and Casey, Fergal P and Brown, Kevin S and Myers, Christopher R and Sethna, James P (2007). Universally sloppy parameter sensitivities in systems biology models PLoS computational biology
- {{cite key="KIMURA1991" doi="10.1266/jjg.66.367" text="KIMURA, 1991"}} Motoo KIMURA (1991). The neutral theory of molecular evolution: A review of recent evidence The Japanese Journal of Genetics
- {{cite key="King&Jukes" doi="10.1126/science.164.3881.788" text="King et al., 1969"}} Jack Lester King and Thomas H. Jukes (1969). Non-Darwinian Evolution Science
- {{cite key="johnson1984extensions" text="Johnson et al., 1984"}} Johnson, William B (1984). Extensions of Lipshitz mapping into Hilbert space Conference modern analysis and probability, 1984
- {{cite key="bansal2024cold" text="Bansal et al., 2024"}} Bansal, Arpit and Borgnia, Eitan and Chu, Hong-Min and Li, Jie and Kazemi, Hamid and Huang, Furong and Goldblum, Micah and Geiping, Jonas and Goldstein, Tom (2024). Cold diffusion: Inverting arbitrary image transforms without noise Advances in Neural Information Processing Systems
- {{cite key="ho2022classifier" text="Ho et al., 2022"}} Ho, Jonathan and Salimans, Tim (2022). Classifier-free diffusion guidance arXiv preprint arXiv:2207.12598
- {{cite key="qdscore" text="Pugh et al., 2016"}} Pugh, Justin K and Soros, Lisa B and Stanley, Kenneth O (2016). Quality diversity: A new frontier for evolutionary computation Frontiers in Robotics and AI
