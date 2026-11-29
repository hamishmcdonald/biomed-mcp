# Multi-Instance Multi-Label Learning for Gene Mutation Prediction in Hepatocellular Carcinoma

###### Abstract

Gene mutation prediction in hepatocellular carcinoma (HCC) is of great diagnostic and prognostic value for personalized treatments and precision medicine. In this paper, we tackle this problem with multi-instance multi-label learning to address the difficulties on label correlations, label representations, etc. Furthermore, an effective oversampling strategy is applied for data imbalance. Experimental results have shown the superiority of the proposed approach.

Clinical relevance — The proposed framework applies multi-instance multi-label learning for gene mutation detection in HCC, which can be implemented to provide clinical diagnostic and predictive oncology services.

## I INTRODUCTION

Hepatocellular carcinoma (HCC) is the most common complication and the main cause of death among patients with cirrhosis [ 1 ] . As the primary tumor of the liver, the diagnosis of HCC relies on abdominal imaging, such as computed tomography (CT), in which, various image traits (biomarkers) are identified for further analysis. In common, a liver biopsy is performed to support the microscopic and molecular analysis of HCC, which provides much prognostic and therapeutic information for designing targeted therapy and precision medicine. Once the global gene expression in HCC is obtained, targeted drugs can be applied to control the specific gene expression in HCC. But the invasive biopsy is destructive and risky. In recent years, a potential non-invasive approach “radiogenomics” [ 2 ] has been rapidly developed to bridge the gap between radiomics and genomics. Many research work have demonstrated that imaging features are correlated with cancer genomics [ 3 , 4 ] .

Exploring the associations, between image traits (biomarkers) and gene types of tumors, can be facilitated using supervised learning methods [ 5 ] . More specifically, a classifier can be trained using a dataset comprised by biomarkers and labels of gene types, where each tumor sample is probable to relate to more than one gene mutations. As demonstrated in Fig. 1 , biomarkers are collected through robust image feature identification performed by expert radiologists. Utilizing the annotated biomarkers, a set of classifiers can be trained to determine gene mutations. In this scenario, the problem is transformed into a multi-label learning (MLL) problem.

However, the development of MLL in gene mutation detection is critically impeded by the following challenges. First, the intra-tumour heterogeneity in HCC [ 7 ] results in the difference of gene types in different locations of tumors, so that some biomarkers do not correspond to the assigned mutation types. This scenario makes MLL approaches difficult to train for mutation detection in HCC. Second, biomarker determination is laborious, costly, error-prone and always suffers from high intra / inter-observer variability, therefore, some biomarkers may be missed or mislabeled.

In this paper, we propose a Multi-Instance Multi-Label learning (MIML) framework, a variant of the conventional MIML approach [ 8 ] , to alleviate the above problems, where we use multiple instances for robust multi-label classification. We evaluate the proposed method on a large-scale public dataset and a genomics dataset collected from multiple hospitals based on Singapore. The experimental results demonstrate that our framework outperforms the conventional approaches. Besides, we applied oversampling strategy in the genomics data on top of MIML, further improving the performance of gene mutation detection in HCC.

## II RELATED WORK

In multi-instance learning (MIL), the classifier learns the mapping f M ​ I ​ L : 2 𝒳 → { ± 1 } f_{MIL}:2^{\mathcal{X}}\rightarrow\{\pm 1\} , where the training dataset is a set of labelled bags (e.g. mutation present/absent in patient) X = { X i } i = 1 n X=\{X_{i}\}_{i=1}^{n} , each containing multiple instances (biomarkers in different locations) X i = { 𝐱 j ( i ) } j = 1 n i X_{i}=\{\mathbf{x}_{j}^{(i)}\}_{j=1}^{n_{i}} (see Fig. 2(a) ). Compared to single instance learning (SIL), MIL learns from the bag as a whole instead of individual instances, which leads to looser requirements of the performance at bag level than instance level . In other words, it focuses on the gene mutations happened at coarse-grained level (the tumor) rather than fine-grained level (locations of gene mutations in the tumor). Bunescu et al. [ 9 ] tackled the MIL problem using semi-supervised learning [ 10 ] , in which positive (negative) bags were regarded as unlabeled (labeled) samples, then constrained instance SVM like sMIL was performed.

In multi-label learning (MLL), the classifier learns the mapping f M ​ L ​ L : 𝒳 → 2 𝒴 f_{MLL}:\mathcal{X}\rightarrow 2^{\mathcal{Y}} , where a set of labels 𝒴 \mathcal{Y} are assigned to the instance X X , and each label y ∈ 𝒴 y\in\mathcal{Y} has chance to appear in the output of the prediction 𝒴 ^ \mathcal{\widehat{Y}} (see Fig. 2(b) ). Classifier chains [ 11 , 12 ] is one of the standard MLL methods, in which, conditional dependence between a label and its predecessors is modeled. Other approaches like adopting label Power Set (PS) transformation, also take label correlations into account [ 13 ] .

In multi-instance multi-label learning (MIML), the classifier learns the mapping from a bag of instances to a set of labels, as shown in Fig. 2(c) , which is a combination of MIL and MLL. Zhou et al. [ 8 ] formulated a joint MIML framework for multi-instance multi-label samples and proposed two approaches termed as MIMLBoost and MIMLSVM, both of which make discrimination at bag level (under Bag-Space paradigm [ 14 ] ). Gene mutation determination benefits from both merits of MIL and MLL under MIML framework. On one hand, targeted drugs should be applied to a patient with the gene mutations even if the gene is only mutated on a small part of the tumor, in which, multi-instance inference is suitable. On the other hand, MLL is capable of modeling potential relationships among gene mutations.

## III METHODOLOGY

### III-A The proposed MIML framework

We propose a framework that is partly extended from MIMLSVM [ 8 ] , in which, the multi-instance samples X i ∈ R n i × n f ​ e ​ a ​ t X_{i}\in R^{n_{i}\times n_{feat}} are transformed into single vector representation z i z_{i} using constructive clustering [ 15 ] , then an MLL classifier based on label-independent single-instance SVMs is learned. In other words, an MIML function f M ​ I ​ M ​ L : 2 𝒳 → 2 𝒴 f_{MIML}:2^{\mathcal{X}}\rightarrow 2^{\mathcal{Y}} is converted into MLL by this transformation. An Embedded-Space strategy is then adopted in the MIL part, which compresses the structural information on instances within a random-size bag into a fixed-size single vector so that instance-level correlations are preserved. However, this strategy does not consider the label correlations, and gene mutations cannot be treated independently in our case. Therefore, in our framework, the SVMs in MIMLSVM and the GA-PartCC [ 16 ] Classifier chains models are cascaded sequentially, with an optimization of the order of the chain using Genetic Algorithm. This allows the label set to form a partial chain, in which, the absent labels in the chain are regarded individually. The training process of the framework can be summarized as follows:

- • Given the original dataset X = { X i } i = 1 n b ​ a ​ g , ( X i = { 𝐱 1 ( i ) , 𝐱 2 ( i ) , … , 𝐱 n i ( i ) } ) X=\{X_{i}\}_{i=1}^{n_{bag}},(X_{i}=\{\mathbf{x}_{1}^{(i)},\mathbf{x}_{2}^{(i)},\dots,\mathbf{x}_{n_{i}}^{(i)}\}) . Here n i n_{i} denotes the cardinality of i i th bag, and 𝐱 j ( i ) \mathbf{x}_{j}^{(i)} denotes the j j th instance inside the i i th bag. Each instance consists of { x 1 ​ j ( i ) , x 2 ​ j ( i ) , … , x k ​ j ( i ) } \{x_{1j}^{(i)},x_{2j}^{(i)},\dots,x_{kj}^{(i)}\} where k is the number of features.

Given the original dataset X = { X i } i = 1 n b ​ a ​ g , ( X i = { 𝐱 1 ( i ) , 𝐱 2 ( i ) , … , 𝐱 n i ( i ) } ) X=\{X_{i}\}_{i=1}^{n_{bag}},(X_{i}=\{\mathbf{x}_{1}^{(i)},\mathbf{x}_{2}^{(i)},\dots,\mathbf{x}_{n_{i}}^{(i)}\}) . Here n i n_{i} denotes the cardinality of i i th bag, and 𝐱 j ( i ) \mathbf{x}_{j}^{(i)} denotes the j j th instance inside the i i th bag. Each instance consists of { x 1 ​ j ( i ) , x 2 ​ j ( i ) , … , x k ​ j ( i ) } \{x_{1j}^{(i)},x_{2j}^{(i)},\dots,x_{kj}^{(i)}\} where k is the number of features.

- • Constructive Clustering: apply k-mediods clustering of the bags using Hausdorff distance as the bag-level distance metric, transform the original dataset into a Z = z i n b ​ a ​ g ∈ R n b ​ a ​ g × k Z={z_{i}}^{n_{bag}}\in{R}^{n_{bag}\times k} , each bag X i X_{i} is transformed into z i = { d ​ i ​ s ​ t ​ ( X i − M j ) ∣ 1 ≤ j ≤ k } z_{i}=\{dist(X_{i}-M_{j})\mid 1\leq j\leq k\} .

Constructive Clustering: apply k-mediods clustering of the bags using Hausdorff distance as the bag-level distance metric, transform the original dataset into a Z = z i n b ​ a ​ g ∈ R n b ​ a ​ g × k Z={z_{i}}^{n_{bag}}\in{R}^{n_{bag}\times k} , each bag X i X_{i} is transformed into z i = { d ​ i ​ s ​ t ​ ( X i − M j ) ∣ 1 ≤ j ≤ k } z_{i}=\{dist(X_{i}-M_{j})\mid 1\leq j\leq k\} .

- • The first population in GA are chains randomly generated with different lengths and orders, but also includes an empty chain and a fully sequential chain.

The first population in GA are chains randomly generated with different lengths and orders, but also includes an empty chain and a fully sequential chain.

- • Train the population through sufficient generations, following the training paradigm described in [ 16 ] including crossover and mutation operations, selection mechanism (tournament) and the definition of fitness function. – During the sequential training along the chain L c = { l j } n c L_{c}=\{l_{j}\}^{n_{c}} , the predecessor estimation of label relevance y ^ j − 1 ∈ [ 0 , 1 ] \hat{y}_{j-1}\in[0,1] is appended to the last column of Z Z , then feed the extended array of shape ( n b ​ a ​ t ​ c ​ h , n f ​ e ​ a ​ t + j − 1 ) (n_{batch},n_{feat}+j-1) to the next SVM classifier to predict y ^ j \hat{y}_{j} . Labels that are not in the chain are predicted from Z Z without previous predictions. – Apply T/C-criterion [ 15 ] on Y ^ ( i ) \widehat{Y}^{(i)} to convert probabilistic estimation into binary prediction.

Train the population through sufficient generations, following the training paradigm described in [ 16 ] including crossover and mutation operations, selection mechanism (tournament) and the definition of fitness function.

- – During the sequential training along the chain L c = { l j } n c L_{c}=\{l_{j}\}^{n_{c}} , the predecessor estimation of label relevance y ^ j − 1 ∈ [ 0 , 1 ] \hat{y}_{j-1}\in[0,1] is appended to the last column of Z Z , then feed the extended array of shape ( n b ​ a ​ t ​ c ​ h , n f ​ e ​ a ​ t + j − 1 ) (n_{batch},n_{feat}+j-1) to the next SVM classifier to predict y ^ j \hat{y}_{j} . Labels that are not in the chain are predicted from Z Z without previous predictions.

During the sequential training along the chain L c = { l j } n c L_{c}=\{l_{j}\}^{n_{c}} , the predecessor estimation of label relevance y ^ j − 1 ∈ [ 0 , 1 ] \hat{y}_{j-1}\in[0,1] is appended to the last column of Z Z , then feed the extended array of shape ( n b ​ a ​ t ​ c ​ h , n f ​ e ​ a ​ t + j − 1 ) (n_{batch},n_{feat}+j-1) to the next SVM classifier to predict y ^ j \hat{y}_{j} . Labels that are not in the chain are predicted from Z Z without previous predictions.

- – Apply T/C-criterion [ 15 ] on Y ^ ( i ) \widehat{Y}^{(i)} to convert probabilistic estimation into binary prediction.

Apply T/C-criterion [ 15 ] on Y ^ ( i ) \widehat{Y}^{(i)} to convert probabilistic estimation into binary prediction.

- • When the population stops iterating, pick the individual chain with the best fitness function as the ideal chain for later inference and evaluation.

When the population stops iterating, pick the individual chain with the best fitness function as the ideal chain for later inference and evaluation.

The cardinality of the bag in multi-instance dataset is nonuniform across different bags, thus the distance metric should be among subset of instances in the metric space instead of single instances. In practice, we use Hausdorff distance to measure the distance between two bags that contains multiple instances.

### III-B Balancing multi-instance dataset

Compared to single-instance learning, where the imbalance of datasets occurs at instance level, the imbalance of multi-instance datasets occurs at both instance level and bag level. This could critically affect the performance of our MIML framework. Due to the nature of the liver tumor, the genomics dataset is extremely imbalanced with many positive labels. Assuming an HCC dataset balanced at instance level, the possibility of the HCC instances related to a specific mutation is P ​ r ​ o ​ b i ​ n ​ s ​ ( y = 1 ) = 0.5 Prob_{ins}(y=1)=0.5 . Since patients will be marked as positive on the gene mutation if the gene mutation occurs on any part (instance) of the tumor, the possibility of the patient marked as positive becomes P ​ r ​ o ​ b b ​ a ​ g ​ ( y = 1 ) = 1 − ( 1 − P ​ r ​ o ​ b i ​ n ​ s ​ ( y = 1 ) ) n i > 0.5 Prob_{bag}(y=1)=1-(1-Prob_{ins}(y=1))^{n_{i}}>0.5 if n i >= 2 n_{i}>=2 . The imbalance at bag level will be even worse if P ​ r ​ o ​ b i ​ n ​ s ​ ( y = 1 ) Prob_{ins}(y=1) itself is larger than 0.5 0.5 .

Since the MIL, as stated in Section II , ignores the instance-level details, we suspect that the multi-instance datasets predominated by positive examples will result in the decision boundaries of classifiers to drift towards negative bags and overfit the training set. Consequently, a negative instances oversampling strategy is proposed as follows:

- • Given the training example set T = { ( X i , Y i ) } i = 1 m T=\{(X_{i},Y_{i})\}_{i=1}^{m} , where X i X_{i} denotes a bag and Y i Y_{i} the bag-level label, extract the negative instance set T − = { X i ∣ Y i = 0 , 1 ≤ i ≤ m } T^{-}=\{X_{i}\mid Y_{i}=0,1\leq i\leq m\} and unravel it into instance-level negative set T ~ − = { 𝐱 1 ( 1 ) , 𝐱 2 ( 1 ) , … , 𝐱 n 1 ( 1 ) , 𝐱 1 ( 2 ) , … , 𝐱 n m ( m ) } \tilde{T}^{-}=\{\mathbf{x}_{1}^{(1)},\mathbf{x}_{2}^{(1)},\dots,\mathbf{x}_{n_{1}}^{(1)},\mathbf{x}_{1}^{(2)},\dots,\mathbf{x}_{n_{m}}^{(m)}\} .

Given the training example set T = { ( X i , Y i ) } i = 1 m T=\{(X_{i},Y_{i})\}_{i=1}^{m} , where X i X_{i} denotes a bag and Y i Y_{i} the bag-level label, extract the negative instance set T − = { X i ∣ Y i = 0 , 1 ≤ i ≤ m } T^{-}=\{X_{i}\mid Y_{i}=0,1\leq i\leq m\} and unravel it into instance-level negative set T ~ − = { 𝐱 1 ( 1 ) , 𝐱 2 ( 1 ) , … , 𝐱 n 1 ( 1 ) , 𝐱 1 ( 2 ) , … , 𝐱 n m ( m ) } \tilde{T}^{-}=\{\mathbf{x}_{1}^{(1)},\mathbf{x}_{2}^{(1)},\dots,\mathbf{x}_{n_{1}}^{(1)},\mathbf{x}_{1}^{(2)},\dots,\mathbf{x}_{n_{m}}^{(m)}\} .

- • Randomly generate negative instances from the pool T ~ − \tilde{T}^{-} and then compose them into bags. The sizes of each generated negative bags are also a randomly generated integer larger than 1.

Randomly generate negative instances from the pool T ~ − \tilde{T}^{-} and then compose them into bags. The sizes of each generated negative bags are also a randomly generated integer larger than 1.

The above strategy is only appropriate for datasets where the instances in each bag can be regarded as independently drawn from instance space. This is applicable to genomics dataset because the combinations of biomarkers in different tumors of any patient are unrelated to each other, i . e ., P ( 𝐱 1 : n i ) = ∏ i = 1 n i P ( 𝐱 i ) , ∀ 𝐱 1 : n i ∈ X i P(\mathbf{x}_{1:n_{i}})=\prod_{i=1}^{n_{i}}{P(\mathbf{x}_{i})},\forall\mathbf{x}_{1:n_{i}}\in X_{i} .

## IV EXPERIMENTS

### IV-A Datasets and implementation

The proposed framework is evaluated on two datasets. One is a public scene classification dataset collected from [ 8 ] , which consists of 2000 bag samples in total, each bag of which contains exactly 9 instances with 15 attributes extracted from original RGB natural images and 2000 ground-truth labels, describing 5 scene categories including desert, sun, and sunset. Another dataset is collected from multiple hospitals located in Singapore, which contains biomarker sequences and genomics information from 27 patients with the approval of the Institutional Review Board, which has over 100 instances. Nine binary biomarkers in the genomics data, such as “Arterial enhancement and Washout”, were labeled as 0 / 1 by radiologists based on CT scans of patients.

Our method was implemented in Python based on scikit-learn. We conducted 5-fold cross validation experiments on the scene dataset, while 4-fold cross validation was taken on the genomics dataset. We compared our results with the baseline MIMLSVM model. Most of the parameter configurations of the baseline model followed [ 8 ] , except in SVM, we used polynomial kernel instead of Gaussian kernel, where we set the kernel coefficient c = 0 c=0 and the degree d = 3 d=3 in default. In the genetic algorithm, the population size is set to 10, tournament size to 3.

### IV-B Results and discussion

To validate the performance of the proposed method, Hamming Loss (HL), Exact Match (EM), Average Precision (AP), etc., are selected as the performance metrics [ 8 , 16 ] .

On the scene classification dataset, we compared the performances of several scores using different SVM coefficient selections. As shown in Table I , our methods significantly improve the scores from the MIMLSVM framework among all settings. Average Precision (AP), which shows the average accuracy over all labels, has a 30% improvement from MIMLSVM. Even the Exact Match (EM), the most rigorous criterion, was also vastly elevated from around 20% to over 40%. Moreover, the statistics show that the results of our method can consistently perform better than the baseline, and most of the top scores are obtained when C = 10 − 3 C=10^{-3} .

On the genomics dataset, we compared the performance of two major criteria, namely Hamming Loss (HL) and Average Precision (AL) between our method and naive single-instance single-label learning(SISL) method, as well as MIMLSVM. As demonstrated in Table II , given the dataset with potential noises in biomarker identification, conventional methods are likely to have high bias. SISL is likely of this case, where instance-level SVMs are learned given the limited instance-level examples, then the bag-level relevance is decided when at least one instance in the bag is predicted to be positive, which is likely to overfit the instance-level data. Although MIMLSVM performs inference at bag level, it still cannot capture label correlations in the multi-label data. On the contrary, our method benefits from constructive clustering at bag level as well as the chained modelling of the label correlations, observing that trained model with a longer chain (CL) has better performance on HL and AP.

Our method was further elevated when applying oversampling strategy as stated in Section III-B . As shown in Table III , comparing to the situation without oversampling (OV = 0 =0 ), oversampling further improves the performance of our method, especially in AP, where the score increased by around 7%. The testing data doesn’t include any manually inserted negative instances or bags, proving that oversampling indeed helps generate more reliable decision boundaries.

## V CONCLUSIONS

In this paper, we present a multi-instance multi-label framework for gene mutation detection on Hepatocellular carcinoma, which not only mitigates the influence of irrelevant instances, but also leverages the relationships among gene mutations. Besides, an oversampling strategy is applied to assist our MIML framework to overcome the imbalance issue of the dataset. Extensive experimental results demonstrate the effectiveness of the proposed MIML framework. In our future work, the correlation between image appearance and gene mutations will be explored by using MIML.

## References

- [1] Gary L Davis, Jane Dempster, James D Meler, Douglas W Orr, Mark W Walberg,
Brian Brown, Brian D Berger, John K O’Connor, and Robert M Goldstein, “Hepatocellular carcinoma: management of an increasingly common
problem,” in Baylor University Medical Center Proceedings . Taylor &
Francis, 2008, vol. 21, pp. 266–280.

- [2] Aaron M Rutman and Michael D Kuo, “Radiogenomics: creating a link between molecular diagnostics and
diagnostic imaging,” European journal of radiology , vol. 70, no. 2, pp. 232–241,
2009.

- [3] Eran Segal, Claude B Sirlin, Clara Ooi, Adam S Adler, Jeremy Gollub, Xin Chen,
Bryan K Chan, George R Matcuk, Christopher T Barry, Howard Y Chang, et al., “Decoding global gene expression programs in liver cancer by
noninvasive imaging,” Nature biotechnology , vol. 25, no. 6, pp. 675, 2007.

- [4] Hugo JWL Aerts, Emmanuel Rios Velazquez, Ralph TH Leijenaar, Chintan Parmar,
Patrick Grossmann, Sara Carvalho, Johan Bussink, René Monshouwer,
Benjamin Haibe-Kains, Derek Rietveld, et al., “Decoding tumour phenotype by noninvasive imaging using a
quantitative radiomics approach,” Nature communications , vol. 5, pp. 4006, 2014.

- [5] Ziyuan Zhao, Kerui Zhang, Xuejie Hao, Jing Tian, Matthew Chin Heng Chua,
Li Chen, and Xin Xu, “Bira-net: Bilinear attention net for diabetic retinopathy
grading,” in 2019 IEEE International Conference on Image Processing
(ICIP) . IEEE, 2019, pp. 1385–1389.

- [6] Daniel Lahan-Martins, Simone Reges Perales, Stephanie Kilaris Gallani, Larissa
Bastos Eloy da Costa, Eduardo Andreazza Dal Lago, Ilka Sf Boin, Nelson
Marcio Gomes Caserta, and Elaine Cristina de Ataíde, “Microvascular invasion in hepatocellular carcinoma: is it
predictable with quantitative computed tomography parameters?,” in Radiologia brasileira , 2019.

- [7] Weiwei Zhai, Tony Kiat-Hon Lim, Tong Zhang, Su-Ting Phang, Zenia Tiang, Peiyong
Guan, Ming-Hwee Ng, Jia Qi Lim, Fei Yao, Zheng Li, et al., “The spatial organization of intra-tumour heterogeneity and
evolutionary trajectories of metastases in hepatocellular carcinoma,” Nature communications , vol. 8, pp. 4565, 2017.

- [8] Zhi-Hua Zhou, Min-Ling Zhang, Sheng-Jun Huang, and Yu-Feng Li, “Multi-instance multi-label learning,” Artificial Intelligence , vol. 176, no. 1, pp. 2291–2320, 2012.

- [9] Razvan C Bunescu and Raymond J Mooney, “Multiple instance learning for sparse positive bags,” in Proceedings of the 24th international conference on Machine
learning , 2007, pp. 105–112.

- [10] Ziyuan Zhao, Xiaoman Zhang, Cen Chen, Wei Li, Songyou Peng, Jie Wang, Xulei
Yang, Le Zhang, and Zeng Zeng, “Semi-supervised self-taught deep learning for finger bones
segmentation,” in 2019 IEEE EMBS International Conference on Biomedical &
Health Informatics (BHI) . IEEE, 2019, pp. 1–4.

- [11] Jesse Read, Bernhard Pfahringer, Geoff Holmes, and Eibe Frank, “Classifier chains for multi-label classification,” Machine learning , vol. 85, no. 3, pp. 333, 2011.

- [12] Xulei Yang, Zeng Zeng, Sin G Teo, Li Wang, Vijay Chandrasekhar, and Steven Hoi, “Deep learning for practical image recognition: case study on kaggle
competitions,” in Proceedings of the 24th ACM SIGKDD International Conference
on Knowledge Discovery & Data Mining , 2018, pp. 923–931.

- [13] Zeng Zeng, Nanying Liang, Xulei Yang, and Steven Hoi, “Multi-target deep neural networks: Theoretical analysis and
implementation,” Neurocomputing , vol. 273, pp. 634–642, 2018.

- [14] Carlos Mera, Mauricio Orozco-Alzate, and John Branch, “Improving representation of the positive class in imbalanced
multiple-instance learning,” in International Conference Image Analysis and Recognition .
Springer, 2014, pp. 266–273.

- [15] Matthew R Boutell, Jiebo Luo, Xipeng Shen, and Christopher M Brown, “Learning multi-label scene classification,” Pattern recognition , vol. 37, no. 9, pp. 1757–1771, 2004.

- [16] Eduardo C Gonçalves, Alexandre Plastino, and Alex A Freitas, “Simpler is better: a novel genetic algorithm to induce compact
multi-label chain classifiers,” in Proceedings of the 2015 Annual Conference on Genetic and
Evolutionary Computation . ACM, 2015, pp. 559–566.