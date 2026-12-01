---
title: "Discovering faster matrix multiplication algorithms with reinforcement learning"
year: "2022"
doi: "10.1038/s41586-022-05172-4"
source_format: "xml"
source_path: "levin_archive/papers/2022AlhusseinDiscoveringFasterMatrixMultiplicationAlgorithmsWithReinforce.xml"
quality: "ok"
quality_reasons: ""
---

# Discovering faster matrix multiplication algorithms with reinforcement learning

## Abstract

Improving the efficiency of algorithms for fundamental computations can have a widespread impact, as it can affect the overall speed of a large amount of computations. Matrix multiplication is one such primitive task, occurring in many systems—from neural networks to scientific computing routines. The automatic discovery of algorithms using machine learning offers the prospect of reaching beyond human intuition and outperforming the current best human-designed algorithms. However, automating the algorithm discovery procedure is intricate, as the space of possible algorithms is enormous. Here we report a deep reinforcement learning approach based on AlphaZero1 for discovering efficient and provably correct algorithms for the multiplication of arbitrary matrices. Our agent, AlphaTensor, is trained to play a single-player game where the objective is finding tensor decompositions within a finite factor space. AlphaTensor discovered algorithms that outperform the state-of-the-art complexity for many matrix sizes. Particularly relevant is the case of 4 × 4 matrices in a finite field, where AlphaTensor’s algorithm improves on Strassen’s two-level algorithm for the first time, to our knowledge, since its discovery 50 years ago2. We further showcase the flexibility of AlphaTensor through different use-cases: algorithms with state-of-the-art complexity for structured matrix multiplication and improved practical efficiency by optimizing matrix multiplication for runtime on specific hardware. Our results highlight AlphaTensor’s ability to accelerate the process of algorithmic discovery on a range of problems, and to optimize for different criteria.

## Main

We focus on the fundamental task of matrix multiplication, and use deep reinforcement learning (DRL) to search for provably correct and efficient matrix multiplication algorithms. This algorithm discovery process is particularly amenable to automation because a rich space of matrix multiplication algorithms can be formalized as low-rank decompositions of a specific three-dimensional (3D) tensor{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}}, called the matrix multiplication tensor{{cite key="CR3" label="3." text="3."}}–{{cite key="CR7" doi="10.1017/S0962492921000076" label="7." text="Lim, 2021"}}. This space of algorithms contains the standard matrix multiplication algorithm and recursive algorithms such as Strassen’s{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}}, as well as the (unknown) asymptotically optimal algorithm. Although an important body of work aims at characterizing the complexity of the asymptotically optimal algorithm{{cite key="CR8" doi="10.1137/0210032" label="8." text="Schönhage, 1981"}}–{{cite key="CR12" label="12." text="12."}}, this does not yield practical algorithms{{cite key="CR5" label="5." text="5."}}. We focus here on practical matrix multiplication algorithms, which correspond to explicit low-rank decompositions of the matrix multiplication tensor. In contrast to two-dimensional matrices, for which efficient polynomial-time algorithms computing the rank have existed for over two centuries{{cite key="CR13" label="13." text="13."}}, finding low-rank decompositions of 3D tensors (and beyond) is NP-hard{{cite key="CR14" doi="10.1145/2512329" label="14." text="Hillar et al., 2013"}} and is also hard in practice. In fact, the search space is so large that even the optimal algorithm for multiplying two 3 × 3 matrices is still unknown. Nevertheless, in a longstanding research effort, matrix multiplication algorithms have been discovered by attacking this tensor decomposition problem using human search{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}},{{cite key="CR15" label="15." text="15."}},{{cite key="CR16" doi="10.1137/0120004" label="16." text="Hopcroft et al., 1971"}}, continuous optimization{{cite key="CR17" label="17." text="17."}}–{{cite key="CR19" label="19." text="19."}} and combinatorial search{{cite key="CR20" doi="10.1016/j.jsc.2020.10.003" label="20." text="Heule et al., 2021"}}. These approaches often rely on human-designed heuristics, which are probably suboptimal. We instead use DRL to learn to recognize and generalize over patterns in tensors, and use the learned agent to predict efficient decompositions.

We formulate the matrix multiplication algorithm discovery procedure (that is, the tensor decomposition problem) as a single-player game, called TensorGame. At each step of TensorGame, the player selects how to combine different entries of the matrices to multiply. A score is assigned based on the number of selected operations required to reach the correct multiplication result. This is a challenging game with an enormous action space (more than 1012 actions for most interesting cases) that is much larger than that of traditional board games such as chess and Go (hundreds of actions). To solve TensorGame and find efficient matrix multiplication algorithms, we develop a DRL agent, AlphaTensor. AlphaTensor is built on AlphaZero{{cite key="CR1" doi="10.1126/science.aar6404" pmid="30523106" label="1." text="Silver, 2018"}},{{cite key="CR21" label="21." text="21."}}, where a neural network is trained to guide a planning procedure searching for efficient matrix multiplication algorithms. Our framework uses a single agent to decompose matrix multiplication tensors of various sizes, yielding transfer of learned decomposition techniques across various tensors. To address the challenging nature of the game, AlphaTensor uses a specialized neural network architecture, exploits symmetries of the problem and makes use of synthetic training games.

AlphaTensor scales to a substantially larger algorithm space than what is within reach for either human or combinatorial search. In fact, AlphaTensor discovers from scratch many provably correct matrix multiplication algorithms that improve over existing algorithms in terms of number of scalar multiplications. We also adapt the algorithm discovery procedure to finite fields, and improve over Strassen’s two-level algorithm for multiplying 4 × 4 matrices for the first time, to our knowledge, since its inception in 1969. AlphaTensor also discovers a diverse set of algorithms—up to thousands for each size—showing that the space of matrix multiplication algorithms is richer than previously thought. We also exploit the diversity of discovered factorizations to improve state-of-the-art results for large matrix multiplication sizes. Through different use-cases, we highlight AlphaTensor’s flexibility and wide applicability: AlphaTensor discovers efficient algorithms for structured matrix multiplication improving over known results, and finds efficient matrix multiplication algorithms tailored to specific hardware, by optimizing for actual runtime. These algorithms multiply large matrices faster than human-designed algorithms on the same hardware.

## Algorithms as tensor decomposition

As matrix multiplication (**A**, **B**) ↦ **A****B** is bilinear (that is, linear in both arguments), it can be fully represented by a 3D tensor: see Fig. 1a for how to represent the 2 × 2 matrix multiplication operation as a 3D tensor of size 4 × 4 × 4, and refs. {{cite key="CR3" label="3." text="3."}},{{cite key="CR5" label="5." text="5."}},{{cite key="CR7" doi="10.1017/S0962492921000076" label="7." text="Lim, 2021"}} for more details. We write \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn for the tensor describing *n* × *n* matrix multiplication. The tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn is fixed (that is, it is independent of the matrices to be multiplied), has entries in {0, 1}, and is of size *n*2 × *n*2 × *n*2. More generally, we use \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n,m,p}Tn,m,p to describe the rectangular matrix multiplication operation of size *n* × *m* with *m* × *p* (note that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}={{\mathscr{T}}}_{n,n,n}Tn=Tn,n,n). By a decomposition of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn into *R* rank-one terms, we mean1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}=\mathop{\sum }\limits_{r=1}^{R}{{\bf{u}}}^{(r)}\otimes {{\bf{v}}}^{(r)}\otimes {{\bf{w}}}^{(r)},Tn=∑r=1Ru(r)⊗v(r)⊗w(r),where ⊗ denotes the outer (tensor) product, and **u**(*r*), **v**(*r*) and **w**(*r*) are all vectors. If a tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathscr{T}}T can be decomposed into *R* rank-one terms, we say the rank of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathscr{T}}T is at most *R*, or \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \,\text{Rank}\,({\mathscr{T}}\,)\le RRank(T)≤R. This is a natural extension from the matrix rank, where a matrix is decomposed into \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\sum }_{r=1}^{R}{{\bf{u}}}^{(r)}\otimes {{\bf{v}}}^{(r)}∑r=1Ru(r)⊗v(r).Fig. 1Matrix multiplication tensor and algorithms.**a**, Tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{2}T2 representing the multiplication of two 2 × 2 matrices. Tensor entries equal to 1 are depicted in purple, and 0 entries are semi-transparent. The tensor specifies which entries from the input matrices to read, and where to write the result. For example, as *c*1 = *a*1*b*1 + *a*2*b*3, tensor entries located at (*a*1, *b*1, *c*1) and (*a*2, *b*3, *c*1) are set to 1. **b**, Strassen's algorithm{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}} for multiplying 2 × 2 matrices using 7 multiplications. **c**, Strassen's algorithm in tensor factor representation. The stacked factors **U**, **V** and **W** (green, purple and yellow, respectively) provide a rank-7 decomposition of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{2}T2 (equation (1)). The correspondence between arithmetic operations (**b**) and factors (**c**) is shown by using the aforementioned colours.

A decomposition of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn into *R* rank-one terms provides an algorithm for multiplying arbitrary *n* × *n* matrices using *R* scalar multiplications (see Algorithm 1). We refer to Fig. 1b,c for an example algorithm multiplying 2 × 2 matrices with *R* = 7 (Strassen’s algorithm).

Crucially, Algorithm 1 can be used to multiply block matrices. By using this algorithm recursively, one can multiply matrices of arbitrary size, with the rank *R* controlling the asymptotic complexity of the algorithm. In particular, *N* × *N* matrices can be multiplied with asymptotic complexity \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{O}}({N}^{{\log }_{n}(R)})O(Nlogn(R)); see ref. {{cite key="CR5" label="5." text="5."}} for more details.

## DRL for algorithm discovery

We cast the problem of finding efficient matrix multiplication algorithms as a reinforcement learning problem, modelling the environment as a single-player game, TensorGame. The game state after step *t* is described by a tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St, which is initially set to the target tensor we wish to decompose: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{0}={{\mathscr{T}}}_{n}S0=Tn. In each step *t* of the game, the player selects a triplet (**u**(*t*), **v**(*t*), **w**(*t*)), and the tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St is updated by subtracting the resulting rank-one tensor: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}\leftarrow {{\mathscr{S}}}_{t-1}-{{\bf{u}}}^{(t)}\otimes {{\bf{v}}}^{(t)}\otimes {{\bf{w}}}^{(t)}St←St−1−u(t)⊗v(t)⊗w(t). The goal of the player is to reach the zero tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}={\bf{0}}St=0 by applying the smallest number of moves. When the player reaches the zero tensor, the sequence of selected factors satisfies \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}={\sum }_{t=1}^{R}{{\bf{u}}}^{(t)}\otimes {{\bf{v}}}^{(t)}\otimes {{\bf{w}}}^{(t)}Tn=∑t=1Ru(t)⊗v(t)⊗w(t) (where *R* denotes the number of moves), which guarantees the correctness of the resulting matrix multiplication algorithm. To avoid playing unnecessarily long games, we limit the number of steps to a maximum value, *R*limit.

For every step taken, we provide a reward of −1 to encourage finding the shortest path to the zero tensor. If the game terminates with a non-zero tensor (after *R*limit steps), the agent receives an additional terminal reward equal to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 -\gamma ({{\mathscr{S}}}_{{R}_{\text{limit}}})−γ(SRlimit), where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \gamma ({{\mathscr{S}}}_{{R}_{\text{limit}}})γ(SRlimit) is an upper bound on the rank of the terminal tensor. Although this reward optimizes for rank (and hence for the complexity of the resulting algorithm), other reward schemes can be used to optimize other properties, such as practical runtime (see ‘Algorithm discovery results’). Besides, as our aim is to find exact matrix multiplication algorithms, we constrain {**u**(*t*), **v**(*t*), **w**(*t*)} to have entries in a user-specified discrete set of coefficients *F* (for example, *F* = {−2, −1, 0, 1, 2}). Such discretization is common practice to avoid issues with the finite precision of floating points{{cite key="CR15" label="15." text="15."}},{{cite key="CR18" doi="10.1134/S0965542513120129" label="18." text="Smirnov, 2013"}},{{cite key="CR20" doi="10.1016/j.jsc.2020.10.003" label="20." text="Heule et al., 2021"}}.

To play TensorGame, we propose AlphaTensor (Fig. 2), an agent based on AlphaZero{{cite key="CR1" doi="10.1126/science.aar6404" pmid="30523106" label="1." text="Silver, 2018"}}, which achieved *tabula rasa* superhuman performance in the classical board games of Go, chess and shogi, and on its extension to handle large action spaces Sampled AlphaZero{{cite key="CR21" label="21." text="21."}}. Similarly to AlphaZero, AlphaTensor uses a deep neural network to guide a Monte Carlo tree search (MCTS) planning procedure. The network takes as input a state (that is, a tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St to decompose), and outputs a policy and a value. The policy provides a distribution over potential actions. As the set of potential actions (**u**(*t*), **v**(*t*), **w**(*t*)) in each step is enormous, we rely on sampling actions rather than enumerating them{{cite key="CR21" label="21." text="21."}},{{cite key="CR22" label="22." text="22."}}. The value provides an estimate of the distribution *z* of returns (cumulative reward) starting from the current state \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St. With the above reward scheme, the distribution *z* models the agent’s belief about the rank of the tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St. To play a game, AlphaTensor starts from the target tensor (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn) and uses the MCTS planner at each step to choose the next action. Finished games are used as feedback to the network to improve the network parameters.Fig. 2Overview of AlphaTensor.The neural network (bottom box) takes as input a tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St, and outputs samples (**u**, **v**, **w**) from a distribution over potential next actions to play, and an estimate of the future returns (for example, of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 -{\rm{Rank}}\,({{\mathscr{S}}}_{t})−Rank(St)). The network is trained on two data sources: previously played games and synthetic demonstrations. The updated network is sent to the actors (top box), where it is used by the MCTS planner to generate new games.

Overcoming the challenges posed by TensorGame—namely, an enormous action space, and game states described by large 3D tensors representing an abstract mathematical operation—requires multiple advances. All these components, described briefly below,  substantially improve the overall performance over a plain AlphaZero agent (see Methods and Supplementary Information for details).

## Neural network architecture

We propose a transformer-based{{cite key="CR23" label="23." text="23."}} architecture that incorporates inductive biases for tensor inputs. We first project the *S* × *S* × *S* input tensor into three *S* × *S* grids of feature vectors by using linear layers applied to the three cyclic transpositions of the tensor. The main part of the model comprises a sequence of attention operations, each applied to a set of features belonging to a pair of grids (Extended Data Figs. 3 and 4). This generalizes axial attention{{cite key="CR24" label="24." text="24."}} to multiple grids, and is both more efficient and yields better results than naive self-attention. The proposed architecture, which disregards the order of rows and columns in the grids, is inspired by the invariance of the tensor rank to slice reordering. The final feature representation of the three matrices is passed both to the policy head (an autoregressive model) and the value head (a multilayer perceptron).

## Synthetic demonstrations

Although tensor decomposition is NP-hard, the inverse task of constructing the tensor from its rank-one factors is elementary. Hence, we generate a large dataset of tensor-factorization pairs (synthetic demonstrations) by first sampling factors \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\{({{\bf{u}}}^{(r)},{{\bf{v}}}^{(r)},{{\bf{w}}}^{(r)})\}}_{r=1}^{R}{(u(r),v(r),w(r))}r=1R at random, and then constructing the tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathscr{D}}={\sum }_{r=1}^{R}{{\bf{u}}}^{(r)}\otimes {{\bf{v}}}^{(r)}\otimes {{\bf{w}}}^{(r)}D=∑r=1Ru(r)⊗v(r)⊗w(r). We train the network on a mixture of supervised loss (that is, to imitate synthetic demonstrations) and standard reinforcement learning loss (that is, learning to decompose a target tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn) (Fig. 2). This mixed training strategy—training on the target tensor and random tensors— substantially outperforms each training strategy separately. This is despite randomly generated tensors having different properties from the target tensors.

## Change of basis

\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn (Fig. 1a) is the tensor representing the matrix multiplication bilinear operation in the canonical basis. The same bilinear operation can be expressed in other bases, resulting in other tensors. These different tensors are equivalent: they have the same rank, and decompositions obtained in a custom basis can be mapped to the canonical basis, hence obtaining a practical algorithm of the form in Algorithm 1. We leverage this observation by sampling a random change of basis at the beginning of every game, applying it to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn, and letting AlphaTensor play the game in that basis (Fig. 2). This crucial step injects diversity into the games played by the agent.

## Data augmentation

From every played game, we can extract additional tensor-factorization pairs for training the network. Specifically, as factorizations are order invariant (owing to summation), we build an additional tensor-factorization training pair by swapping a random action with the last action from each finished game.

## Algorithm discovery results

## Discovery of matrix multiplication algorithms

We train a single AlphaTensor agent to find matrix multiplication algorithms for matrix sizes *n* × *m* with *m* × *p*, where *n*, *m*, *p* ≤ 5. At the beginning of each game, we sample uniformly a triplet (*n*, *m*, *p*) and train AlphaTensor to decompose the  tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n,m,p}Tn,m,p. Although we consider tensors of fixed size (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n,m,p}Tn,m,p has size *n**m* × *m**p* × *p**n*), the discovered algorithms can be applied recursively to multiply matrices of arbitrary size. We use AlphaTensor to find matrix multiplication algorithms over different arithmetics—namely, modular arithmetic (that is, multiplying matrices in the quotient ring \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathbb{Z}}}_{2}Z2), and standard arithmetic (that is, multiplying matrices in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbb{R}}R).

Figure 3 (left) shows the complexity (that is, rank) of the algorithms discovered by AlphaTensor. AlphaTensor re-discovers the best algorithms known for multiplying matrices (for example, Strassen’s{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}} and Laderman’s{{cite key="CR15" label="15." text="15."}} algorithms). More importantly, AlphaTensor improves over the best algorithms known for several matrix sizes. In particular, AlphaTensor finds an algorithm for multiplying 4 × 4 matrices using 47 multiplications in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathbb{Z}}}_{2}Z2, thereby outperforming Strassen’s two-level algorithm{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}}, which involves 72 = 49 multiplications. By applying this algorithm recursively, one obtains a practical matrix multiplication algorithm in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathbb{Z}}}_{2}Z2 with complexity \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{O}}({N}^{2.778})O(N2.778). Moreover, AlphaTensor discovers efficient algorithms for multiplying matrices in standard arithmetic; for example, AlphaTensor finds a rank-76 decomposition of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{4,5,5}T4,5,5, improving over the previous state-of-the-art complexity of 80 multiplications. See Extended Data Figs. 1 and 2 for examples.Fig. 3Comparison between the complexity of previously known matrix multiplication algorithms and the ones discovered by AlphaTensor.Left: column (*n*, *m*, *p*) refers to the problem of multiplying *n* × *m* with *m* × *p* matrices. The complexity is measured by the number of scalar multiplications (or equivalently, the number of terms in the decomposition of the tensor). ‘Best rank known’ refers to the best known upper bound on the tensor rank (before this paper), whereas ‘AlphaTensor rank’ reports the rank upper bounds obtained with our method, in modular arithmetic (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathbb{Z}}}_{2}Z2) and standard arithmetic. In all cases, AlphaTensor discovers algorithms that match or improve over known state of the art (improvements are shown in red). See Extended Data Figs. 1 and 2 for examples of algorithms found with AlphaTensor. Right: results (for arithmetic in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbb{R}}R) of applying AlphaTensor-discovered algorithms on larger tensors. Each red dot represents a tensor size, with a subset of them labelled. See Extended Data Table 1 for the results in table form. State-of-the-art results are obtained from the list in ref. {{cite key="CR64" label="64." text="64."}}.

AlphaTensor generates a large database of matrix multiplication algorithms—up to thousands of algorithms for each size. We exploit this rich space of algorithms by combining them recursively, with the aim of decomposing larger matrix multiplication tensors. We refer to refs. {{cite key="CR25" doi="10.1016/j.tcs.2010.12.012" label="25." text="Drevet et al., 2011"}},{{cite key="CR26" label="26." text="26."}} and Appendix H in Supplementary Information for more details. Using this approach, we improve over the state-of-the-art results for more than 70 matrix multiplication tensors (with *n*, *m*, *p* ≤ 12). See Fig. 3 (right) and Extended Data Table 1 for the results.

A crucial aspect of AlphaTensor is its ability to learn to transfer knowledge between targets (despite providing no prior knowledge on their relationship). By training one agent to decompose various tensors, AlphaTensor shares learned strategies among these, thereby improving the overall performance (see Supplementary Information for analysis). Finally, it is noted that AlphaTensor scales beyond current computational approaches for decomposing tensors. For example, to our knowledge, no previous approach was able to handle \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{4}T4, which has an action space 1010 times larger than \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{3}T3. Our agent goes beyond this limit, discovering decompositions matching or surpassing state-of-the-art for large tensors such as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{5}T5.

## Analysing the symmetries of matrix multiplication algorithms

From a mathematical standpoint, the diverse algorithms discovered by AlphaTensor show that the space is richer than previously known. For example, while the only known rank-49 factorization decomposing \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{4}={{\mathscr{T}}}_{2}\otimes {{\mathscr{T}}}_{2}T4=T2⊗T2 before this paper conforms to the product structure (that is, it uses the factorization of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{2}T2 twice, which we refer to as Strassen-square{{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}}), AlphaTensor finds more than 14,000 non-equivalent factorizations (with standard arithmetic) that depart from this scheme, and have different properties (such as matrix ranks and sparsity—see Supplementary Information). By non-equivalent, we mean that it is not possible to obtain one from another by applying a symmetry transformation (such as permuting the factors). Such properties of matrix multiplication tensors are of great interest, as these tensors represent fundamental objects in algebraic complexity theory{{cite key="CR3" label="3." text="3."}},{{cite key="CR5" label="5." text="5."}},{{cite key="CR7" doi="10.1017/S0962492921000076" label="7." text="Lim, 2021"}}. The study of matrix multiplication symmetries can also provide insight into the asymptotic complexity of matrix multiplication{{cite key="CR5" label="5." text="5."}}. By exploring this rich space of algorithms, we believe that AlphaTensor will be useful for generating results and guiding mathematical research. See Supplementary Information for proofs and details on the symmetries of factorizations.

## Beyond standard matrix multiplication

Tensors can represent any bilinear operation, such as structured matrix multiplication, polynomial multiplication or more custom bilinear operations used in machine learning{{cite key="CR27" label="27." text="27."}},{{cite key="CR28" label="28." text="28."}}. We demonstrate here a use-case where AlphaTensor finds a state-of-the-art algorithm for multiplying an *n* x *n* skew-symmetric matrix  with a vector of length *n*. Figure 4a shows the obtained decompositions for small instance sizes *n*. We observe a pattern that we generalize to arbitrary *n*, and prove that this yields a general algorithm for the skew-symmetric matrix-vector product (Fig. 4b). This algorithm, which uses \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 (n-1)(n+2)/2 \sim \frac{1}{2}{n}^{2}(n−1)(n+2)/2~12n2 multiplications (where ∼ indicates asymptotic similarity), outperforms the previously known algorithms using  asymptotically *n*2 multiplications{{cite key="CR29" doi="10.1007/s10208-016-9332-x" label="29." text="Ye et al., 2018"}}, and is asymptotically optimal. See Supplementary Information for a proof, and for another use-case showing AlphaTensor’s ability to re-discover the Fourier basis (see also Extended Data Table 2). This shows that AlphaTensor can be applied to custom bilinear operations, and yield efficient algorithms leveraging the problem structure.Fig. 4Algorithm discovery beyond standard matrix multiplication.**a**, Decompositions found by AlphaTensor for the tensors of size \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{n(n-1)}{2}\times n\times nn(n−1)2×n×n (with *n* = 3, 4, 5, 6) representing the skew-symmetric matrix-vector multiplication. The red pixels denote 1, the blue pixels denote −1 and the white pixels denote 0. Extrapolation to *n* = 10 is shown in the rightmost figure. **b**, Skew-symmetric matrix-by-vector multiplication algorithm, obtained from the examples solved by AlphaTensor. The *w**i**j* and *q**i* terms in steps 3 and 5 correspond to the *m**r* terms in Algorithm 1. It is noted that steps 6–9 do not involve any multiplications.

## Rapid tailored algorithm discovery

We show a use-case where AlphaTensor finds practically efficient matrix multiplication algorithms, tailored to specific hardware, with zero prior hardware knowledge. To do so, we modify the reward of AlphaTensor: we provide an additional reward at the terminal state (after the agent found a correct algorithm) equal to the negative of the runtime of the algorithm when benchmarked on the target hardware. That is, we set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {r}_{t}^{{\prime} }={r}_{t}+\lambda {b}_{t}rt′=rt+λbt, where *r**t* is the reward scheme described in ‘DRL for algorithm discovery’, *b**t* is the benchmarking reward (non-zero only at the terminal state) and *λ* is a user-specified coefficient. Aside from the different reward, the exact same formulation of TensorGame is used.

We train AlphaTensor to search for efficient algorithms to multiply 4 × 4 block matrices, and focus on square matrix multiplication of size 8,192 (each block is hence of size 2,048) to define the benchmarking reward. AlphaTensor searches for the optimal way of combining the 16 square blocks of the input matrices on the considered hardware. We do not apply the 4 × 4 algorithm recursively, to leverage the efficient implementation of matrix multiplication on moderate-size matrices (2,048 × 2,048 in this case). We study two hardware devices commonly used in machine learning and scientific computing: an Nvidia V100 graphics processing unit (GPU) and a Google tensor processing unit (TPU) v2. The factorization obtained by AlphaTensor is transformed into JAX{{cite key="CR30" label="30." text="30."}} code, which is compiled (just in time) before benchmarking.

Figure 5a,b shows the efficiency of the AlphaTensor-discovered algorithms on the GPU and the TPU, respectively. AlphaTensor discovers algorithms that outperform the Strassen-square algorithm, which is a fast algorithm for large square matrices{{cite key="CR31" doi="10.1145/2858788.2688513" label="31." text="Benson et al., 2015"}},{{cite key="CR32" label="32." text="32."}}. Although the discovered algorithm has the same theoretical complexity as Strassen-square, it outperforms it in practice, as it is optimized for the considered hardware. Interestingly, AlphaTensor finds algorithms with a larger number of additions compared with Strassen-square (or equivalently, denser decompositions), but the discovered algorithms generate individual operations that can be efficiently fused by the specific XLA{{cite key="CR33" label="33." text="33."}} grouping procedure and thus are more tailored towards the compiler stack we use. The algorithms found by AlphaTensor also provide gains on matrix sizes larger than what they were optimized for. Finally, Fig. 5c shows the importance of tailoring to particular hardware, as algorithms optimized for one hardware do not perform as well on other hardware.Fig. 5Speed-ups of the AlphaTensor-discovered algorithm.**a**,**b**, Speed-ups (%) of the AlphaTensor-discovered algorithms tailored for a GPU (**a**) and a TPU (**b**), optimized for a matrix multiplication of size 8,192 × 8,192. Speed-ups are measured relative to standard (for example, cuBLAS for the GPU) matrix multiplication on the same hardware. Speed-ups are reported for various matrix sizes (despite optimizing the algorithm only on one matrix size). We also report the speed-up of the Strassen-square  algorithm. The median speed-up is reported over 200 runs. The standard deviation over runs is <0.4 percentage points (see Supplementary Information for more details). **c**, Speed-up of both algorithms (tailored to a GPU and a TPU) benchmarked on both devices.

## Discussion

Trained from scratch, AlphaTensor discovers matrix multiplication algorithms that are more efficient than existing human and computer-designed algorithms. Despite improving over known algorithms, we note that a limitation of AlphaTensor is the need to pre-define a set of potential factor entries *F*, which discretizes the search space but can possibly lead to missing out on efficient algorithms. An interesting direction for future research is to adapt AlphaTensor to search for *F*. One important strength of AlphaTensor is its flexibility to support complex stochastic and non-differentiable rewards (from the tensor rank to practical efficiency on specific hardware), in addition to finding algorithms for custom operations in a wide variety of spaces (such as finite fields). We believe this will spur applications of AlphaTensor towards designing algorithms that optimize metrics that we did not consider here, such as numerical stability or energy usage.

The discovery of matrix multiplication algorithms has far-reaching implications, as matrix multiplication sits at the core of many computational tasks, such as matrix inversion, computing the determinant and solving linear systems, to name a few{{cite key="CR7" doi="10.1017/S0962492921000076" label="7." text="Lim, 2021"}}. We also note that our methodology can be extended to tackle related primitive mathematical problems, such as computing other notions of rank (for example, border rank—see Supplementary Information), and NP-hard matrix factorization problems (for example, non-negative factorization). By tackling a core NP-hard computational problem in mathematics using DRL—the computation of tensor ranks—AlphaTensor demonstrates the viability of DRL in addressing difficult mathematical problems, and potentially assisting mathematicians in discoveries.

## Methods

## TensorGame

TensorGame is played as follows. The start position \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{0}S0 of the game corresponds to the tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathscr{T}}T representing the bilinear operation of interest, expressed in some basis. In each step *t* of the game, the player writes down three vectors (**u**(*t*), **v**(*t*), **w**(*t*)), which specify the rank-1 tensor **u**(*t*) ⊗ **v**(*t*) ⊗ **w**(*t*), and the state of the game is updated by subtracting the newly written down factor:2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}\leftarrow {{\mathscr{S}}}_{t-1}-{{\bf{u}}}^{(t)}\otimes {{\bf{v}}}^{(t)}\otimes {{\bf{w}}}^{(t)}.St←St−1−u(t)⊗v(t)⊗w(t).

The game ends when the state reaches the zero tensor, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{R}={\bf{0}}SR=0. This means that the factors written down throughout the game form a factorization of the start tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{0}S0, that is, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{0}={\sum }_{t=1}^{R}{{\bf{u}}}^{(t)}\otimes {{\bf{v}}}^{(t)}\otimes {{\bf{w}}}^{(t)}S0=∑t=1Ru(t)⊗v(t)⊗w(t). This factorization is then scored. For example, when optimizing for asymptotic time complexity the score is −*R*, and when optimizing for practical runtime the algorithm corresponding to the factorization \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\{({{\bf{u}}}^{(t)},{{\bf{v}}}^{(t)},{{\bf{w}}}^{(t)})\}}_{t=1}^{R}{(u(t),v(t),w(t))}t=1R is constructed (see Algorithm 1) and then benchmarked on the fly (see Supplementary Information).

In practice, we also impose a limit *R*limit on the maximum number of moves in the game, so that a weak player is not stuck in unnecessarily (or even infinitely) long games. When a game ends  because it has run out of moves, a penalty score is given so that it is never advantageous to deliberately exhaust the move limit. For example, when optimizing for asymptotic time complexity, this penalty is derived from an upper bound on the tensor rank of the final residual tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{{R}_{\text{limit}}}SRlimit. This upper bound on the tensor rank is obtained by summing the matrix ranks of the slices of the tensor.

## TensorGame over rings

We say that the decomposition of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn in equation (1) is in a ring \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{E}}E (defining the arithmetic operations) if each of the factors **u**(*t*), **v**(*t*) and **w**(*t*) has entries belonging to the set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{E}}E, and additions and multiplications are interpreted according to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{E}}E. The tensor rank depends, in general, on the ring. At each step of TensorGame, the additions and multiplications in equation (2) are interpreted in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{E}}E. For example, when working in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathbb{Z}}}_{2}Z2, (in this case, the factors **u**(*t*), **v**(*t*) and **w**(*t*) live in *F* = {0, 1}), a modulo 2 operation is applied after each state update (equation (2)).

We note that integer-valued decompositions **u**(*t*), **v**(*t*) and **w**(*t*) lead to decompositions in arbitrary rings \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{E}}E. Hence, provided *F* only contains integers, algorithms we find in standard arithmetic apply more generally to any ring.

## AlphaTensor

AlphaTensor builds on AlphaZero{{cite key="CR1" doi="10.1126/science.aar6404" pmid="30523106" label="1." text="Silver, 2018"}} and its extension Sampled AlphaZero{{cite key="CR21" label="21." text="21."}}, combining a deep neural network with a sample-based MCTS search algorithm.

The deep neural network, *f**θ*(*s*) = (*π*, *z*) parameterized by *θ*, takes as input the current state *s* of the game and outputs a probability distribution *π*(⋅∣*s*) over actions and *z*(⋅∣*s*) over returns (sum of future rewards) *G*. The parameters *θ* of the deep neural network are trained by reinforcement learning from self-play games and synthetic demonstrations. Self-play games are played by actors, running a sample-based MCTS search at every state *s**t* encountered in the game. The MCTS search returns an improved probability distribution over moves from which an action *a**t* is selected and applied to the environment. The sub-tree under *a**t* is reused for the subsequent search at *s**t*+1. At the end of the game, a return *G* is obtained and the trajectory is sent to the learner to update the neural network parameters *θ*. The distribution over returns *z*(⋅∣*s**t*) is learned through distributional reinforcement learning using the quantile regression distributional loss{{cite key="CR34" label="34." text="34."}}, and the network policy *π*(⋅∣*s**t*) is updated using a Kullback–Leibler divergence loss, to maximize its similarity to the search policy for self-play games or to the next action for synthetic demonstrations. We use the Adam optimizer{{cite key="CR35" label="35." text="35."}} with decoupled weight decay{{cite key="CR36" label="36." text="36."}} to optimize the parameters *θ* of the neural network.

## Sample-based MCTS search

The sample-based MCTS search is very similar to the one described in Sampled AlphaZero. Specifically, the search consists of a series of simulated trajectories of TensorGame that are aggregated in a tree. The search tree therefore consists of nodes representing states and edges representing actions. Each state-action pair (*s*, *a*) stores a set of statistics \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 N(s,a),Q(s,a),\hat{\pi }(s,a)N(s,a),Q(s,a),πˆ(s,a), where *N*(*s*, *a*) is the visit count, *Q*(*s*, *a*) is the action value and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \hat{\pi }(s,a)πˆ(s,a) is the empirical policy probability. Each simulation traverses the tree from the root state *s*0 until a leaf state *s*L is reached by recursively selecting in each state *s* an action *a* that has not been frequently explored, has high empirical policy probability and high value. Concretely, actions within the tree are selected by maximizing over the probabilistic upper confidence tree bound{{cite key="CR21" label="21." text="21."}},{{cite key="CR37" doi="10.1038/nature16961" pmid="26819042" label="37." text="Silver, 2016"}}\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathop{{\rm{argmax}}}\limits_{a}Q(s,a)+c(s)\cdot \hat{\pi }(s,a)\frac{\sqrt{{\sum }_{b}N(s,b)}}{1+N(s,a)},argmaxaQ(s,a)+c(s)⋅πˆ(s,a)∑bN(s,b)1+N(s,a),where *c*(*s*) is an exploration factor controlling the influence of the empirical policy \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \hat{\pi }(s,a)πˆ(s,a) relative to the values *Q*(*s*, *a*) as nodes are visited more often. In addition, a transposition table is used to recombine different action sequences if they reach the exact same tensor. This can happen particularly often in TensorGame as actions are commutative. Finally, when a leaf state *s*L is reached, it is evaluated by the neural network, which returns *K* actions {*a**i*} sampled from *π*(*a*∣*s*L), alongside the empirical distribution \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \hat{\pi }(a| {s}_{{\rm{L}}})=\frac{1}{K}{\sum }_{i}{\delta }_{a,{a}_{i}}πˆ(a∣sL)=1K∑iδa,ai and a value *v*(*s*L) constructed from *z*(⋅∣*s*L). Differently from AlphaZero and Sampled AlphaZero, we chose *v* not to be the mean of the distribution of returns *z*(⋅∣*s**L*) as is usual in most reinforcement learning agents, but instead to be a risk-seeking value, leveraging the facts that TensorGame is a deterministic environment and that we are primarily interested in finding the best trajectory possible. The visit counts and values on the simulated trajectory are then updated in a backward pass as in Sampled AlphaZero.

## Policy improvement

After simulating *N*(*s*) trajectories from state *s* using MCTS, the normalized visit counts of the actions at the root of the search tree *N*(*s*, *a*)/*N*(*s*) form a sample-based improved policy. Differently from AlphaZero and Sampled AlphaZero, we use an adaptive temperature scheme to smooth the normalized visit counts distribution as some states can accumulate an order of magnitude more visits than others because of sub-tree reuse and transposition table. Concretely, we define the improved policy as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{I}}\hat{\pi }(s,a)={N}^{1/\tau (s)}(s,a)/{\sum }_{b}{N}^{1/\tau (s)}(s,b)Iπˆ(s,a)=N1/τ(s)(s,a)/∑bN1/τ(s)(s,b) where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \tau (s)=\log N(s)/\log \bar{N}\,{\rm{if}}\,N > \bar{N}τ(s)=logN(s)/logN¯ifN>N¯ and 1 otherwise, with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \bar{N}N¯ being a hyperparameter. For training, we use \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{I}}\hat{\pi }Iπˆ directly as a target for the network policy *π*. For acting, we additionally discard all actions that have a value lower than the value of the most visited action, and sample proportionally to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{I}}\hat{\pi }Iπˆ among those remaining high-value actions.

## Learning one agent for multiple target tensors

We train a single agent to decompose the different tensors \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n,m,p}Tn,m,p in a given arithmetic (standard or modular). As the network works with fixed-size inputs, we pad all tensors (with zeros) to the size of the largest tensor we consider (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{5}T5, of size 25 × 25 × 25). At the beginning of each game, we sample uniformly at random a target \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n,m,p}Tn,m,p, and play TensorGame. Training a single agent on different targets leads to better results thanks to the transfer between targets. All our results reported in Fig. 3 are obtained using multiple runs of this multi-target setting. We also train a single agent to decompose tensors in both arithmetics. Owing to learned transfer between the two arithmetics, this agent discovers a different distribution of algorithms (of the same ranks) in standard arithmetic than the agent trained on standard arithmetic only, thereby increasing the overall diversity of discovered algorithms.

## Synthetic demonstrations

The synthetic demonstrations buffer contains tensor-factorization pairs, where the factorizations \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\{({{\bf{u}}}^{(r)},{{\bf{v}}}^{(r)},{{\bf{w}}}^{(r)})\}}_{r=1}^{R}{(u(r),v(r),w(r))}r=1R are first generated at random, after which the tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathscr{D}}={\sum }_{r=1}^{R}{{\bf{u}}}^{(r)}\otimes {{\bf{v}}}^{(r)}\otimes {{\bf{w}}}^{(r)}D=∑r=1Ru(r)⊗v(r)⊗w(r) is formed. We create a dataset containing 5 million such tensor-factorization pairs. Each element in the factors is sampled independently and identically distributed (i.i.d.) from a given categorical distribution over *F* (all possible values that can be taken). We discarded instances whose decompositions were clearly suboptimal (contained a factor with **u** = **0**, **v** = **0**, or **w** = **0**).

In addition to these synthetic demonstrations, we further add to the demonstration buffer previous games that have achieved large scores to reinforce the good moves made by the agent in these games.

## Change of basis

The rank of a bilinear operation does not depend on the basis in which the tensor representing it is expressed, and for any invertible matrices **A**, **B** and **C** we have \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\rm{Rank}}\,({\mathscr{T}})={\rm{Rank}}\,({{\mathscr{T}}}^{({\bf{A}},{\bf{B}},{\bf{C}})})Rank(T)=Rank(T(A,B,C)), where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}^{({\bf{A}},{\bf{B}},{\bf{C}})}T(A,B,C) is the tensor after change of basis given by3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{ijk}^{({\bf{A}},{\bf{B}},{\bf{C}})}=\mathop{\sum }\limits_{a=1}^{S}\mathop{\sum }\limits_{b=1}^{S}\mathop{\sum }\limits_{c=1}^{S}{{\bf{A}}}_{ia}{{\bf{B}}}_{jb}{{\bf{C}}}_{kc}{{\mathscr{T}}}_{abc}.Tijk(A,B,C)=∑a=1S∑b=1S∑c=1SAiaBjbCkcTabc.Hence, exhibiting a rank-*R* decomposition of the matrix multiplication tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn expressed in any basis proves that the product of two *n* × *n* matrices can be computed using *R* scalar multiplications. Moreover, it is straightforward to convert such a rank-*R* decomposition into a rank-*R* decomposition in the canonical basis, thus yielding a practical algorithm of the form shown in Algorithm 1. We leverage this observation by expressing the matrix multiplication tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{n}Tn in a large number of randomly generated bases (typically 100,000) in addition to the canonical basis, and letting AlphaTensor play games in all bases in parallel.

This approach has three appealing properties: (1) it provides a natural exploration mechanism as playing games in different bases automatically injects diversity into the games played by the agent; (2) it exploits properties of the problem as the agent need not succeed in all bases—it is sufficient to find a low-rank decomposition in any of the bases; (3) it enlarges coverage of the algorithm space because a decomposition with entries in a finite set *F* = {−2, −1, 0, 1, 2} found in a different basis need not have entries in the same set when converted back into the canonical basis.

In full generality, a basis change for a 3D tensor of size *S* × *S* × *S* is specified by three invertible *S* × *S* matrices **A**, **B** and **C**. However, in our procedure, we sample bases at random and impose two restrictions: (1) **A** = **B** = **C**, as this performed better in early experiments, and (2) unimodularity (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \det {\bf{A}}\in \{-1,+1\}detA∈{−1,+1}), which ensures that after converting an integral factorization into the canonical basis it still contains integer entries only (this is for representational convenience and numerical stability of the resulting algorithm). See Supplementary Information for the exact algorithm.

## Signed permutations

In addition to playing (and training on) games in different bases, we also utilize a data augmentation mechanism whenever the neural network is queried in a new MCTS node. At acting time, when the network is queried, we transform the input tensor by applying a change of basis—where the change of basis matrix is set to a random signed permutation. We then query the network on this transformed input tensor, and finally invert the transformation in the network’s policy predictions. Although this data augmentation procedure can be applied with any generic change of basis matrix (that is, it is not restricted to signed permutation matrices), we use signed permutations mainly for computational efficiency. At training time, whenever the neural network is trained on an (input, policy targets, value target) triplet (Fig. 2), we apply a randomly chosen signed permutation to both the input and the policy targets, and train the network on this transformed triplet. In practice, we sample 100 signed permutations at the beginning of an experiment, and use them thereafter.

## Action canonicalization

For any *λ*1, *λ*2, *λ*3 ∈ {−1, +1} such that *λ*1*λ*2*λ*3 = 1, the actions (*λ*1**u**, *λ*2**v**, *λ*3**w**) and (**u**, **v**, **w**) are equivalent because they lead to the same rank-one tensor (*λ*1**u**) ⊗ (*λ*2**v**) ⊗ (*λ*3**w**) = **u** ⊗ **v** ⊗ **w**. To prevent the network from wasting capacity on predicting multiple equivalent actions, during training we always present targets (**u**, **v**, **w**) for the policy head in a canonical form, defined as having the first non-zero element of **u** and the first non-zero element of **v** strictly positive. This is well defined because **u** or **v** cannot be all zeros (if they are to be part of a minimal rank decomposition), and for any (**u**, **v**, **w**) there are unique *λ*1, *λ*2, *λ*3 ∈ {−1, +1} (with *λ*1*λ*2*λ*3 = 1) that transform it into canonical form. In case the network predicts multiple equivalent actions anyway, we merge them together (summing their empirical policy probabilities) before inserting them into the MCTS tree.

## Training regime

We train AlphaTensor on a TPU v3, with a total batch size of 2,048. We use 64 TPU cores, and train for 600,000 iterations. On the actor side, the games are played on standalone TPU v4, and we use 1,600 actors. In practice, the procedure  takes a week to converge.

## Neural network

The architecture is composed of a torso, followed by a policy head that predicts a distribution over actions, and a value head that predicts a distribution of the returns from the current state (see Extended Data Fig. 3).

## Input

The input to the network contains all the relevant information of the current state and is composed of a list of tensors and a list of scalars. The most important piece of information is the current 3D tensor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{S}}}_{t}St of size *S* × *S* × *S*. (For simplicity, in the description here we assume that all the three dimensions of the tensor are equal in size. The generalization to different sizes is straightforward.) In addition, the model is given access to the last *h* actions (*h* being a hyperparameter usually set to 7), represented as *h* rank-1 tensors that are concatenated to the input. The list of scalars includes the time index *t* of the current action (where 0 ≤ *t* < *R*limit).

## Torso

The torso of the network is in charge of mapping both scalars and tensors from the input to a representation that is useful to both policy and value heads. Its architecture is based on a modification of transformers{{cite key="CR23" label="23." text="23."}}, and its main signature is that it operates over three *S* × *S* grids projected from the *S* × *S* × *S* input tensors. Each grid represents two out of the three modes of the tensor. Defining the modes of the tensor as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{U}},{\mathcal{V}},{\mathcal{W}}U,V,W, the rows and columns of the first grid are associated to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{U}}U and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{V}}V, respectively, the rows and columns of the second grid are associated to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{W}}W and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{U}}U, and the rows and columns of the third grid are associated to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{V}}V and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{W}}W. Each element of each grid is a feature vector, and its initial value is given by the elements of the input tensors along the grid’s missing mode. These feature vectors are enriched by concatenating an *S* × *S* × 1 linear projection from the scalars. This is followed by a linear layer projecting these feature vectors into a 512-dimensional space.

The rest of the torso is a sequence of attention-based blocks with the objective of propagating information between the three grids. Each of those blocks has three stages, one for every pair of grids. In each stage, the grids involved are concatenated, and axial attention{{cite key="CR24" label="24." text="24."}} is performed over the columns. It is noted that in each stage we perform in parallel *S* self-attention operations of 2*S* elements in each. The representation sent to the policy head corresponds to the 3*S*2512-dimensional feature vectors produced by the last layer of the torso. A detailed description of the structure of the torso is specified in Extended Data Fig. 4 (top) and Appendix A.1.1 in Supplementary Information.

## Policy head

The policy head uses the transformer architecture{{cite key="CR23" label="23." text="23."}} to model an autoregressive policy. Factors are decomposed into *k* tokens of dimensionality *d* such that *k* × *d* = 3*S*. The transformer conditions on the tokens already generated and cross-attends to the features produced by the torso. At training time, we use teacher-forcing, that is, the ground truth actions are decomposed into tokens and taken as inputs into the causal transformer in such a way that the prediction of a token depends only on the previous tokens. At inference time, *K* actions are sampled from the head. The feature representation before the last linear layer of the initial step (that is, the only step that is not conditioned on the ground truth) is used as an input to the value head, described below. Details of the architecture are presented in Extended Data Fig. 4 (centre) and Appendix A.1.2 in Supplementary Information.

## Value head

The value head is composed of a four-layer multilayer perceptron whose last layer produces *q* outputs corresponding to the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{1}{2q},\frac{3}{2q},\ldots \frac{2q-1}{2q}12q,32q,…2q−12q quantiles. In this way, the value head predicts the distribution of returns from this state in the form of values predicted for the aforementioned quantiles{{cite key="CR34" label="34." text="34."}}. At inference time, we encourage the agent to be risk-seeking by using the average of the predicted values for quantiles over 75%. A detailed description of the value head is presented in Extended Data Fig. 4 (bottom) and Appendix A.1.3 in Supplementary Information.

## Related work

The quest for efficient matrix multiplication algorithms started with Strassen’s breakthrough in ref. {{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen, 1969"}}, which showed that one can multiply 2 × 2 matrices using 7 scalar multiplications, leading to an algorithm of complexity \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{O}}({n}^{2.81})O(n2.81). This led to the development of a very active field of mathematics attracting worldwide interest, which studies the asymptotic complexity of matrix multiplication (see refs. {{cite key="CR3" label="3." text="3."}}–{{cite key="CR6" label="6." text="6."}}). So far, the best known complexity for matrix multiplication is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{O}}({n}^{2.37286})O(n2.37286) (ref. {{cite key="CR12" label="12." text="12."}}), which improves over ref. {{cite key="CR11" label="11." text="11."}}, and builds on top of fundamental results in the field{{cite key="CR8" doi="10.1137/0210032" label="8." text="Schönhage, 1981"}}–{{cite key="CR10" label="10." text="10."}}. However, this does not yield practical algorithms, as such approaches become advantageous only for astronomical matrix sizes. Hence, a significant body of work aims at exhibiting explicit factorizations of matrix multiplication tensors, as these factorizations provide practical algorithms. After Strassen’s breakthrough showing that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \text{rank}\,({{\mathscr{T}}}_{2})\le 7rank(T2)≤7, efficient algorithms for larger matrix sizes were found{{cite key="CR15" label="15." text="15."}},{{cite key="CR16" doi="10.1137/0120004" label="16." text="Hopcroft et al., 1971"}},{{cite key="CR18" doi="10.1134/S0965542513120129" label="18." text="Smirnov, 2013"}},{{cite key="CR26" label="26." text="26."}},{{cite key="CR38" label="38." text="38."}}. Most notably, Laderman showed in ref. {{cite key="CR15" label="15." text="15."}} that 3 × 3 matrix multiplications can be performed with 23 scalar multiplications. In addition to providing individual low-rank factorizations, an important research direction aims at understanding the space of matrix multiplication algorithms—as opposed to exhibiting individual low-rank factorizations—by studying the symmetry groups and diversity of factorizations (see ref. {{cite key="CR5" label="5." text="5."}} and references therein). For example, the symmetries of 2 × 2 matrix multiplication were studied in refs. {{cite key="CR39" doi="10.1016/0304-3975(78)90045-2" label="39." text="de Groote, 1978"}}–{{cite key="CR42" label="42." text="42."}}, where Strassen’s algorithm was shown to be essentially unique. The case of 3 × 3 was studied in ref. {{cite key="CR43" doi="10.1016/j.jpaa.2018.10.014" label="43." text="Ballard et al., 2019"}}, whereas a symmetric factorization for all *n* is provided in ref. {{cite key="CR44" label="44." text="44."}}.

On the computational front, continuous optimization has been the main workhorse for decomposing tensors{{cite key="CR17" label="17." text="17."}},{{cite key="CR45" doi="10.1137/07070111X" label="45." text="Kolda et al., 2009"}},{{cite key="CR46" doi="10.1016/j.jsc.2012.05.012" label="46." text="Bernardi et al., 2013"}}, and in particular matrix multiplication tensors. Such continuous optimization procedures (for example, alternating least squares), however, yield approximate solutions, which correspond to inexact matrix multiplication algorithms with floating point operations. To circumvent this issue, regularization procedures have been proposed, such as ref. {{cite key="CR18" doi="10.1134/S0965542513120129" label="18." text="Smirnov, 2013"}}, to extract exact decompositions. Unfortunately, such approaches often require  substantial human intervention and expertise to decompose large tensors. A different line of attack was explored in refs. {{cite key="CR47" label="47." text="Elser, 2016"}},{{cite key="CR48" label="48." text="48."}}, based on learning the continuous weights of a two-layer network that mimics the structure of the matrix multiplication operation. This method, which is trained through supervised learning of matrix multiplication examples, finds approximate solutions to 2 × 2 and 3 × 3 matrix multiplications. In ref. {{cite key="CR48" label="48." text="48."}}, a quantization procedure is further used to obtain an exact decomposition for 2 × 2. Unlike continuous optimization-based approaches, AlphaTensor directly produces algorithms from the desired set of valid algorithms, and is flexible in that it allows us to optimize a wide range of (even non-differentiable) objectives. This unlocks tackling broader settings (for example, optimization in finite fields, optimization of runtime), as well as larger problems (for example, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{4}T4 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathscr{T}}}_{5}T5) than those previously considered. Different from continuous optimization, a boolean satisfiability (SAT) based  formulation of the problem of decomposing 3 × 3 matrix multiplication was recently proposed in ref. {{cite key="CR20" doi="10.1016/j.jsc.2020.10.003" label="20." text="Heule et al., 2021"}}, which adds thousands of new decompositions of rank 23 to the list of known 3 × 3 factorizations. The approach relies on a state-of-the-art SAT solving procedure, where several assumptions and simplifications are made on the factorizations to reduce the search space. As is, this approach is, however, unlikely to scale to larger tensors, as the search space grows very quickly with the size.

On the practical implementation front, ref. {{cite key="CR31" doi="10.1145/2858788.2688513" label="31." text="Benson et al., 2015"}} proposed several ideas to speed up implementation of fast matrix multiplication algorithms on central processing units (CPUs). Different fast algorithms are then compared and benchmarked, and the potential speed-up of such algorithms is shown against standard multiplication. Other works focused on getting the maximal performance out of a particular fast matrix multiplication algorithm (Strassen’s algorithm with one or two levels of recursion) on a CPU{{cite key="CR32" label="32." text="32."}} or a GPU{{cite key="CR49" doi="10.1145/3372419" label="49." text="Huang et al., 2020"}}. These works show that, despite popular belief, such algorithms are of practical value. We see writing a custom low-level implementation of a given algorithm to be distinct from the focus of this paper—developing new efficient algorithms—and we believe that the algorithms we discovered can further benefit from a more efficient implementation by experts.

Beyond matrix multiplication and bilinear operations, a growing amount of research studies the use of optimization and machine learning to improve the efficiency of computational operations. There are three levels of abstractions at which this can be done: (1) in the hardware design, for example, chip floor planning{{cite key="CR50" doi="10.1038/s41586-021-03544-w" pmid="34108699" label="50." text="Mirhoseini, 2021"}}, (2) at the hardware–software interface, for example, program super-optimization of a reference implementation for specific hardware{{cite key="CR51" label="51." text="51."}}, and (3) on the algorithmic level, for example, program induction{{cite key="CR52" label="52." text="52."}}, algorithm selection{{cite key="CR53" label="53." text="53."}} or meta-learning{{cite key="CR54" label="54." text="54."}}. Our work focuses on the algorithmic level of abstraction, although AlphaTensor is also flexible to discover efficient algorithms for specific hardware. Different from previous works, we focus on discovering matrix multiplication algorithms that are provably correct, without requiring initial reference implementations. We conclude by relating our work broadly to existing reinforcement learning methods for scientific discovery. Within mathematics, reinforcement learning was applied, for example, to theorem proving{{cite key="CR55" label="55." text="55."}}–{{cite key="CR58" label="58." text="58."}}, and to finding counterexamples refuting conjectures in combinatorics and graph theory{{cite key="CR59" label="59." text="59."}}. Reinforcement learning was further shown to be useful in many areas in science, such as molecular design{{cite key="CR60" doi="10.1126/sciadv.aap7885" pmid="30050984" label="60." text="60."}},{{cite key="CR61" doi="10.1038/s41598-019-47148-x" pmid="31341196" label="61." text="Zhou et al., 2019"}} and synthesis{{cite key="CR62" doi="10.1038/nature25978" pmid="29595767" label="62." text="Segler et al., 2018"}} and optimizing quantum dynamics{{cite key="CR63" doi="10.1038/s41534-019-0241-0" label="63." text="Dalgaard et al., 2020"}}.

## Online content

Any methods, additional references, Nature Research reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at 10.1038/s41586-022-05172-4.

## Supplementary information

Supplementary Information

## Bibliography

- {{cite key="CR1" doi="10.1126/science.aar6404" pmid="30523106" label="1." text="Silver et al., 2018"}} Silver (2018). A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play Science
- {{cite key="CR2" doi="10.1007/BF02165411" label="2." text="Strassen et al., 1969"}} Strassen (1969). Gaussian elimination is not optimal Numer. Math.
- {{cite key="CR3" label="3." text="3."}}  ().
- {{cite key="CR4" label="4." text="4."}}  ().
- {{cite key="CR5" label="5." text="5."}}  ().
- {{cite key="CR6" label="6." text="6."}}  ().
- {{cite key="CR7" doi="10.1017/S0962492921000076" label="7." text="Lim et al., 2021"}} Lim (2021). Tensors in computations Acta Numer.
- {{cite key="CR8" doi="10.1137/0210032" label="8." text="Schönhage et al., 1981"}} Schönhage (1981). Partial and total matrix multiplication SIAM J. Comput.
- {{cite key="CR9" label="9." text="9."}}  ().
- {{cite key="CR10" label="10." text="10."}}  ().
- {{cite key="CR11" label="11." text="11."}}  ().
- {{cite key="CR12" label="12." text="12."}}  ().
- {{cite key="CR13" label="13." text="13."}}  ().
- {{cite key="CR14" doi="10.1145/2512329" label="14." text="Hillar et al., 2013"}} Hillar, Lim (2013). Most tensor problems are NP-hard J. ACM
- {{cite key="CR15" label="15." text="15."}}  ().
- {{cite key="CR16" doi="10.1137/0120004" label="16." text="Hopcroft et al., 1971"}} Hopcroft, Kerr (1971). On minimizing the number of multiplications necessary for matrix multiplication SIAM J. Appl. Math.
- {{cite key="CR17" label="17." text="17."}}  ().
- {{cite key="CR18" doi="10.1134/S0965542513120129" label="18." text="Smirnov et al., 2013"}} Smirnov (2013). The bilinear complexity and practical algorithms for matrix multiplication Comput. Math. Math. Phys.
- {{cite key="CR19" label="19." text="19."}}  ().
- {{cite key="CR20" doi="10.1016/j.jsc.2020.10.003" label="20." text="Heule et al., 2021"}} Heule, Kauers, Seidl (2021). New ways to multiply 3 × 3-matrices J. Symb. Comput.
- {{cite key="CR21" label="21." text="21."}}  ().
- {{cite key="CR22" label="22." text="22."}}  ().
- {{cite key="CR23" label="23." text="23."}}  ().
- {{cite key="CR24" label="24." text="24."}}  ().
- {{cite key="CR25" doi="10.1016/j.tcs.2010.12.012" label="25." text="Drevet et al., 2011"}} Drevet, Islam, Schost (2011). Optimization techniques for small matrix multiplication Theor. Comput. Sci.
- {{cite key="CR26" label="26." text="26."}}  ().
- {{cite key="CR27" label="27." text="27."}}  ().
- {{cite key="CR28" label="28." text="28."}}  ().
- {{cite key="CR29" doi="10.1007/s10208-016-9332-x" label="29." text="Ye et al., 2018"}} Ye, Lim (2018). Fast structured matrix computations: tensor rank and Cohn–Umans method Found. Comput. Math.
- {{cite key="CR30" label="30." text="30."}}  ().
- {{cite key="CR31" doi="10.1145/2858788.2688513" label="31." text="Benson et al., 2015"}} Benson, Ballard (2015). A framework for practical parallel fast matrix multiplication ACM SIGPLAN Not.
- {{cite key="CR32" label="32." text="32."}}  ().
- {{cite key="CR33" label="33." text="33."}}  ().
- {{cite key="CR34" label="34." text="34."}}  ().
- {{cite key="CR35" label="35." text="35."}}  ().
- {{cite key="CR36" label="36." text="36."}}  ().
- {{cite key="CR37" doi="10.1038/nature16961" pmid="26819042" label="37." text="Silver et al., 2016"}} Silver (2016). Mastering the game of Go with deep neural networks and tree search Nature
- {{cite key="CR38" label="38." text="38."}}  ().
- {{cite key="CR39" doi="10.1016/0304-3975(78)90045-2" label="39." text="de et al., 1978"}} de Groote (1978). On varieties of optimal algorithms for the computation of bilinear mappings II. optimal algorithms for 2 × 2-matrix multiplication Theor. Comput. Sci.
- {{cite key="CR40" label="40." text="40."}}  ().
- {{cite key="CR41" doi="10.1080/10586458.2017.1403981" label="41." text="Chiantini et al., 2019"}} Chiantini, Ikenmeyer, Landsberg et al. (2019). The geometry of rank decompositions of matrix multiplication I: 2 × 2 matrices Exp. Math.
- {{cite key="CR42" label="42." text="42."}}  ().
- {{cite key="CR43" doi="10.1016/j.jpaa.2018.10.014" label="43." text="Ballard et al., 2019"}} Ballard, Ikenmeyer, Landsberg et al. (2019). The geometry of rank decompositions of matrix multiplication II: 3 × 3 matrices J. Pure Appl. Algebra
- {{cite key="CR44" label="44." text="44."}}  ().
- {{cite key="CR45" doi="10.1137/07070111X" label="45." text="Kolda et al., 2009"}} Kolda, Bader (2009). Tensor decompositions and applications SIAM Rev.
- {{cite key="CR46" doi="10.1016/j.jsc.2012.05.012" label="46." text="Bernardi et al., 2013"}} Bernardi, Brachat, Comon et al. (2013). General tensor decomposition, moment matrices and applications J. Symb. Comput.
- {{cite key="CR47" label="47." text="Elser et al., 2016"}} Elser (2016). A network that learns Strassen multiplication J. Mach. Learn. Res.
- {{cite key="CR48" label="48." text="48."}}  ().
- {{cite key="CR49" doi="10.1145/3372419" label="49." text="Huang et al., 2020"}} Huang, Yu, Geijn (2020). Strassen’s algorithm reloaded on GPUs ACM Trans. Math. Softw.
- {{cite key="CR50" doi="10.1038/s41586-021-03544-w" pmid="34108699" label="50." text="Mirhoseini et al., 2021"}} Mirhoseini (2021). A graph placement methodology for fast chip design Nature
- {{cite key="CR51" label="51." text="51."}}  ().
- {{cite key="CR52" label="52." text="52."}}  ().
- {{cite key="CR53" label="53." text="53."}}  ().
- {{cite key="CR54" label="54." text="54."}}  ().
- {{cite key="CR55" label="55." text="55."}}  ().
- {{cite key="CR56" label="56." text="56."}}  ().
- {{cite key="CR57" label="57." text="57."}}  ().
- {{cite key="CR58" label="58." text="58."}}  ().
- {{cite key="CR59" label="59." text="59."}}  ().
- {{cite key="CR60" doi="10.1126/sciadv.aap7885" pmid="30050984" label="60." text="60."}}  ().
- {{cite key="CR61" doi="10.1038/s41598-019-47148-x" pmid="31341196" label="61." text="Zhou et al., 2019"}} Zhou, Kearnes, Li et al. (2019). Optimization of molecules via deep reinforcement learning Sci. Rep.
- {{cite key="CR62" doi="10.1038/nature25978" pmid="29595767" label="62." text="Segler et al., 2018"}} Segler, Preuss, Waller (2018). Planning chemical syntheses with deep neural networks and symbolic AI Nature
- {{cite key="CR63" doi="10.1038/s41534-019-0241-0" label="63." text="Dalgaard et al., 2020"}} Dalgaard, Motzoi, Sørensen et al. (2020). Global optimization of quantum dynamics with AlphaZero deep exploration npj Quantum Inf.
- {{cite key="CR64" label="64." text="64."}}  ().
