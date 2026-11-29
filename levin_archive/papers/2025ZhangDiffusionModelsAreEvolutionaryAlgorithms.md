# Diffusion Models are Evolutionary Algorithms

###### Abstract

In a convergence of machine learning and biology, we reveal that diffusion models are evolutionary algorithms. By considering evolution as a denoising process and reversed evolution as diffusion, we mathematically demonstrate that diffusion models inherently perform evolutionary algorithms, naturally encompassing selection, mutation, and reproductive isolation. Building on this equivalence, we propose the Diffusion Evolution method: an evolutionary algorithm utilizing iterative denoising – as originally introduced in the context of diffusion models – to heuristically refine solutions in parameter spaces. Unlike traditional approaches, Diffusion Evolution efficiently identifies multiple optimal solutions and outperforms prominent mainstream evolutionary algorithms. Furthermore, leveraging advanced concepts from diffusion models, namely latent space diffusion and accelerated sampling, we introduce Latent Space Diffusion Evolution, which finds solutions for evolutionary tasks in high-dimensional complex parameter space while significantly reducing computational steps. This parallel between diffusion and evolution not only bridges two different fields but also opens new avenues for mutual enhancement, raising questions about open-ended evolution and potentially utilizing non-Gaussian or discrete diffusion models in the context of Diffusion Evolution.

## 1 Introduction

At least two processes in the biosphere have been recognized as capable of generalizing and driving novelty: evolution, a slow variational process adapting organisms across generations to their environment through natural selection ( Darwin, 1959 ; Dawkins, 2016 ) ; and learning, a faster transformational process allowing individuals to acquire knowledge and generalize from subjective experience during their lifetime ( Kandel, 2013 ; Courville et al., 2006 ; Holland, 2000 ; Dayan and Abbott, 2001 ) . These processes are intensively studied in distinct domains within artificial intelligence. Relatively recent work has started drawing parallels between the seemingly unrelated processes of evolution and learning ( Watson and Levin, 2023 ; Vanchurin et al., 2022 ; Levin, 2022 ; Watson et al., 2022 ; Kouvaris et al., 2017 ; Watson and Szathmáry, 2016 ; Watson et al., 2016 ; Power et al., 2015 ; Hinton et al., 1987 ; Baldwin, 2018 ) . We here argue that in particular diffusion models ( Sohl-Dickstein et al., 2015 ; Song et al., 2020b ; Ho et al., 2020 ; Song et al., 2020a ) , where generative models trained to sample data points through incremental stochastic denoising, can be understood through evolutionary processes, inherently performing natural selection, mutation, and reproductive isolation.

The evolutionary process is fundamental to biology, enabling species to adapt to changing environments through mechanisms like natural selection, genetic mutations, and hybridizations ( Rosen, 1991 ; Wagner, 2015 ; Dawkins, 1996 ) ; this adaptive process introduces variations in organisms’ genetic codes over time, leading to well-adapted and diverse individuals ( Mitchell and Cheney, 2024 ; Levin, 2023 ; Gould, 2002 ; Dennett, 1995 ; Smith and Szathmary, 1997 ; Szathmáry, 2015 ) . Evolutionary algorithms utilize such biologically inspired variational principles to iteratively refine sets of numerical parameters that encode potential solutions to often rugged objective functions ( Vikhar, 2016 ; Golberg, 1989 ; Grefenstette, 1993 ; Holland, 1992 ) . Notably, recent breakthroughs in deep learning have led to the development of diffusion models–generative algorithms that iteratively refine data points to sample novel yet realistic data following complex target distributions: models like Stable Diffusion ( Rombach et al., 2022 ) and Sora ( Brooks et al., 2024 ) demonstrate remarkable realism and diversity in generating image and video. Notably, both evolutionary processes and diffusion models rely on iterative refinements that combine directed updates with undirected perturbations: in evolution, random genetic mutations introduce diversity while natural selection guides populations toward greater fitness, and in diffusion models, random noise is progressively transformed into meaningful data through learned denoising steps that steer samples toward the target distribution. This parallel raises fundamental questions: Are the mechanisms underlying evolution and diffusion models fundamentally connected? Is this similarity merely an analogy, or does it reflect a deeper mathematical duality between biological evolution and generative modeling?

To answer these questions, we first examine evolution from the perspective of generative models. By considering populations of species in the biosphere, the variational evolution process can also be viewed as a transformation of distributions: the distributions of genotypes and phenotypes. Over evolutionary time scales, mutation and selection collectively alter the shape of these distributions. Similarly, many biologically inspired evolutionary algorithms can be understood that way: they optimize an objective function by maintaining and iteratively changing a large population’s distribution. This concept is central to most generative models: the transformation of distributions. Variational Autoencoders (VAEs) ( Kingma, 2013 ) , Generative Adversarial Networks (GANs) ( Goodfellow et al., 2014 ) , and diffusion models are all trained to transform simple distributions, typically standard Gaussian distributions, into complex distributions, where the samples represent meaningful images, videos, or audio, etc.

On the other hand, diffusion models can also be viewed from an evolutionary perspective. As a generative model, diffusion models transform Gaussian distributions in an iterative manner into complex, structured data points that resemble the training data distribution. During the training phase, the data points are corrupted by adding noise, and the model is trained to predict this added noise to reverse the process. In the sampling phase, starting with Gaussian-distributed data points, the model iteratively denoises to incrementally refine the data point samples. By considering noise-free samples as the desired outcome, such a directed denoising can be interpreted as directed selection, with each step introducing slight noise, akin to mutations. Together, this resembles an evolutionary process ( Fields and Levin, 2020 ) , where evolution is formulated as a combination of deterministic dynamics (e.g., natural selection) and stochastic mutations ( Ao, 2005 ; Ping and others, 2014 ) .
If one were to revert the time direction of an evolutionary process, the evolved population of potentially highly correlated high-fitness solutions will dissolve gradually akin to the forward process in diffusion models, into the respectively chosen initial distribution, typically Gaussian noise, see Figure 1 .

Driven by this intuition, we conduct a thorough investigation into the connections between diffusion models and evolutionary algorithms, discovering that these seemingly disparate concepts share the same mathematical foundations. This insight leads to a novel approach, the Diffusion Evolution algorithm, which directly utilizes the framework of diffusion models to perform evolutionary optimization. This can be obtained by inverting the diffusion process with the Bayesian method. Our analytical study of Diffusion Evolution reveals promising parallels to biological evolution, naturally incorporating concepts such as mutation, hybridization, and even reproductive isolation.

This equivalence provides a new way of improving evolutionary algorithms and has the potential to unify developments in both fields. Mimicking biological evolution, evolutionary algorithms have shown promising results in numerical optimization, particularly for tasks that cannot be effectively trained using gradient-based methods ( Wang et al., 2024 ; Goodfellow et al., 2014 ) . These algorithms thus excel in exploring complex, rugged search spaces and finding globally optimal or near-optimal solutions ( Hansen, 2016 ; Hansen and Ostermeier, 2001 ; Sehnke et al., 2010 ) . While the biosphere exhibits extreme diversity in lifeforms, many evolutionary strategies, such as CMA-ES ( Hansen and Ostermeier, 2001 ) , and PEPG ( Sehnke et al., 2010 ) , struggle to find diverse solutions ( Lehman and Stanley, 2011 ) . However, our Diffusion Evolution algorithm offers a new approach. By naturally incorporating mutation, hybridization, and reproductive isolation, our algorithm can discover diverse solutions, mirroring the diversity of the biosphere, rather than converging on a single solution as is often the case with traditional methods. Since this parallel between diffusion and evolution exists naturally and is not imposed by our design, the two fields – diffusion models and evolutionary computing – can mutually benefit from each other. For example, we demonstrate that the concepts of latent diffusion ( Rombach et al., 2022 ) and accelerated sampling ( Nichol and Dhariwal, 2021 ) can significantly improve the performance of our Diffusion Evolution algorithm.
Here, we focus on the theoretical foundations. In a complementary contribution ( Hartl et al., 2024 ) , deep-learning-based diffusion models are employed in an analogous evolutionary setting to leverage conditional sampling for explicit guidance. This approach enables controlling
desired outputs and conditioning on fitness, potentially accelerating optimization without additional shaping.

In the following sections, we will first review evolutionary strategies and diffusion models, introduce the mathematical connection between diffusion and evolution, and propose the Diffusion Evolution algorithm. Then, we will quantitatively compare our algorithm to conventional evolutionary strategies, demonstrating its capability to find multiple solutions, solve complex evolutionary tasks, and incorporate developments from diffusion model literature. Lastly, we will discuss the emerging connections between the derived algorithm and evolution, along with the potential implications of this finding and the limitations of our algorithm. Codes are available on Github 1 1 1 https://github.com/Zhangyanbo/diffusion-evolution .

## 2 Background

### 2.1 Evolutionary Algorithms

The principles of evolution extend far beyond biology, offering exceptional utility in addressing complex systems across various domains. The key components of this process – imperfect replication with heredity and fitness-based selection – are sufficiently general to find applications in diverse fields. In computer and data science, for instance, evolutionary algorithms play a crucial role in optimization ( Vikhar, 2016 ; Grefenstette, 1993 ; Golberg, 1989 ; Holland, 1992 ) . These heuristic numerical techniques, such as CMA-ES ( Hansen and Ostermeier, 2001 ) and PEPG ( Sehnke et al., 2010 ) , maintain and optimize a population of genotypic parameters over successive generations through operations inspired by biological evolution, such as selection of the fittest, reproduction, genetic crossover, and mutations. The goal is to gradually adapt the parameters of the entire population in such a way that individual genotypic samples, or short individuals, perform well when evaluated against an objective- or fitness function. These algorithms harness the dynamics of evolutionary biology to discover optimal or near-optimal solutions within vast, complex, and otherwise intractable parameter spaces. The evaluated numerical fitness score of an individual correlates with its probability of survival and reproduction, ensuring that individuals with advantageous traits have a greater chance of passing their genetic information to the next generation, thus driving the evolutionary process toward more optimal solutions. Such approaches are particularly valuable when heuristic solutions are needed to explore extensive combinatorial and permutation landscapes.

Some evolutionary algorithms operate with discrete, others with continuous sets of parameters. Here, we focus on the latter since discrete tasks can be seen as a subcategory of continuous tasks. Typically, the structure of the parameter space is a priori unknown. Thus, the initial population is often sampled from a standard normal distribution. As explained above, this initially random population is successively adapted and refined, generation by generation, to perform well on an arbitrary objective function. Thus, initially randomized parameters are successively varied by evolutionary algorithms into sets of potentially highly structured parameters that perform well on the specified task, eventually (and hopefully) solving the designated problem by optimizing the objective function.
Thus, evolutionary algorithms can be understood as generative models that use heuristic information about already explored regions of the parameter space (at least from the previous generation) to sample potentially better-adapted offspring individuals for the next generation (c.f., CMA-ES ( Hansen et al., 2003 ) , etc.).

### 2.2 Diffusion Models

Diffusion models, such as denoising diffusion probabilistic models (DDPM) ( Ho et al., 2020 ) and denoising diffusion implicit models (DDIM) ( Song et al., 2020a ) , have shown promising generative capabilities in image, video, and even neural network parameters ( Wang et al., 2024 ) . Similar to other generative approaches such as GANs, VAEs, and flow-based models ( Dinh et al., 2016 ; Chen et al., 2019 ) , diffusion models transform a simple distribution, often a Gaussian, into a more complex distribution that captures the characteristics of the training data. Diffusion models achieve this, in contrast to other techniques, via iterative denoising steps, progressively transforming noisy data into less noisy ( Raya and Ambrogioni, 2024 ) , more coherent representations ( Sohl-Dickstein et al., 2015 ) .

Diffusion models have two phases: diffusion and denoising. In the diffusion phase, we are blending original data points with some extent of Gaussian noise. Specifically, let 𝒙 0 {\bm{x}}_{0} be the original data point and 𝒙 T {\bm{x}}_{T} be the fully distorted data, then the process of diffusion can be represented as:

where the amount of total noise ϵ ∼ 𝒩 ⁡ ( 0 , I ) {\bm{\epsilon}}\sim\mathcal{N}(0,I) added to the data 𝒙 0 {\bm{x}}_{0} at time step t ∈ [ 0 , T ] t\in[0,T] is controlled by α t \alpha_{t} that is monotonously decreasing from α 0 = 1 \alpha_{0}=1 to α T ∼ 0 \alpha_{T}\sim 0 . Thus, while 𝒙 0 {\bm{x}}_{0} represents the original data, 𝒙 T {\bm{x}}_{T} will consist entirely of Gaussian noise. To restore such diffused data, a predictive model, typically a neural network ϵ 𝜽 {\bm{\epsilon}}_{\bm{\theta}} with parameter 𝜽 \bm{\theta} , is trained to predict the added total noise given 𝒙 t {\bm{x}}_{t} and time step t t . Thus, diffusion models can be trained by minimizing the loss function:

where p data p_{\text{data}} is the distribution of training data. So, conventionally, diffusion models are understood as predicting the added noise during the diffusion process.

In the denoising phase, starting with a noisy pattern, the trained models are used to iteratively remove the predicted noise from current data: from 𝒙 T ∼ 𝒩 ⁡ ( 0 , I ) {\bm{x}}_{T}\sim\mathcal{N}(0,I) , iteratively refine to 𝒙 T − 1 , 𝒙 T − 2 {\bm{x}}_{T-1},{\bm{x}}_{T-2} , … \dotsc , until restoring the data 𝒙 0 {\bm{x}}_{0} . In the DDIM framework, this sampling process is given by:

where σ t \sigma_{t} controls the amount of noise 𝒘 ∼ 𝒩 ⁡ ( 0 , I ) {\bm{w}}\sim\mathcal{N}(0,I) added during the denoising phase. Notably, the schedule of α t \alpha_{t} and σ t \sigma_{t} will both affect the denoising process and can be chosen based on our needs under the DDIM framework.

## 3 Diffusion Models are Evolutionary Algorithms

Similar to the relationship between energy and probability in statistical physics, evolutionary search can be connected to generative tasks by mapping fitness to probability density: higher fitness corresponds to higher probability density. Thus, given a fitness function f : ℝ n → ℝ f:\mathbb{R}^{n}\to\mathbb{R} , we can choose a mapping g g to transform f f into a probability density function p ⁡ ( 𝒙 ) = g ⁡ [ f ⁡ ( 𝒙 ) ] p({\bm{x}})=g[f({\bm{x}})] . When aligning the denoising process in a diffusion model with evolution, we want 𝒙 0 {\bm{x}}_{0} to follow this density function, i.e., p ⁡ ( 𝒙 0 = 𝒙 ) = g ⁡ [ f ⁡ ( 𝒙 ) ] p({\bm{x}}_{0}={\bm{x}})=g[f({\bm{x}})] . This requires an alternative view of diffusion models ( Song et al., 2020a ) : diffusion models are directly predicting the original data samples from noisy versions of those samples at each time step. Given the diffusion process 𝒙 t = α t ​ 𝒙 0 + 1 − α t ​ ϵ {\bm{x}}_{t}=\sqrt{\alpha_{t}}{\bm{x}}_{0}+\sqrt{1-\alpha_{t}}{\bm{\epsilon}} , we can easily express 𝒙 0 {\bm{x}}_{0} in terms of the noise ϵ {\bm{\epsilon}} , and vise versa:

In diffusion models, the error ϵ {\bm{\epsilon}} between 𝒙 0 {\bm{x}}_{0} and 𝒙 t {\bm{x}}_{t} is estimated by a neural network, i.e., ϵ ^ = ϵ θ ​ ( 𝒙 t , t ) {\hat{\bm{\epsilon}}={\bm{\epsilon}}_{\theta}({\bm{x}}_{t},t)} . Thus, Equation 4 provides an estimation 𝒙 ^ 0 \hat{\bm{x}}_{0} for 𝒙 0 {\bm{x}}_{0} when replacing ϵ {\bm{\epsilon}} with ϵ ^ \hat{\bm{\epsilon}} . Hence, the sampling process of DDIM ( Song et al., 2020a ) in Equation 3 can be written as:

Since the denoising step in diffusion models requires an estimation of 𝒙 0 {\bm{x}}_{0} , we need to derive it from sample 𝒙 t {\bm{x}}_{t} and the corresponding fitness f ⁡ ( 𝒙 t ) f({\bm{x}}_{t}) . The estimation of 𝒙 0 {\bm{x}}_{0} can be expressed as a conditional probability p ⁡ ( 𝒙 0 = 𝒙 | 𝒙 t ) p({\bm{x}}_{0}={\bm{x}}|{\bm{x}}_{t}) . Using Bayes’ theorem and p ⁡ ( 𝒙 0 = 𝒙 ) = g ⁡ [ f ⁡ ( 𝒙 ) ] p({\bm{x}}_{0}={\bm{x}})=g[f({\bm{x}})] yields:

Here, p ⁡ ( 𝒙 t | 𝒙 0 = 𝒙 ) p({\bm{x}}_{t}|{\bm{x}}_{0}={\bm{x}}) can be computed easily by 𝒩 ⁡ ( 𝒙 t , α t ​ 𝒙 , 1 − α t ) \mathcal{N}({\bm{x}}_{t};\sqrt{\alpha_{t}}{\bm{x}},1-\alpha_{t}) given the design of the diffusion process, i.e., 𝒙 t = α t ​ 𝒙 0 + 1 − α t ​ ϵ {\bm{x}}_{t}=\sqrt{\alpha_{t}}{\bm{x}}_{0}+\sqrt{1-\alpha_{t}}{{\bm{\epsilon}}} . Since deep-learning-based diffusion models are trained using mean squared error loss, the 𝒙 0 {\bm{x}}_{0} estimated by 𝒙 t {\bm{x}}_{t} should be the weighted average of the sample 𝒙 {\bm{x}} . Hence, the estimation function of 𝒙 0 {\bm{x}}_{0} becomes:

where p eval p_{\text{eval}} is the evaluation sample on which we compute the fitness score, here given by the current population 𝑿 t = ( 𝒙 t ( 1 ) , 𝒙 t ( 2 ) , … , 𝒙 t ( N ) ) {\bm{X}}_{t}=({\bm{x}}_{t}^{(1)},{\bm{x}}_{t}^{(2)},...,{\bm{x}}_{t}^{(N)}) of N N individuals. Equation 7 has three weight terms: The first term g ⁡ [ f ⁡ ( 𝒙 ) ] g[f({\bm{x}})] assigns larger weights to high fitness samples. For each individual sample 𝒙 t {\bm{x}}_{t} , the second Gaussian term 𝒩 ⁡ ( 𝒙 t , α t ​ 𝒙 , 1 − α t ) \mathcal{N}({\bm{x}}_{t};\sqrt{\alpha_{t}}{\bm{x}},1-\alpha_{t}) makes each individual only sensitive to local neighbors of evaluation samples. The third term p ⁡ ( 𝒙 t ) p({\bm{x}}_{t}) is a normalization term. Hence, 𝒙 ^ 0 \hat{\bm{x}}_{0} can be simplified to:

where Z Z is the normalization term:

When substituting Equation 8 into Equation 4 we can express ϵ ^ \hat{\bm{\epsilon}} as:

and by substituting Equations 8 and 10 into Equation 5 , we derive the Diffusion Evolution algorithm: an evolutionary optimization procedure based on iterative error correction akin to diffusion models but without relying on neural networks at all, unlike previous works ( Krishnamoorthy et al., 2023 ; Yan and Jin, 2024 ) . See the psuedocode of Diffusion Evolution in Algorithm 1 . When inversely denoising, i.e., evolving from time T T to 0 0 , while increasing α t \alpha_{t} , the Gaussian term will initially have a high variance, allowing global exploration at first. As the evolution progresses, the variance decreases giving lower weight to distant populations, leads to local optimization (exploitation). This locality avoids global competition, akin to reproductive isolation in biology, enabling the algorithm to maintain multiple solutions and balance exploration and exploitation. The weighted average in Equation 7 then acts as a gene recombination operation. Hence, the denoising process of diffusion models can be understood in an evolutionary manner: 𝒙 ^ 0 {\hat{{\bm{x}}}}_{0} represents an estimated high fitness parameter target. In contrast, 𝒙 t {\bm{x}}_{t} can be considered as diffused from high-fitness points. The first two parts in the Equation 5 , i.e., α t − 1 ​ 𝒙 ^ 0 + 1 − α t − 1 − σ t 2 ​ ϵ ^ , \sqrt{\alpha_{t-1}}{\hat{{\bm{x}}}}_{0}+\sqrt{1-\alpha_{t-1}-\sigma_{t}^{2}}\hat{{\bm{\epsilon}}}, guide the individuals towards high fitness targets in small steps. The last part of Equation 5 , σ t ​ 𝒘 \sigma_{t}{\bm{w}} , is an integral part of diffusion models, perturbing the parameters in our approach similarly to random mutations.

Figure 2 (a) demonstrates the detailed evolution process of a multi-target fitness landscape with two optimal points (see exact fitness function in Appendix A.1 ). Each individual estimates high fitness parameter targets and moves toward the target along with random mutations. The high fitness parameter targets 𝒙 ^ 0 {\hat{{\bm{x}}}}_{0} are estimated based on their neighbors’ fitness scores (neighbors are shown in blue disks, with radius proportional to 1 − α t / α t \sqrt{1-\alpha_{t}}/\sqrt{\alpha_{t}} , see Appendix A.3 ). The estimated targets 𝒙 ^ 0 {\hat{{\bm{x}}}}_{0} typically moving toward targets faster than the individuals while the individuals are successively refined in small denoising steps in the direction of the estimated target, see Figure 2 (b). Although 𝒙 ^ 0 {\hat{{\bm{x}}}}_{0} often have higher fitness, they exhibit lower diversity, hence they are used as a goal of individuals instead of the final solutions. This difference also provides flexibility in balancing between more greedy and more diverse strategies.

## 4 Experiments

We conduct two sets of experiments to study Diffusion Evolution in terms of diversity and solving complex reinforcement learning tasks. Moreover, we utilize techniques from the diffusion models literature to improve Diffusion Evolution. In the first experiment, we adopt an accelerated sampling method ( Nichol and Dhariwal, 2021 ) to significantly reduce the number of iterations. In the second experiment, we propose Latent Space Diffusion Evolution, inspired by latent space diffusion models ( Rombach et al., 2022 ) , allowing us to deploy our approach to complex problems with high-dimensional parameter spaces by exploring a lower-dimensional latent space.

### 4.1 Multi-target Evolution

To compare our method to selected mainstream evolutionary algorithms, we choose five different two-dimensional fitness landscapes as benchmarks: The Rosenbrock and Beale fitness functions have a single optimal point, while the Himmelblau, Ackley, and Rastrigin functions have multiple optimal solutions, see Appendix A.4 for more details; we compare our method to other evolutionary strategies, including CMA-ES ( Hansen et al., 2003 ) , OpenES ( Salimans et al., 2017 ) , PEPG ( Sehnke et al., 2010 ) , and MAP-Elite ( Mouret and Clune, 2015 ) . The experiments show that our Diffusion Evolution algorithm can find diverse solutions on the Himmelblau, Ackley, and Rastrigin functions. In contrast, CMA-ES and OpenES struggle, as they either focus on finding a single solution or get distracted by multiple high-fitness peaks, leading to sub-optimal results. While the MAP-Elite method demonstrates diverse solutions, the corresponding average fitness is lower than that of our method. Our experiments demonstrate that the Diffusion Evolution algorithm can identify high-fitness and diverse solutions and adapt to various fitness landscapes (see Figure 3 and Table 1 ).

The most time-consuming part of evolutionary algorithms is often the fitness evaluation. In this experiment, we adopt an accelerated sampling method from the diffusion models literature to reduce the number of iterations. As proposed by Nichol and Dhariwal (2021) , instead of the default α t \alpha_{t} scheduling of DDPM, a cosine scheduling α t = cos ⁡ ( π ​ t / T ) / 2 + 1 / 2 \alpha_{t}=\cos(\pi t/T)/2+1/2 leads to better performance when T T is small (see Appendix A.2 for a detailed comparison). With this, we can significantly reduce the number of fitness evaluations while maintaining sampling diversity and quality.

Notations: highest value , second highest value , third highest value . Superscript numbers on Rastrigin functions indicate the dimensions of the fitness function.

To systematically compare different methods, we repeated the evolution 100 times for each method. In all experiments, we rescaled the fitness functions to the range 0 to 1, with 1 representing the highest fitness (see Appendix A.4 ). Each experiment was conducted with a population of 512 for 25 iterations, except for the OpenES method, which requires 1000 steps to converge. To quantify diversity, we then calculated the Shannon entropy of the final population by gridding the space and counting the individuals in different grid cells (we select the top-64 fitness individuals, focusing solely on elite individuals). The results in Table 1 show that our method consistently finds diverse solutions without sacrificing fitness performance. While CMA-ES shows high entropy on the Ackley and Rastrigin functions, it finds significantly lower fitness solutions compared to Diffusion Evolution, suggesting CMA-ES is distracted by multiple solutions rather than finding diverse ones (see examples in Figure 3 ). Similarly, the MAP-Elite algorithm shows the highest diversity but compromises on fitness, yielding the lowest fitness for most tasks. In contrast, our Diffusion Evolution algorithm neurally excels at balancing quality and diversity, despite not being explicitly designed for this purpose, as detailed in Appendix A.4.3 .

### 4.2 Latent Space Diffusion Evolution

Here, we apply the Diffusion Evolution method to reinforcement learning tasks ( Sutton and Barto, 1998 ) to train neural networks for controlling the cart-pole system ( Barto et al., 1983 ) , among other tasks (see Appendix A.5 ). This system has a cart with a hinged pole, and the objective is to keep the pole vertical as long as possible by moving the cart sideways while not exceeding a certain range, see Figure 4 (d). The game is terminated if the pole angle exceeds ± 12 ∘ \pm 12^{\circ} or the cart position exceeds ± 2.4 \pm 2.4 . Thus, longer duration yields higher fitness. We use a two-layer neural network of 58 parameters to control the cart, with inputs being the current position, velocity, pole angle, and pole angular velocity. The output of the neural network determines whether to move left or right. See more details about the neural network in Appendix A.5.1 . The task is considered solved when a fitness score (cumulative reward) of 500 is reached consistently over several episodes.

Deploying our original Diffusion Evolution method to high-dimensional parameter spaces may result in poor performance, see high-dimensional Rastrigin functions in Table 1 . To address this issue, we propose Latent Space Diffusion Evolution : inspired by the latent space diffusion model ( Rombach et al., 2022 ) , we map individual parameters into a lower-dimensional latent space in which we perform the Diffusion Evolution algorithm. This approach significantly improves performance. This approach is motivated from analyzing the Gaussian term in Equation 8 which we use to estimate the original points 𝒙 ^ 0 \hat{\bm{x}}_{0} . In higher dimensions, the increased pairwise distances between parameters cause the evolution process to become more localized and consequently slower. Moreover, the parameter or genotype space may have dimensions that do not effectively impact fitness, known as sloppiness ( Gutenkunst et al., 2007 ) . Assigning random values to these dimensions often does not affect fitness, similar to genetic drift ( KIMURA, 1991 ) or neutral genes ( King and Jukes, 1969 ) , suggesting the true high-fitness genotype distribution is lower-dimensional. The straightforward approach is directly denoising in a lower-dimensional latent space 𝒛 {\bm{z}} and estimating high-quality targets 𝒛 0 {\bm{z}}_{0} via:

However, this approach requires a decoder and a new fitness function f ′ f^{\prime} for 𝒛 {\bm{z}} , which can be challenging to obtain. To circumvent this, we approximate latent diffusion by using the latent space only to calculate the distance between individuals. Although we do not know the exact distribution of 𝒙 {\bm{x}} a priori, a random projection can often preserve distance relations between populations, as suggested by the Johnson-Lindenstrauss lemma ( Johnson, 1984 ) . To this end, we change Equation 11 to:

where 𝒛 = 𝑬 ​ 𝒙 {\bm{z}}={\bm{E}}{\bm{x}} , 𝑬 i ​ j ∼ 𝒩 ( d , D ) ​ ( 0 , 1 / D ) {\bm{E}}_{ij}\sim\mathcal{N}^{(d,D)}(0,1/D) , D D is the dimension of 𝒙 {\bm{x}} , and d d is the latent space dimension ( Johnson, 1984 ) , see Algorithm 2 in the Appendix. Here we choose d = 2 d=2 in our experiments for visualization purposes. The results show the effectiveness of Latent Diffusion Evolution on the cart-pole task and significant improvements in benchmarks and other reinforcement learning tasks (see Table 1 and 5 ). We found that latent evolution remains effective even within a significantly higher-dimensional parameter space. For example, using a three-layer neural network with 17,410 17,410 parameters, it still achieving strong performance, see Figure 4 (b). By combining this approach with an accelerated sampling method, the cart-pole task can be solved in just 10 10 generations, using a population size of 512 512 and one fitness evaluation per individual. As shown in Appendix A.5 , our approach demonstrates effectiveness in a variety of reinforcement learning tasks. This highlights the potential of using tools and theories from the diffusion model domain in evolutionary optimization tasks and vice versa , opening up broad opportunities to improve and understand evolution from a new perspective.

## 5 Discussion

By aligning diffusion models with evolutionary processes, we demonstrate that diffusion models are evolutionary algorithms, and evolution can be viewed as a generative process . The Diffusion Evolution process inherently includes mutation, selection, hybridization, and reproductive isolation, indicating that diffusion and evolution are two sides of the same coin . Our Diffusion Evolution algorithm leverages this theoretical connection to improve solution diversity without compromise quality too much compared to standard approaches. By integrating latent space diffusion and accelerated sampling, our method scales to high-dimensional spaces, enabling the training of neural network agents in reinforcement learning environments with exceptionally short training time.

This equivalence between the two fields offers valuable insights from both deep learning and evolutionary computation. Through the lens of machine learning, the evolutionary process can be viewed as nature’s way of learning and optimizing strategies for survival of species over generations. Similarly, our Diffusion Evolution algorithm iteratively refines estimation of high-fitness parameters, continuously learning and adapting to the fitness landscape.
This positions evolutionary algorithms not merely as optimization tools, but also as learning frameworks that enhance understanding and functionality through iterative refinement. Conversely, framing evolution as a diffusion process offers a concrete mathematical formulation. In contrast to previous work ( Ao, 2005 ) , we provide an explicit and implementable evolutionary framework.

The connection between diffusion and evolution enables mutual contributions between the two fields. Diffusion models are extensively studied in the contexts of controlling, optimization, and probability theory, offering robust tools to analyze and enhance evolutionary algorithms. In our experiments, leveraging concepts from diffusion models enabled flexible strategies while maintaining the effectiveness of evolutionary processes. For instance, accelerated sampling methods ( Nichol and Dhariwal, 2021 ) can be applied seamlessly to Diffusion Evolution to accelerate the optimization process. Latent diffusion models ( Rombach et al., 2022 ) inspired our Latent Space Diffusion Evolution, enabling evolution in high-dimensional spaces and substantially improving performance. Other advancements in the diffusion model field hold the potential to enhance our understanding of evolutionary processes. For instance, non-Gaussian noise diffusion models ( Bansal et al., 2024 ) , discrete denoising diffusion models, classifier free guidance ( Ho and Salimans, 2022 ) , and theoretical studies, e.g., spontaneous symmetry breaking ( Raya and Ambrogioni, 2024 ) in the generative process of diffusion models unveil entirely new possibilities and perspectives for understanding and advancing evolutionary methods; c.f. our complimentary Conditional Diffusion Evolution ( Hartl et al., 2024 ) . While diffusion models are inherently designed with a finite number of sampling steps, viewing them through the lens of non-equilibrium thermodynamics, such as Langevin dynamics ( Song et al., 2020b ) , may allow for open-ended evolution, a characteristic inherent in natural evolution.

However, this parallel we draw here between evolution and diffusion models also gives rise to several challenges and open questions. Could other diffusion model implementations yield different evolutionary methods with diverse and unique features? Can advancements in diffusion models help introduce inductive biases into evolutionary algorithms? How do latent diffusion models correlate with neutral genes? Additionally, can insights from the field of evolution enhance diffusion models? These questions highlight the potential of this duality and synergy between diffusion and evolution.

## Acknowledgments

The authors acknowledge the Tufts University High Performance Compute Cluster 2 2 2 https://it.tufts.edu/high-performance-computing and the Vienna Scientific Cluster 3 3 3 https://www.vsc.ac.at which have been utilized for the research reported in this paper. M.L. gratefully acknowledges support via grant 62212
from the John Templeton Foundation, via grant TWCF0606 from the Templeton World Charity Foundation, and via a sponsored research agreement from Astonishing Labs. BH acknowledges an APART-MINT stipend by the Austrian Academy of Sciences.

## References

- Ao (2005) P. Ao Laws in darwinian evolutionary theory . Physics of life Reviews 2 ( 2 ), pp. 117–156 . Cited by: §1 , §5 .

- Baldwin (2018) J. M. Baldwin A new factor in evolution . Diacronia , pp. 1–13 . Cited by: §1 .

- Bansal et al. (2024) A. Bansal, E. Borgnia, H. Chu, J. Li, H. Kazemi, F. Huang, M. Goldblum, J. Geiping, and T. Goldstein Cold diffusion: inverting arbitrary image transforms without noise . Advances in Neural Information Processing Systems 36 . Cited by: §5 .

- Barto et al. (1983) A. G. Barto, R. S. Sutton, and C. W. Anderson Neuronlike adaptive elements that can solve difficult learning control problems . IEEE transactions on systems, man, and cybernetics , pp. 834–846 . Cited by: §4.2 .

- Brooks et al. (2024) T. Brooks, B. Peebles, C. Holmes, W. DePue, Y. Guo, L. Jing, D. Schnurr, J. Taylor, T. Luhman, E. Luhman, et al. Video generation models as world simulators . Cited by: §1 .

- Chen et al. (2019) R. T. Chen, J. Behrmann, D. K. Duvenaud, and J. Jacobsen Residual flows for invertible generative modeling . Advances in Neural Information Processing Systems 32 . Cited by: §2.2 .

- Courville et al. (2006) A. C. Courville, N. D. Daw, and D. S. Touretzky Bayesian theories of conditioning in a changing world . Trends in cognitive sciences 10 ( 7 ), pp. 294–300 . Cited by: §1 .

- Darwin (1959) C. Darwin The origin of species, 1859-1959 . Bios 30 ( 2 ), pp. 67–72 . Cited by: §1 .

- Dawkins (1996) R. Dawkins The blind watchmaker: why the evidence of evolution reveals a universe without design . WW Norton & Company . Cited by: §1 .

- Dawkins (2016) R. Dawkins The selfish gene . Oxford university press . Cited by: §1 .

- Dayan and Abbott (2001) P. Dayan and L. F. Abbott Theoretical neuroscience: computational and mathematical modeling of neural systems . Computational neuroscience , Massachusetts Institute of Technology Press . External Links: ISBN 978-0-262-04199-7 Cited by: §1 .

- Dennett (1995) D. C. Dennett Darwin’s dangerous idea . The Sciences 35 ( 3 ), pp. 34–40 . Cited by: §1 .

- Dinh et al. (2016) L. Dinh, J. Sohl-Dickstein, and S. Bengio Density estimation using real nvp . arXiv preprint arXiv:1605.08803 . Cited by: §2.2 .

- Fields and Levin (2020) C. Fields and M. Levin Does evolution have a target morphology? . Organisms. Journal of Biological Sciences 4 ( 1 ), pp. 57–76 . Cited by: §1 .

- Golberg (1989) D. E. Golberg Genetic algorithms in search, optimization, and machine learning . Addion wesley 1989 ( 102 ), pp. 36 . Cited by: §1 , §2.1 .

- Goodfellow et al. (2014) I. Goodfellow, J. Pouget-Abadie, M. Mirza, B. Xu, D. Warde-Farley, S. Ozair, A. Courville, and Y. Bengio Generative adversarial nets . Advances in neural information processing systems 27 . Cited by: §1 , §1 .

- Gould (2002) S. J. Gould The structure of evolutionary theory . Harvard university press . Cited by: §1 .

- Grefenstette (1993) J. J. Grefenstette Genetic algorithms and machine learning . In Proceedings of the sixth annual conference on Computational learning theory , pp. 3–4 . Cited by: §1 , §2.1 .

- Gutenkunst et al. (2007) R. N. Gutenkunst, J. J. Waterfall, F. P. Casey, K. S. Brown, C. R. Myers, and J. P. Sethna Universally sloppy parameter sensitivities in systems biology models . PLoS computational biology 3 ( 10 ), pp. e189 . Cited by: §4.2 .

- Hansen et al. (2003) N. Hansen, S. D. Müller, and P. Koumoutsakos Reducing the time complexity of the derandomized evolution strategy with covariance matrix adaptation (cma-es) . Evolutionary computation 11 ( 1 ), pp. 1–18 . Cited by: §2.1 , §4.1 .

- Hansen and Ostermeier (2001) N. Hansen and A. Ostermeier Completely derandomized self-adaptation in evolution strategies . Evolutionary computation 9 ( 2 ), pp. 159–195 . Cited by: §1 , §2.1 .

- Hansen (2016) N. Hansen The cma evolution strategy: a tutorial . arXiv preprint arXiv:1604.00772 . Cited by: §1 .

- Hartl et al. (2024) B. Hartl, Y. Zhang, H. Hazan, and M. Levin Heuristically adaptive diffusion-model evolutionary strategy . External Links: 2411.13420 , Link Cited by: §1 , §5 .

- Hinton et al. (1987) G. E. Hinton S. J. Nowlan et al. How learning can guide evolution . Complex systems 1 ( 3 ), pp. 495–502 . Cited by: §1 .

- Ho et al. (2020) J. Ho, A. Jain, and P. Abbeel Denoising diffusion probabilistic models . Advances in neural information processing systems 33 , pp. 6840–6851 . Cited by: §A.2 , §1 , §2.2 .

- Ho and Salimans (2022) J. Ho and T. Salimans Classifier-free diffusion guidance . arXiv preprint arXiv:2207.12598 . Cited by: §5 .

- Holland (1992) J. H. Holland Adaptation in natural and artificial systems: an introductory analysis with applications to biology, control, and artificial intelligence . MIT press . Cited by: §1 , §2.1 .

- Holland (2000) J. H. Holland Emergence: from chaos to order . OUP Oxford . Cited by: §1 .

- Johnson (1984) W. B. Johnson Extensions of lipshitz mapping into hilbert space . In Conference modern analysis and probability, 1984 , pp. 189–206 . Cited by: §4.2 , §4.2 .

- Kandel (2013) E. R. Kandel Principles of neural science, fifth edition . McGraw Hill Professional . External Links: ISBN 978-0-07-139011-8 Cited by: §1 .

- KIMURA (1991) M. KIMURA The neutral theory of molecular evolution: a review of recent evidence . The Japanese Journal of Genetics 66 ( 4 ), pp. 367–386 . External Links: Document Cited by: §4.2 .

- King and Jukes (1969) J. L. King and T. H. Jukes Non-darwinian evolution . Science 164 ( 3881 ), pp. 788–798 . External Links: Document , Link , https://www.science.org/doi/pdf/10.1126/science.164.3881.788 Cited by: §4.2 .

- Kingma (2013) D. P. Kingma Auto-encoding variational bayes . arXiv preprint arXiv:1312.6114 . Cited by: §1 .

- Kouvaris et al. (2017) K. Kouvaris, J. Clune, L. Kounios, M. Brede, and R. A. Watson How evolution learns to generalise: using the principles of learning theory to understand the evolution of developmental organisation . PLoS computational biology 13 ( 4 ), pp. e1005358 . Cited by: §1 .

- Krishnamoorthy et al. (2023) S. Krishnamoorthy, S. M. Mashkaria, and A. Grover Diffusion models for black-box optimization . In Proceedings of the 40th International Conference on Machine Learning , A. Krause, E. Brunskill, K. Cho, B. Engelhardt, S. Sabato, and J. Scarlett (Eds.) , Proceedings of Machine Learning Research , Vol. 202 , pp. 17842–17857 . External Links: Link Cited by: §3 .

- Lehman and Stanley (2011) J. Lehman and K. O. Stanley Abandoning objectives: evolution through the search for novelty alone . Evolutionary computation 19 ( 2 ), pp. 189–223 . Cited by: §1 .

- Levin (2022) M. Levin Technological approach to mind everywhere: an experimentally-grounded framework for understanding diverse bodies and minds . Frontiers in systems neuroscience 16 , pp. 768201 . Cited by: §1 .

- Levin (2023) M. Levin Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology . Cellular and Molecular Life Sciences 80 ( 6 ), pp. 142 . Cited by: §1 .

- Mitchell and Cheney (2024) K. J. Mitchell and N. Cheney The genomic code: the genome instantiates a generative model of the organism . arXiv preprint arXiv:2407.15908 . Cited by: §1 .

- Mouret and Clune (2015) J. Mouret and J. Clune Illuminating search spaces by mapping elites . arXiv preprint arXiv:1504.04909 . Cited by: §A.4.3 , §4.1 .

- Nichol and Dhariwal (2021) A. Q. Nichol and P. Dhariwal Improved denoising diffusion probabilistic models . In International conference on machine learning , pp. 8162–8171 . Cited by: §A.2 , §A.2 , §1 , §4.1 , §4 , §5 .

- Ping et al. (2014) A. Ping et al. Equivalent formulations of “the equation of life” . Chinese Physics. B 23 . Cited by: §1 .

- Power et al. (2015) D. A. Power, R. A. Watson, E. Szathmáry, R. Mills, S. T. Powers, C. P. Doncaster, and B. Czapp What can ecosystems learn? expanding evolutionary ecology with learning theory . Biology direct 10 , pp. 1–24 . Cited by: §1 .

- Pugh et al. (2016) J. K. Pugh, L. B. Soros, and K. O. Stanley Quality diversity: a new frontier for evolutionary computation . Frontiers in Robotics and AI 3 , pp. 202845 . Cited by: §A.4.3 .

- Raya and Ambrogioni (2024) G. Raya and L. Ambrogioni Spontaneous symmetry breaking in generative diffusion models . Advances in Neural Information Processing Systems 36 . Cited by: §2.2 , §5 .

- Rombach et al. (2022) R. Rombach, A. Blattmann, D. Lorenz, P. Esser, and B. Ommer High-resolution image synthesis with latent diffusion models . In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition , pp. 10684–10695 . Cited by: §1 , §1 , §4.2 , §4 , §5 .

- Rosen (1991) R. Rosen Life itself: a comprehensive inquiry into the nature, origin, and fabrication of life . Columbia University Press . Cited by: §1 .

- Salimans et al. (2017) T. Salimans, J. Ho, X. Chen, S. Sidor, and I. Sutskever Evolution strategies as a scalable alternative to reinforcement learning . arXiv preprint arXiv:1703.03864 . Cited by: §4.1 .

- Sehnke et al. (2010) F. Sehnke, C. Osendorfer, T. Rückstieß, A. Graves, J. Peters, and J. Schmidhuber Parameter-exploring policy gradients . Neural Networks 23 ( 4 ), pp. 551–559 . Cited by: §1 , §2.1 , §4.1 .

- Smith and Szathmary (1997) J. M. Smith and E. Szathmary The major transitions in evolution . OUP Oxford . Cited by: §1 .

- Sohl-Dickstein et al. (2015) J. Sohl-Dickstein, E. Weiss, N. Maheswaranathan, and S. Ganguli Deep unsupervised learning using nonequilibrium thermodynamics . In International conference on machine learning , pp. 2256–2265 . Cited by: §1 , §2.2 .

- Song et al. (2020a) J. Song, C. Meng, and S. Ermon Denoising diffusion implicit models . arXiv preprint arXiv:2010.02502 . Cited by: §1 , §2.2 , §3 , §3 .

- Song et al. (2020b) Y. Song, J. Sohl-Dickstein, D. P. Kingma, A. Kumar, S. Ermon, and B. Poole Score-based generative modeling through stochastic differential equations . arXiv preprint arXiv:2011.13456 . Cited by: §1 , §5 .

- Sutton and Barto (1998) R. S. Sutton and A. G. Barto Reinforcement learning: an introduction mit press . Cambridge, MA 22447 , pp. 10 . Cited by: §4.2 .

- Szathmáry (2015) E. Szathmáry Toward major evolutionary transitions theory 2.0 . Proceedings of the National Academy of Sciences 112 ( 33 ), pp. 10104–10111 . Cited by: §1 .

- Vanchurin et al. (2022) V. Vanchurin, Y. I. Wolf, M. I. Katsnelson, and E. V. Koonin Toward a theory of evolution as multilevel learning . Proceedings of the National Academy of Sciences 119 ( 6 ), pp. e2120037119 . Cited by: §1 .

- Vikhar (2016) P. A. Vikhar Evolutionary algorithms: a critical review and its future prospects . In 2016 International conference on global trends in signal processing, information computing and communication (ICGTSPICC) , pp. 261–265 . Cited by: §1 , §2.1 .

- Wagner (2015) A. Wagner Arrival of the fittest: how nature innovates . Current . Cited by: §1 .

- Wang et al. (2024) K. Wang, Z. Xu, Y. Zhou, Z. Zang, T. Darrell, Z. Liu, and Y. You Neural network diffusion . arXiv preprint arXiv:2402.13144 . Cited by: §1 , §2.2 .

- Watson et al. (2022) R. A. Watson, M. Levin, and C. L. Buckley Design for an individual: connectionist approaches to the evolutionary transitions in individuality . Frontiers in Ecology and Evolution 10 , pp. 823588 . Cited by: §1 .

- Watson et al. (2016) R. A. Watson, R. Mills, C. Buckley, K. Kouvaris, A. Jackson, S. T. Powers, C. Cox, S. Tudge, A. Davies, L. Kounios, et al. Evolutionary connectionism: algorithmic principles underlying the evolution of biological organisation in evo-devo, evo-eco and evolutionary transitions . Evolutionary biology 43 , pp. 553–581 . Cited by: §1 .

- Watson and Szathmáry (2016) R. A. Watson and E. Szathmáry How can evolution learn? . Trends in ecology & evolution 31 ( 2 ), pp. 147–157 . Cited by: §1 .

- Watson and Levin (2023) R. Watson and M. Levin The collective intelligence of evolution and development . Collective Intelligence 2 ( 2 ), pp. 26339137231168355 . Cited by: §1 .

- Yan and Jin (2024) X. Yan and Y. Jin EmoDM: a diffusion model for evolutionary multi-objective optimization . arXiv preprint arXiv:2401.15931 . Cited by: §3 .

## Appendix A Appendix

### A.1 Two-peaks models

We first apply our method to a simple two-dimensional fitness function, with two optimal points, to demonstrate its behavior and capability of finding multiple solutions. We choose a continuous mixed Gaussian density function. The fitness function is a mixed Gaussian density function with means located at ( 1 , 1 ) (1,1) and ( − 1 , − 1 ) (-1,-1) . The fitness function is:

where 𝝁 1 = ( 1 , 1 ) \bm{\mu}_{1}=(1,1) and 𝝁 2 = ( − 1 , − 1 ) \bm{\mu}_{2}=(-1,-1) . And the σ = 0.1 \sigma=0.1 .

### A.2 Alpha and Noise Schedule

In our experiments, we tested three different schedules for α t \alpha_{t} , see Figure 5 (a) . The first is a simple linear schedule, used in the two-peaks demonstration:

The second is the schedule used in DDPM ( Ho et al., 2020 ) , which can be approximated by:

where β 0 \beta_{0} and γ \gamma are hyperparameters. These are calculated by constraining α 0 = 1 − ε \alpha_{0}=1-\varepsilon and α T = ε \alpha_{T}=\varepsilon , with ε = 10 − 4 \varepsilon=10^{-4} as the default.

The third schedule is the cosine schedule proposed by Nichol and Dhariwal (2021) and is used in both Figures 3 and 4 :

The cosine α \alpha scheduling demonstrates better performance when the total number of evolution steps are fewer than 100 100 (see Figure 5 (b)), aligning with the conclusions reported by Nichol and Dhariwal (2021) . Hence, we use cosine α \alpha scheduling by default unless otherwise specified.

For σ t \sigma_{t} , we follow the DDIM setting with a slight modification for better control:

where 0 ≤ σ m ≤ 1 0\leq\sigma_{m}\leq 1 is a hyperparameter to control the magnitude of noise. We use σ m = 1 \sigma_{m}=1 for most experiments, except for the experiment demonstrating the process in Figure 2 , which requires a lower noise magnitude σ m = 0.1 \sigma_{m}=0.1 for better visualization.

### A.3 Neighborhood of Individuals

In Figure 2 , we use blue discs to represent the neighborhood of each individual. The mean and standard deviation of an individual’s neighborhood can be derived from the Gaussian term in Equation 8 . Transforming this term into an equivalent form with 𝒙 {\bm{x}} as the variable and 𝒙 t {\bm{x}}_{t} as the parameter yields:

Hence, this Gaussian term can be transformed into a form where 𝒙 {\bm{x}} is the variable, which is more intuitive for identifying data points 𝒙 {\bm{x}} as the neighbors of 𝒙 t / α t {\bm{x}}_{t}/\sqrt{\alpha_{t}} . Thus, the neighborhood-discs are centered at 𝝁 = 𝒙 t / α t \bm{\mu}={\bm{x}}_{t}/\sqrt{\alpha_{t}} and have a squared radius of r 2 = ( 1 − α t ) / α t r^{2}=(1-\alpha_{t})/\alpha_{t} .

### A.4 Fitness Functions

To benchmark the solution diversity and performance, we choose eight different fitness functions to compare our method with other evolutionary strategies. All the functions depend on variable 𝒙 {\bm{x}} , with the objective being to minimize or maximize the function value. Specifically, we constrain the range of 𝒙 i {\bm{x}}_{i} to ( − 4 , 4 ) (-4,4) and set the objective of the Rastrigin function to be maximization instead of minimization to benchmark the capability of finding multiple solutions. All the functions are scaled by 4 4 , i.e., f ​ ( 𝒙 ) → f ′ ​ ( 4 ​ 𝒙 ) f({\bm{x}})\to f^{\prime}(4{\bm{x}}) , to ensure that the standard Gaussian distribution can cover the parameter space. The details of these fitness functions are shown in Table 2 .

#### A.4.1 Probability Mapping Function

To standardize the comparison, we apply the following fitness mapping function g g to convert target values to the highest fitness:

Here, T T is the temperature parameter used to control the sharpness of the probability density function, and f ∗ f^{*} is the target fitness value, with s s as the scale factor to make different functions comparable. The D D represents the distance function, defined as D ⁡ ( x , y ) = | x − y | D(x,y)=|x-y| , and D max D_{\max} is the maximum possible distance between the target fitness and the sampled fitness within the given parameter region. The g min g_{\min} is defined as exp ( − D max / ( s T ) ) \exp(-D_{\max}/(sT)) , representing the minimal possible probability value before rescaling. For each fitness function, we determine f ∗ f^{*} as the minimal or maximal value, depending on the optimization objective. The scale factor is determined by the standard deviation of fitness around their optimal points, with ranges adjusted for different functions. After this transformation, the lowest fitness is zero, and the highest fitness is one.

While we acknowledge that the choice of the probability mapping function can vary depending on the task, we use Equation 19 with a T T hyper-parameter to investigate how the probability mapping function affects the results and to determine the optimal g g function. As illustrated in Figure 6 , higher temperatures generally make fitness values less distinguishable, leading the algorithm to sample fewer high-fitness individuals while simultaneously increasing diversity. By evaluating the QD-score, as shown in Figure 6 (c), we recommend selecting T = 1 T=1 for most probability mapping functions when an appropriate scale factor s s is applied. For this reason, we use T = 1 T=1 for all benchmark and reinforcement learning experiments, except in Figure 3 , where we set T = 0.25 T=0.25 for better visualization.

Notations: highest value , second highest value , third highest value .

Superscript numbers on Rastrigin functions indicate the dimensions of the fitness function.

#### A.4.2 Estimating Entropy to Quantify Diversity

To quantify the diversity of the solutions, we divided the D D -dimensional space into 80 D 80^{D} grids and counted the frequencies of elite solutions within this space. We intentionally used this simple and coarse method to quantify entropy in order to eliminate the contribution of local diversity, focusing solely on the diversity of solutions across different basins. The entropy is calculated by:

where P i P_{i} is the probability of having a sample in grid i i .

#### A.4.3 Quality-Diversity Search

We use MAP-Elite ( Mouret and Clune, 2015 ) to perform quality-diversity search experiments, enabling us to compare our method’s ability to balance quality and diversity. Briefly, in addition to the fitness function, MAP-Elite requires an additional feature descriptor, c ⁡ ( 𝒙 ) c({\bm{x}}) . Using this feature descriptor, MAP-Elite only compares individuals within the same feature class. If a new individual introduces a novel feature, it is accepted and stored regardless of its fitness. Conversely, if the feature is already present, the fitness of the new individual is compared to the existing best individual within that feature class. To ensure a fair comparison between MAP-Elite and other evolutionary tasks, we use the same number of fitness evaluations. For instance, if Diffusion Evolution uses 512 512 populations and 25 25 iterations, then MAP-Elite is allocated 512 × 25 = 12,800 512\times 25=12,800 iterations, with each iteration proposing one new individual and evaluating its fitness once.

To apply MAP-Elite to benchmark functions, we manually designed a feature descriptor by dividing the parameter space into segments of a specified unit length l l . Specifically, the feature descriptor is defined as:

For simplicity, we set l = 1 l=1 in all experiments. We quantify the balance between quality and diversity using the quality-diversity score (QD-score) ( Pugh et al., 2016 ) , calculated as the sum of the highest rewards in each feature class. For methods other than MAP-Elite, we apply the same classification approach to divide individuals into feature classes and compute the QD-score by summing the highest rewards within each class. The comparison of QD-scores is presented in Table 4 .

In two-dimensional fitness functions, Diffusion Evolution and Latent Diffusion Evolution achieve QD-scores comparable to MAP-Elite. However, in higher-dimensional tasks, the QD-score of MAP-Elite drops significantly, whereas our Latent Diffusion Evolution demonstrates substantial better performance. This result indicates that our method effectively balances quality and diversity, particularly in high-dimensional settings, without being designed to do so.

Notations: highest value , second highest value , third highest value .

Superscript numbers on Rastrigin functions indicate the dimensions of the fitness function.

### A.5 Reinforcement Learning Experiments

We applied our Diffusion Evolution and Latent Diffusion Evolution methods to various reinforcement learning tasks using neural network architectures described in Appendix A.5.1 , including Acrobot, Cart Pole, Mountain Car, Continuous Mountain Car, and Pendulum. Our approach consistently achieves higher final rewards compared to CMA-ES, with statistically significant differences.

To assess the robustness of our method, we introduced a new scaling hyper-parameter s s , which transforms the original fitness function f ⁡ ( x ) f(x) into f s ​ ( x ) = f ​ ( s ​ x ) f_{s}(x)=f(sx) . This enables evaluation of performance across diverse parameter spaces. The results, presented in Table 5 and 6 , demonstrate that our method is robust across different choices of the scaling parameter s s . Furthermore, we observe that Latent Diffusion Evolution is always outperforming the original Diffusion Evolution in terms of success rate, supporting the rationale for introducing the latent approach. The CMA-ES method, although successful with certain populations, does not achieve a high success rate within the given steps. We hypothesize that the reason might be that CMA-ES is distracted by multiple solutions, leading to a significant proportion of unsuccessful outcomes.

Mountain Car † : continuous version of Mountain Car

Notations: highest value , second highest value , third highest value .

Mountain Car † : continuous version of Mountain Car

Notations: highest value , second highest value , third highest value .

#### A.5.1 Neural Network

The controller of the cart-pole system has four observational inputs: the current position, velocity, pole angle, and pole angular velocity. The system accepts two actions: move left or right. To model the controller, we use artificial neural networks with an input layer of 4 neurons corresponding to the four observations and an output layer of 2 neurons corresponding to the two actions. The action is determined by which output neuron has the higher value.

Our standard experiment uses a one-hidden-layer neural network with the hidden layer of 8 neurons, resulting in ( 4 × 8 + 8 ) + ( 8 × 2 + 2 ) = 58 (4\times 8+8)+(8\times 2+2)=58 parameters. We also use a deeper neural network with two hidden layers (each has 128 neurons), totaling ( 4 × 128 + 128 ) + ( 128 × 128 + 128 ) + ( 128 × 2 + 2 ) = 17,410 (4\times 128+128)+(128\times 128+128)+(128\times 2+2)=17,410 parameters. Both neural networks use the ReLU activation function.

We use similar neural network configurations for other reinforcement learning tasks, with adaptations based on the number of observations as well as the size and type (continuous or discrete) of operations. The design of neural networks generally follows similar principles in machine learning. Specifically, we rescaled the input to have a standard deviation of one to improve training.

### A.6 Latent Space Diffusion Evolution

Following is the pseudocode for Latent Space Diffusion Evolution algorithm. The difference from the original Diffusion Evolution (Algorithm 1 ) is indicated in light blue .