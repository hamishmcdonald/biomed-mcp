---
title: "data"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownDataLatex"
quality: "ok"
quality_reasons: ""
---

# data

## Filtering Details
This section serves as an extension of , which introduce the detail implementation of our compression-based data selection and fastText classifier training, and pretrianing data filtering.
### Identified Positive/Negative Data
We first sampled a small subset of data which also from pretraining corpus data distribution but is not from the data pool for later model training. We counted the 3,000 most frequent domains in the pretraining corpus (e.g. *wikipedia.org*) and randomly sampled 300 documents for each domain which result in 900,000 documents in total. We then choose a series open-sourced models to compute compression efficiency. Here we choose Llama-1-7B, Llama-1-13B, Llama-1-30B, Llama-1-65B, Llama-2-7B, Llama-2-13B which cover a wide range in terms of model size. From {{cite key="huang2024compression" text="Huang et al., 2024"}}, we already know that the following order holds in terms of averaged downstream performance:
 > > > > > 
So next step, **for each data**, we calculate the compression efficiency **for each model**. This means each data document has corresponding 6 compression efficiency. We than score each document according to the matching between compression efficiency and downstream task performance by Eq. . The score distribution is shown in Figure below.
We then select examples with score = 1 as the positive(good) data and select negative(bad) data gradually from score = 0 as dicussed in .
We have already give discussion about what kind of data are these positive and negative data in , here we list more domains (e.g. top-10 domains) these positive/negative documents from in Figure and Figure respectively.
### FastText Training Details
We use the official fastText python library for training the classifier, some important hyper-parameters are listed in Table below. Basically we follow the default setting of fastText training, however, since both our positive examples and negative examples are from pretraining data distribution which tend to be diverse, so we increase the epoch number to 5 for better trianing convergence.
Specifically we found that fastText will internally add < s> as an end of sentence token at the end of each documents, which will be learned as a uni-gram feature as well. However, this token/uni-gram feature generally does not exist in the data we want to score (e.g. the pretraining corpus). Given every documents will be affected by this uni-gram feature with weight 1, we found this would potentially bring length bias towards data selection. If < s> was learned as a negative feature, than short data will be influenced more according the mechanism of fastText scoring calculation, which lead to a general low score of short data. Similarly, if < s> was learned as a positive feature, short data will also be influenced more, which lead to a high score of short data. To bypass such bias towards length, we manually set 0 weight to this uni-gram feature.
### Learned FastText Feature
#### Preliminary - FastText Feature Visualization
According to the fastText classifier model architecture {{cite key="joulin2017bag" text="Joulin et al., 2017"}}, there are basically two components - Input Matrix and Output Matrix, where input matrix maps all uni-gram feature to hidden dim (e.g. 100) and output matrix maps hidden dim to final classification dimension, in our case, is 2. Finally, a softmax layer is applied to obtain the classification score for positive label and negative label. 
Thus we can calculate the importance of each feature (uni-gram). Specifically, we define the input with $N$ n-grams features $x_1,x_2,...x_N$, which represent the occurrence of each individual n-gram feature. We then define input matrix to be $A ^100 N$ for simplicity where 100 is the hidden dimension size and output matrix to be $B ^2 100$. Thus the final layer is 
 BA x_1 _2 ... _N = y_1 y_2 
where $y_1$ is the value before softmax for positive label and $y_2$ is the value before softmax for negative label. Thus, for each individual feature $x_i$, we can calculate its contribution to $y_1$ and $y_2$ given our trained $A$ and $B$. Specifically, for each feature $x_i$ we can calculate $BA 0 ... _i ... 0 = y_i1 y_i2 $ where $x_i = 1$. And $(y_i1 - y_i2)$ is used as the feature importance where a positive value represents a positive feature.
Another problem for such importance visualization is that we train the fastText classifier with *Ngram* equals 2 where bi-gram features are hashed into buckets which prevent us from tracking the importance of specific uni-gram or bi-gram features. However, we found for a fastText classifier trained with uni-gram + bi-gram features, if we only give its uni-gram and make the final score prediction, that does not have a huge difference to using all features (with < 0.02 score difference out of 1.0). Then we explore the feature importance for uni-gram only.
#### FastText Feature Influence Score
We briefly discussed the learned features with their influence scores in , and we list the top-50 positive/negative features alongside the influence scores in Table below.
### Extend to Pretraining Corpora
We use DataTrove {{cite key="penedo2024datatrove" text="Penedo et al., 2024"}} which is a library for processing data at very large scale. The final filtering process on pretraining corpora does not need any GPU resrouces and the filtering process is done on the machine with 4 AMD EPYC 9654 96-Core Processor.
### Selected Pretraining Data Details
As an extension of Table , we plot the selected data distribution in Figure where we use the same y-axis scale for all four sub-plots which means the magnitudes of the bars are directly comparable. And we further include the selected pretrianing data distribution of perplexity correlation {{cite key="thrush2024improvingpretrainingdatausing" text="Thrush et al., 2024"}} which uses domain-level correlation and then selects domains in Figure below. 
### Filtering Computation Overhead
Similar to many model-based methods such as MATES, DsDm {{cite key="yu2024mates" text="Yu et al., 2024"}} {{cite key="dsdm" text="Engstrom et al., 2024"}}, involves pre-computing the compression efficiency on a small set of data. As we show in , we compute compression on around 0.6B tokens by Llama models ranges from 7B to 65B only once for all experiments. Accoding to {{cite key="kaplan2020scalinglawsneurallanguage" text="Kaplan et al., 2020"}}, the inference FLOPs is $C_ 2 N(D) = 1.8 10^20$ FLOPs, equivalent to 25 H100 hours, which is small, acceptable even negligible when training a large model.
### Additional Analysis on Filtering
#### Comparison with ScalingFilter
ScalingFilter {{cite key="li-etal-2024-scalingfilter" text="Li et al., 2024"}} uses the perplexity difference between a large model and a small model as a metric to select data, which can be viewed as a method only contrasts losses between two model scales. To show these intermediate level models actually help, we compare with ScalingFilter under our setting, using llama-65B and llama-7B to select data under ScalingFilter while removing the mid-size models to compute the Quality factor. Results of training 1B model on 30B tokens with our data pool (Table setting) are shown in Table below.
From Table , we see that after removing the 4 mid-size models, the results drop by 2.7 points on average. Take a further step, we observe that data with a significant perplexity difference is skewed toward shorter texts, with an average character length of 2300, compared to the original corpus distribution's average of 3500 characters. We further see that the top domains where these data with significant perplexity difference from contains (*regator.com*, *msbusiness.com*, *www.yourobserver.com*, *www.qacollections.com*, *www.stylebistro.com*, *libn.com*, *www.businessmanagementdaily.com*) where none of typical high-quality domains exist. These evidence suggests that using the perplexity difference between a large model and a small model tends to select easy and short data. 
In addition, a large loss difference between the largest model and the smallest model does not necessarily imply a rank preservation among a series of models. On the other hand, a rank matching between losses and downstream performance of a series of models does not necessarily imply a large losses difference between the largest model and the smallest model. For example, we calculate the spearman correlation between the ScalingFilter perplexity ratios and our predictive strength, which is 0.0533. And they also have a Pearson correlation of -0.079 which indicate a low correlation between these two metrics (measured based on the actual predictive strength score where we calculate based on the sampled subset), indicating the effectiveness of intermediate level models.
#### Targeting Specific Downstream Task
Since our setting is pre-training, we didn’t intend to choose a specific task as the target. However, in our initial experiments, we did explore such differences. For example, when choosing HellaSwag to represent intelligence that led to a different model ranking from using the average. This results in a performance improvement on knowledge-intensive tasks, indicated by 5 #### Mitigating Sensitive Contents
In our observation, literature and knowledge related contents are more reflective of downstream tasks (generally have a better rank alignment) which includes essays and some adult contents. We believe filtering adult content is an orthogonal direction that could be done separately, which is not the focus of this work. For example, we think a rule-based pre-processing step to filter adult contents out could greatly mitigate this issue.

## Bibliography

- {{cite key="huang2024compression" text="Huang et al., 2024"}} Yuzhen Huang and Jinghan Zhang and Zifei Shan and Junxian He (2024). Compression Represents Intelligence Linearly First Conference on Language Modeling
- {{cite key="joulin2017bag" text="Joulin et al., 2017"}} Joulin, Armand and Grave, Edouard and Bojanowski, Piotr and Mikolov, Tomas (2017). Bag of Tricks for Efficient Text Classification Proceedings of the 15th Conference of the European Chapter of the Association for Computational Linguistics: Volume 2, Short Papers
- {{cite key="penedo2024datatrove" text="Penedo et al., 2024"}} Penedo, Guilherme and Kydlíček, Hynek and Cappelli, Alessandro and Sasko, Mario and Wolf, Thomas (2024). DataTrove: large scale data processing GitHub repository
- {{cite key="thrush2024improvingpretrainingdatausing" text="Thrush et al., 2024"}} Tristan Thrush and Christopher Potts and Tatsunori Hashimoto (2024). Improving Pretraining Data Using Perplexity Correlations
- {{cite key="yu2024mates" text="Yu et al., 2024"}} Zichun Yu and Spandan Das and Chenyan Xiong (2024). {MATES}: Model-Aware Data Selection for Efficient Pretraining with Data Influence Models The Thirty-eighth Annual Conference on Neural Information Processing Systems
- {{cite key="dsdm" text="Engstrom et al., 2024"}} Logan Engstrom and Axel Feldmann and Aleksander Madry (2024). DsDm: Model-Aware Dataset Selection with Datamodels
- {{cite key="kaplan2020scalinglawsneurallanguage" text="Kaplan et al., 2020"}} Jared Kaplan and Sam McCandlish and Tom Henighan and Tom B. Brown and Benjamin Chess and Rewon Child and Scott Gray and Alec Radford and Jeffrey Wu and Dario Amodei (2020). Scaling Laws for Neural Language Models
- {{cite key="merity2017pointer" text="Merity et al., 2017"}} Stephen Merity and Caiming Xiong and James Bradbury and Richard Socher (2017). Pointer Sentinel Mixture Models International Conference on Learning Representations
- {{cite key="li-etal-2024-scalingfilter" text="Li et al., 2024"}} Li, Ruihang and
 Wei, Yixuan and
 Zhang, Miaosen and
 Yu, Nenghai and
 Hu, Han and
 Peng, Houwen (2024). {S}caling{F}ilter: Assessing Data Quality through Inverse Utilization of Scaling Laws Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing
