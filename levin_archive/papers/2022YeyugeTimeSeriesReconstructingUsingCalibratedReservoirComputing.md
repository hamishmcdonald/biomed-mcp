# Time series reconstructing using calibrated reservoir computing

### Yeyuge Chen

### Yu Qian

### Xiaohua Cui

- Author information

- Article notes

- Copyright and License information

Corresponding author.

Received 2022 May 25; Accepted 2022 Sep 12; Collection date 2022.

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/ .

## Abstract

Reservoir computing, a new method of machine learning, has recently been used to predict the state evolution of various chaotic dynamic systems. It has significant advantages in terms of training cost and adjusted parameters; however, the prediction length is limited. For classic reservoir computing, the prediction length can only reach five to six Lyapunov times. Here, we modified the method of reservoir computing by adding feedback, continuous or discrete, to “calibrate” the input of the reservoir and then reconstruct the entire dynamic systems. The reconstruction length appreciably increased and the training length obviously decreased. The reconstructing of dynamical systems is studied in detail under this method. The reconstruction can be significantly improved both in length and accuracy. Additionally, we summarized the effect of different kinds of input feedback. The more it interacts with others in dynamical equations, the better the reconstructions. Nonlinear terms can reveal more information than linear terms once the interaction terms are equal. This method has proven effective via several classical chaotic systems. It can be superior to traditional reservoir computing in reconstruction, provides new hints in computing promotion, and may be used in some real applications.

Subject terms: Nonlinear phenomena, Applied mathematics, Computational science

## Introduction

In recent years, building model-free methods to predict the state evolution of nonlinear dynamic systems with machine learning methods has received increasing attention 1 – 3 . Among these methods, reservoir computing (RC) 4 , 5 , a simplified recurrent neural network, has usually played a core role in prediction in many interdisciplinary fields 6 – 9 . For example, some work investigated the dependence of computing performance on system parameters by time-delay autonomous Boolean node reservoir computing 10 . The Lyapunov exponents 11 , 12 of the dynamical system can be estimated from the time series, in addition to the critical transition 13 , 14 and the sensing phase coherence 15 . The application of reservoir computing in complex systems and nonlinear dynamics has developed rapidly. Such studies have focused on the identification of chaotic signals 16 , 17 , inference of partial variables 18 , 19 , and dynamic observation of excitable systems 20 . In real life, reservoir computing has been applied to some high-dimensional systems, such as the prediction of depletion-induced seismicity 21 , forecasting of atmospheric 22 , control of mechanical sensors 23 , and the fast response of chemosensors 24 .

Among the most prominent examples one applied RC is the prediction of chaotic systems. Classical reservoir computing has achieved 5–6 Lyapunov times in the prediction of large-scale spatiotemporal chaotic sequences 25 . Furthermore, a hybrid forecasting scheme that consists of both reservoir computing and a knowledge model extends the prediction length to 12 Lyapunov times 26 . Other studies proposed to extend the prediction length, such as a framework that uses a special equation to “update” the input information in the prediction phase to obtain long-term effective predictions 27 . It is believed that even a small amount “update” can help various chaotic systems reach an arbitrarily long prediction length. But the equation parameter c is not clear. A recent study 18 used RC with continuous partial variables of the system to infer other unknown variables by changing the model structure. This shows that RC is a very effective and versatile tool for robustly reconstructing unmeasured dynamical system variables. However, it cannot make effective reconstructions when the system variable is symmetric. These studies all demonstrate the practicality of RC in the prediction of chaotic systems, although the prediction length or effect is limited due to the initial sensitivity or some system interaction structures.

In practice, a system may have many variables interacting with each other. However, the observation and recording of all variables in the entire process are impossible or costly. The effective prediction of a variable will benefit our understanding and judgment. Here, we consider a system that has a dynamical model, but the model is not sufficiently accurate. The all variables of the system can be recorded for a short period, and one or two of the variables can be continually or discretely measured. The short period of all variables is used as the “training” set, and the other information is used as the “calibration” in the reconstruction phase. We observed that the reconstruction length ( T test ) can be significantly improved and the reconstruction error decreased. We verified our method by using different time series from several dynamical systems such as the Rössler system, the Lorenz system, the Rucklidge system, the coupled Lorenz system, and so on. The efficiency of reconstruction can be maintained. Moreover, we found that the reconstruction is related to the dynamical interactions. The types and times of interaction between the variables used to “calibrate” and the reconstructed variables will bring different reconstruction.

## Model

We consider a dynamical system d x / d t = f ( x ) with vector valued variables x ( x 1 , x 2 , … , x n ) . Suppose x i ( i = 1 , … , N ) can be measured over a specific period[0, T train ], but only some x i can be measured after that period (t > T train ). We try to replace the trajectories of the variable x i of the same dimension in output variable s in t > T train only depending on measurable data instead of reconstructing function f . Therefore, we use “reservoir computing” which was proposed for the reconstruction of time series, to seek the results.

In this paper, we adopt the reservoir technique proposed by Jaeger and Haas 4 . Reservoir computing is mainly composed of a linear input layer with M nodes, a recursive nonlinear reservoir layer with N dynamic nodes, and a linear output layer with M nodes. We assume that all variables of the system can be recorded in a short period, and partial variables can be continuously recorded over a long period. The variables that can be recorded in the entire process are labeled as measured variables, while the variables that cannot be recorded are labeled as reconstructed variables. Then, we use the measured variable to build a data-driven model to reconstruct the reconstructed variables of chaotic systems and compare the efficiency of reconstruction under different conditions. The solution’s specific content is as follows: use all variables that have been recorded in a short period to train the reservoir, and then use the measured variables to “calibrate” the input for reconstructing the reconstructed variables. Generally, calculation of the model is divided into a training phase and a reconstruction phase, as shown in Fig. 1 . Here, the time series data is taken from different three-dimensional systems by numerical calculation.

### Figure 1.

The calculation of the “calibrated” reservoir computing consists of the training phase and the reconstruction phase. ( a ) In the training phase, the input u ( t ) and the output s ( t ) are known, then the W out is calculated. ( b ) In the reconstruction phase, the biggest difference between our model and the classical reservoir computing is that the output s ( t ) is calibrated by the partial actual variables to reconstruct the unmeasured variables accurately.

### Training phase

Compared with other artificial neural network models such as RNN, LSTM, and deep learning 28 – 30 , the reservoir has far fewer adjustable parameters during the training phase. In our work, we select a standard discrete-time leaky tanh network, so the states of each node of the reservoir update themselves. This obeys the following function:

where W in is the weight matrix between the input layer and the reservoir layer, the dimension is N × ( M + 1 ) . A is the weighted adjacency matrix of the reservoir layer, the dimension is N × N . r ( t ) is the state of each node in the reservoir layer, r ∈ R N and u ( t ) is the M -dimensional input vector. tanh is the hyperbolic tangent function, which mainly makes nonlinear changes to the input. α is the update speed of each node in the reservoir layer, and ξ is the bias parameter.

In the training phase, the matrix A and the matrix W in are randomly selected, and only the output weight W out needs to be adjusted. Once the input weight W in and reservoir layer A are determined, they remain the same throughout the entire process. Therefore, all parameters which are based on them are hyperparameters 31 . Some approaches move the nonlinearity from the reservoir to the output layer 32 , the output layer is chosen to have a linear function to a matrix R ( t ) in this paper. Here, we build the matrix R ( t ) = [ r ( t ) ; u ( t ) ; ξ ] which consists of the reservoir states r ( t ) , the input u ( t ) and bias parameter ξ . The output s ( t ) at time t is described by

where W out is the output weight, the dimension is M × ( M + N + 1 ) . During the training phase, the system is open as it requires the output s ( t ) from the actual values. The output weight W out is obtained by matching the output to the actual values in a least-square sense using ridge regression 33 so that W out resembles

where, η = 1 × 10 - 8 is the deviation parameter to prevent overfitting of W out . After the training is completed, we can obtain the output weight matrix W out .

### Reconstruction phase

In classic reservoir computing, after inputting the initial value u ( t ) , the output s ( t ) is used as the input to the closed system. During this phase, the classic method is prone to exponential divergence between the predicted and the actual trajectories, resulting in a short prediction length for chaotic systems. To avoid the divergence, we directly adopt partial actual values to replace the corresponding dimension values of output s ( t ) , which is different from the synchronization principle 27 . Specifically, we “calibrate” the input in the loop: from the output layer to the input layer, as shown in Fig. 1 b. In our “calibrated” reservoir computing, the corresponding dimension of s ( t ) is replaced by the measured variables that have been continuously recorded over a long time to obtain a new s ′ ( t ) . Taking the Lorenz system as an example, the input variable u ( t ) is composed of [ x ( t ), y ( t ), z ( t )]. If x ( t ), y ( t ) are used as the measured variables, then the new s ′ ( t ) is supposed to be s ′ ( t ) = [ x ′ ( t + Δ t ) , y ′ ( t + Δ t ) , z ( t + Δ t ) ] after “calibration”. (Here, x ′ ( t + Δ t ) , y ′ ( t + Δ t ) represent the actual value at time t + Δ t .) Then we use u ( t + Δ t ) = s ′ ( t ) as the input to reconstruct z ( t + 2 Δ t ) . Next, we use s ′ ( t + Δ t ) to “calibrate” the input and reconstruct. Finally, we repeat the above processes iteratively. Our method can greatly reduce the exponential divergence of the state variables and improve the reconstruction accuracy. In the calculation process, the number of reservoir network nodes N is 95, which is much lower than the reservoir network with N = 400 18 and N = 5000 27 . Below, we use the Lorenz system as a example to test the “calibrated” reservoir computing.

To evaluate the reconstruction capability with the reservoir for each mode, the reconstruction accuracy of each task in the reconstruction phase is calculated with the root mean square error 34 (RMSE)

where x re is the reconstructed value of the system variable, x ture is the actual value of the system variable, and m is the total number of the reconstructed value x re .

## Results

### Model reliability

We now investigate the reliability of the “calibrated” reservoir computing to reconstruct a chaotic system from a time series without a dynamical model. For this purpose, the simulated data from the Lorenz equation 35 with ( x , y , z ) variables are used here.

where A = 10.0, B = 28.0, C = 8/3. We use the fourth-order Runge–Kutta to calculate Eq. ( 5 ). The iteration step is set as 0.02, and the maximum Lyapunov exponent 36 is approximately 0.89 (57 steps correspond to a Lyapunov time). Setting the initial values as (1.01, 1.01, 0.0), the total iteration step is 10 5 , and then a 3 × 10 5 data set is obtained.

We use two different modes to perform our experiments. In case 1 (marked as the x y - z mode), we choose two variables ( x , y ) as the measured variables to “calibrate” the input, so the other system variable ( z ) is the reconstructed variable. In case 2 ( x - y z mode), we choose one system variable ( x ) as the measured variable, and two system variables ( y , z ) as the reconstructed variables. All variables of the system are known during the entire training phase ( 0 < t < T train ) . The results demonstrate that the trained “calibrated” reservoir computing can accurately reconstruct the evolution of the reconstructed variables using any two measured state variables.

In Fig. 2 , the x and y variables of the system are continuously recorded, as shown in (a) and (b), respectively, and the z variable is unmeasured which is reconstructed in (c) and (d) by the red dotted line. During the training phase, the parameters of the “calibrated” reservoir computing are as follows

#### Figure 2.

Reconstruction of the Lorenz system (Eq. 4 ). ( a – c ) The sequence diagram of variables x , y , z in the x y - z mode, the blue solid line is the training length ( T train = 205). For the reconstruction phase, the green and orange solid lines represent the trajectories of measured variables x and y , respectively, and the bright green solid line represents the actual value of variable z . The red dotted line represents the trajectories of reconstructed variable z calculated by reservoir computing, for T test = 5000. Apparently, using very little data to train the “calibrated” model, then the reconstructed variable can be reconstructed for a fairly long term. ( d ) A partial enlargement of ( c ) for t between 4000 and 5000, the dotted lines (reconstructed values) almost coincide with the solid lines (actual values), demonstrating the model’s ability to accurately reconstruct.

The root mean square error (RMSE) of the system reconstructed variable z is 9.998e−2, indicating a very small deviation between the reconstructed values and the actual values. Similarly, we calculated the shortest training length ( T test = 10 4 , RMSE < 0.1 ) of the Lorenz system when the reconstructed variable is x or y , and the results are shown in Fig. 3 and Table 1 . It should be noted, the shortest training length is used as an index of the the efficiency of reconstruction when the reconstruction length is fixed and RMSE < 0.1 . The results indicate that the proposed “calibrated” reservoir computing method can give a reliable reconstruction as the variables have a long reconstruction length and small RMSE.

#### Figure 3.

( a – c ) The sequence diagram in the y z - x mode, x z - y mode and x y - z mode, the blue solid line is the training length ( T train ). The red dotted line represents the trajectories of reconstructed variables which are calculated by the “calibrated” reservoir, for T test = 10 4 . ( d – f ) Reconstruction errors of the Lorenz system variables x , y , and z in the three modes: y z - x mode, x z - y mode and x y - z mode, respectively. The blue dots represent the corresponding average values of the absolute difference between the reconstructed and actual value. The red error bars are the standard deviation values of | Δ x | , | Δ y | , | Δ z | . The subgraphs are partially enlarged views of ( d – f ). All modes’ reconstruction error falls dramatically at initially, then it reaches a stable value as training length increases. (Without special instructions, the blue dots and red error bars remain the same definition.).

#### Table 1.

Shortest training length of the Lorenz system in the case 1( T test = 10 4 , RMSE < 0.1 ).

### Relationship between reconstruction and training length

In this section, we study the relationship between the error of the reconstructed variables and the training length. We give different lengths of the training data and observe the changes in reconstruction errors under the modes of y z - x , x z - y , and x y - z . The results are shown on the right side of Fig. 3 . The blue dots represent the average values of the absolute differences between the reconstructed values and the actual values ( | Δ x | = a b s ( x re - x ture ) ) at different training lengths with T test = 10 4 . The red error bars indicate the standard deviation values of | Δ x | , | Δ y | , and | Δ z | . As shown in Fig. 3 , the reconstruction error drops sharply when the training length reaches a certain value. After that, the reconstruction error is maintained. This means that the “calibrated” reservoir computing has a limit of accuracy, and it is not necessary to pursue a longer training length.

Then, the relationship between training length and reconstructable length is studied. If T test reaches 10 4 , then RMSE is still less than 0.1, the reconstruction length is cut off as it is equivalent to approximately 200 Lyapunov time in the Lorenz system, and the “reconstructable length” is set as 10 4 . However, if RMSE is over 0.1 before T test reaches 10 4 , then the “reconstructable length” is set as the longest reconstruction length when RMSE < 0.1 . In Fig. 4 , we can see that the reconstructable lengths of the three modes ( y z - x , x z - y and x y - z ) are basically below 5000 steps before the training length reaches a certain value. Once the threshold is reached, the system generates a jump mutation, and T test ascends to the maximum value 10 4 . These results are identical to those obtained from the study of the reconstruction error and training length. These models’ various thresholds confirm that the quantity of information carried by different system variables is diverse.

#### Figure 4.

( a – c ) Tendency of the longest T test of variable x , y , z versus T train in each mode, when the RMSE of the Lorenz system < 0.1 . The Max( T test ) has been set at 10 4 . The blue star dots are the longest reconstructable length. The further proof of the relationship between T train and T test is proved shows that these three modes all have a threshold.

We consider reducing the measured variables based on the preceding experimental results: the number of measured variables is decreased to one. After constructing x - y z , y - x z , and z - x y modes, the same method as above is performed. The results are shown in Fig. 5 and Table 2 .

#### Figure 5.

Reconstruction results of the Lorenz system in the corresponding x - y z mode, y - x z mode and z - x y mode. ( a – c ) The sequence diagram, the reconstruction error, and the longest reconstructable length about the x - y z mode, respectively. ( d – f ) The same results obtained in the y - x z mode. Similarly, ( e – i ) The outcomes under the z - x y mode. In ( a , d , g ), the dotted lines are the reconstruction results of the “calibrated” reservoir computing, the real lines are the actual values of system variables (the blue real lines represent the training length). All results represent the “calibrate” model can work well with different modes. ( b , e , h ) The reconstruction error of three modes in the Lorenz system, the front two modes have a sharply declining trend with increasing T train , the reconstruction error of the last mode decreases after reaching a certain training length, but there is some fluctuation. ( c , f , i ) The tendency of longest T test versus T train when RMSE < 0.1 . In ( i ), the longest T test does not have a certain threshold, the variables x , y can only be reconstructed accurately by some T train values. The basic reservoir parameters we use here are the same for Figs. 2 , 3 and 4 .

#### Table 2.

Shortest training length of the Lorenz system in the case 2( T test = 10 4 , RMSE < 0.1 ).

The results show that “calibrated” reservoir computing can still reconstruct well when the measured variables are reduced. Meanwhile, the shortest training length is the fewest in the y - x z mode when the reconstruction length is the same. However, Fig. 5 i shows that there is no certain threshold in the z - x y mode for the reservoir to make a stable reconstruction. It implies that variable z may contain less information than other variables. Overall, although the shortest training length for the reconstructable length varies in six modes, its training length is much shorter than the reconstructable length.

### Relationship between reconstruction and underlying dynamical features

In this section, we study the the efficiency of reconstruction under different data sets taken from many classical chaotic systems, and compare the results in detail. For comparison, we also select the shortest training length as the index of reconstruction for each system. The fewer the shortest training length we need, the better the reconstruction.

In case 1( x y - z ), we found that the variables that coupled most with others (nonlinear terms) in dynamical terms can be best reconstructed, as shown in Table 1 of the Lorenz model. In Lorenz system Eq. ( 5 ), the nonlinear terms are xy and xz , x is coupled with the other two variables. Therefore, the y z - x mode has the best reconstruction, as x is set as the reconstructed variable. This rule is robust, and we demonstrated for other models as shown in the Supplementary Materials.

In case 2( x - y z ), we found that the more frequently variables appear in other equations, the better reconstruction when it is used as the measured variable to reconstruct other variables. Take the Rössler system 37 as an example:

Here, variable x takes part in the dynamical revolutions of both y ˙ and z ˙ , so variable x has the best reconstruction results when it is used as the measured variable. The results is shown in Table 3 . To further support the rule, we tested many systems and verified that these systems also follow this rule. These results are shown in the Supplementary Materials.

#### Table 3.

Shortest training length of the Rössler system in the case 1 ( T test = 10 4 , RMSE < 0.1 ).

In addition, the reconstruction can reveal dynamical structures when the data are measurable while the equation is unknown. For example, if the x - y z mode has the best reconstruction, we can conversely speculate that there may be x related terms in y ˙ and z ˙ . If the x y - z mode has the best reconstruction, then z may have nonlinear terms in the evolutive equations of x and y .

### Feasibility of “calibrated” reservoir computing under interval “calibration”

In this section, we consider that the variables may be spare sampling instead of continuously as continuous measuring may cost too much or cause damage to systems. We select “calibrating” the input at intervals for the sake of information utilization. We first set the interval length as Δ t = 5 , 10 , … , 95 , 100 . The distribution of Δ t and the reconstruction error corresponding to different modes under the Lorenz system are shown in Fig. 6 . The reconstruction error increases slightly but the distribution of error becomes wider.

#### Figure 6.

The reconstruction error of the Lorenz system versus the interval Δ t (5–100) in the six modes. ( a – e ) The tendency of the reconstruction error and the interval Δ t in the five modes (i.e., y z - x mode, x z - y mode, x y - z mode, x - y z mode, and y - x z mode) when T train = 1500. All the five modes can reconstruct well when Δ t = 5, and the reconstruction of y z - x mode is the best. Unfortunately, the reconstruction of some modes (i.e., x z - y , x - y z ) become worse when Δ t >5. In ( f ), the reconstruction error (RMSE) for the z - x y mode is always much greater than 0.1 even when T train = 3000. It signifies that z - x y mode cannot work well under interval calibrating.

For a precise overview, the reconstruction results of the “calibrated” reservoir computing when Δ t = 50 and Δ t = 100 are shown in Fig. 7 a–d. When the interval step is 50 or 100, the reconstructed values are nearly coincident with the actual value, and RMSE are both less than 0.1. However, the reconstruction error at Δ t = 100 is obviously larger than Δ t = 50 , and the maximum error Δ x reaches 2.35 (within T test = 10 4 ). It means that the “calibrated” reservoir computing with interval sampling works well but the reconstruction accuracy trends decrease when Δ t is too large.

#### Figure 7.

The sequence diagram shows the reconstruction results of the reconstructed variables and the difference between the reconstructed values and the actual values ( Δ t = 50, 100, respectively). ( a , c ) The comparison between the actual variable x (red solid line) and the corresponding reconstruction results (green dashed line), for the y z - x mode. ( b , d ) The sequence diagrams of Δ x under the y z - x mode. The Δ x maintains less than 0.5 in ( b ), the Δ x in ( d ) is always small except in several cases. ( e , f ) The sequence diagram of the reconstruction results and the difference Δ x , corresponding to the reconstructed variable x ( Δ t = 50, the y - x z mode). In ( f ), the difference Δ x is basically around Δ x = 0 .

Figure 7 e shows the time sequence diagram of the reconstructed value by the “calibrated” reservoir computing (green dashed line) and the actual value by numerical calculation (red solid line) in the y - x z mode. These results demonstrate that the two datasets are essentially in agreement and the RMSE value is 2.26e−2. In Fig. 7 f, the difference Δ x is approximately Δ x = 0 , the “calibrated” reservoir reservoir computing can still accurately work in the y - x z mode. It implies that the calibrating variables can be simplified to intervals instead of continuous while the reconstruction can be maintained at most times.

## Conclusion

We proposed “calibrated” reservoir computing by calibrating the input to reconstruct the evolution of reconstructed variables under advanced conditions (“reservoir observers” 18 ). Then, we discussed the efficiency of reconstruction in the absence of a mathematical model for dynamic systems when the variables are partially measured. Our results can be summarized as follows.

- The reconstruction length can be extended to 10 4 or even longer in our “calibrated” method, as shown in Fig. 2 . Compared to 5-6 Lyapunov times of the classical model 25 and 12 Lyapunov times of the hybrid model 26 , it is significantly promoted, and the training length can be obviously reduced. The more measured variables we use, the better reconstruction results (Tables 1 , 2 ). Moreover, the results are robust in different chaotic dynamical systems such as the high dimension coupled system, the Rössler system, the Lorenz system, and so on as shown in the Supplementary Materials.

The reconstruction length can be extended to 10 4 or even longer in our “calibrated” method, as shown in Fig. 2 . Compared to 5-6 Lyapunov times of the classical model 25 and 12 Lyapunov times of the hybrid model 26 , it is significantly promoted, and the training length can be obviously reduced. The more measured variables we use, the better reconstruction results (Tables 1 , 2 ). Moreover, the results are robust in different chaotic dynamical systems such as the high dimension coupled system, the Rössler system, the Lorenz system, and so on as shown in the Supplementary Materials.

- There is a threshold between the training length and the reconstructable length in most modes. The reconstruction has a limit in accuracy, as its error (or reconstructable length) is maintained when the training length increases to a certain value.

There is a threshold between the training length and the reconstructable length in most modes. The reconstruction has a limit in accuracy, as its error (or reconstructable length) is maintained when the training length increases to a certain value.

- The activities in other’s dynamical terms and the types of interaction affect the reconstruction. The more it interacts with others in dynamical equations, the better reconstruction it makes when it is chosen as the measured variable. The nonlinear terms can reveal more information than linear terms once the interacting terms are equal.

The activities in other’s dynamical terms and the types of interaction affect the reconstruction. The more it interacts with others in dynamical equations, the better reconstruction it makes when it is chosen as the measured variable. The nonlinear terms can reveal more information than linear terms once the interacting terms are equal.

- When the measured variables are sparse, our methods are still valid (see Fig. 7 ).

When the measured variables are sparse, our methods are still valid (see Fig. 7 ).

Overall, when all system variables can be recorded for a short period and partial variables can be continually or discretely measured for a long period, the “calibrated” reservoir computing we proposed and investigated here can effectively reconstruct the remaining reconstructed variables by using the measured data. The reconstruction is maintained in different chaotic systems. Moreover, if all the data are measured, then the reconstruction varies via different input measured variables, which can reveal the underlying dynamical features.

## Supplementary Information

## Acknowledgements

This work was supported by the National Natural Science Foundation of China (Grant No. 11775020) and the Natural Science Basic Research Plan in Shaanxi Province of China (Grant No. 2022JZ-03). We also want to express our gratitude for the helpful discussions among the members of the school.

## Author contributions

Y.Y.G.C. designed and performed the experiments as well as analysed the results. Y.Q. conceived and supervised the experiments as well as analysed the results. X.H.C. conceived and supervised the experiments as well as analysed the results. All authors wrote and reviewed the manuscript.

## Code availability

All data generated and analysed in the manuscript are reproducible based on the algorithms detailed in the article (see “ Model ” and the “ Results ” sections).

## Competing interests

The authors declare no competing interests.

## Footnotes

Publisher's note

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

## Supplementary Information

The online version contains supplementary material available at 10.1038/s41598-022-20331-3.

## References

- 1. Duriez T, Brunton SL, Noack BR.  Machine Learning Control-Taming Nonlinear Dynamics and Turbulence. Springer; 2017. [ Google Scholar ]

- 2. Larger L, et al.  High-speed photonic reservoir computing using a time-delay-based architecture: Million words per second classification. Phys. Rev. X. 2017;7:011015. [ Google Scholar ]

- 3. Gauthier DJ, Bollt E, Griffith A, Barbosa WA. Next generation reservoir computing. Nat. Commun. 2021;12:1–8. doi: 10.1038/s41467-021-25801-2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 4. Jaeger H, Haas H. Harnessing nonlinearity: Predicting chaotic systems and saving energy in wireless communication. Science. 2004;20:20. doi: 10.1126/science.1091277. [ DOI ] [ PubMed ] [ Google Scholar ]

- 5. Maass W, Natschläger T, Markram H. Real-time computing without stable states: A new framework for neural computation based on perturbations. Neural Comput. 2002;14:2531–2560. doi: 10.1162/089976602760407955. [ DOI ] [ PubMed ] [ Google Scholar ]

- 6. Schrauwen, B., Verstraeten, D. & Van Campenhout, J. An overview of reservoir computing: theory, applications and implementations. In Proceedings of the 15th European Symposium on Artificial Neural Networks . 471–482 (2007).

- 7. Manjunath G, Jaeger H. Echo state property linked to an input: Exploring a fundamental characteristic of recurrent neural networks. Neural Comput. 2013;25:671–696. doi: 10.1162/NECO_a_00411. [ DOI ] [ PubMed ] [ Google Scholar ]

- 8. Inubushi M, Goto S. Transfer learning for nonlinear dynamics and its application to fluid turbulence. Phys. Rev. E. 2020;102:043301. doi: 10.1103/PhysRevE.102.043301. [ DOI ] [ PubMed ] [ Google Scholar ]

- 9. Zhong Y, et al.  Dynamic memristor-based reservoir computing for high-efficiency temporal signal processing. Nat. Commun. 2021;12:1–9. doi: 10.1038/s41467-020-20692-1. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 10. Haynes ND, Soriano MC, Rosin DP, Fischer I, Gauthier DJ. Reservoir computing with a single time-delay autonomous boolean node. Phys. Rev. E. 2015;91:020801. doi: 10.1103/PhysRevE.91.020801. [ DOI ] [ PubMed ] [ Google Scholar ]

- 11. Sano M, Sawada Y. Measurement of the lyapunov spectrum from a chaotic time series. Phys. Rev. Lett. 1985;55:1082. doi: 10.1103/PhysRevLett.55.1082. [ DOI ] [ PubMed ] [ Google Scholar ]

- 12. Pathak J, Lu Z, Hunt BR, Girvan M, Ott E. Using machine learning to replicate chaotic attractors and calculate lyapunov exponents from data. Chaos Interdiscip. J. Nonlinear Sci. 2017;27:121102. doi: 10.1063/1.5010300. [ DOI ] [ PubMed ] [ Google Scholar ]

- 13. Kong L-W, Fan H-W, Grebogi C, Lai Y-C. Machine learning prediction of critical transition and system collapse. Phys. Rev. Res. 2021;3:013090. doi: 10.1103/PhysRevResearch.3.013090. [ DOI ] [ Google Scholar ]

- 14. Saha S, Mishra A, Ghosh S, Dana SK, Hens C. Predicting bursting in a complete graph of mixed population through reservoir computing. Phys. Rev. Res. 2020;2:033338. doi: 10.1103/PhysRevResearch.2.033338. [ DOI ] [ Google Scholar ]

- 15. Zhang C, Jiang J, Qu SX, Lai YC. Predicting phase and sensing phase coherence in chaotic systems with machine learning. Chaos. 2020;30:073142. doi: 10.1063/5.0006304. [ DOI ] [ PubMed ] [ Google Scholar ]

- 16. Carroll TL. Using reservoir computers to distinguish chaotic signals. Phys. Rev. E. 2018;98:052209. doi: 10.1103/PhysRevE.98.052209. [ DOI ] [ Google Scholar ]

- 17. Krishnagopal S, Girvan M, Ott E, Hunt B R. Separation of chaotic signals by reservoir computing. Chaos Interdiscip. J. Nonlinear Sci. 2020;30:023123. doi: 10.1063/1.5132766. [ DOI ] [ PubMed ] [ Google Scholar ]

- 18. Lu Z, et al.  Reservoir observers: Model-free inference of unmeasured variables in chaotic systems. Chaos Interdiscip. J. Nonlinear Sci. 2017;27:041102. doi: 10.1063/1.4979665. [ DOI ] [ PubMed ] [ Google Scholar ]

- 19. Nakai K, Saiki Y. Machine-learning inference of fluid variables from data using reservoir computing. Phys. Rev. E. 2018;98:023111. doi: 10.1103/PhysRevE.98.023111. [ DOI ] [ PubMed ] [ Google Scholar ]

- 20. Zimmermann R S, Parlitz U. Observing spatio-temporal dynamics of excitable media using reservoir computing. Chaos Interdiscip. J. Nonlinear Sci. 2018;28:043118. doi: 10.1063/1.5022276. [ DOI ] [ PubMed ] [ Google Scholar ]

- 21. Limbeck J, Bisdom K, Lanz F, Park T, Elk JV. Using machine learning for model benchmarking and forecasting of depletion-induced seismicity in the groningen gas field. Comput. Geosci. 2021;25:25. doi: 10.1007/s10596-020-10023-0. [ DOI ] [ Google Scholar ]

- 22. Arcomano T, et al.  A machine learning-based global atmospheric forecast model. Geophys. Res. Lett. 2020;47:e2020GL087776. doi: 10.1029/2020GL087776. [ DOI ] [ Google Scholar ]

- 23. Sakurai, R. et al. Emulating a sensor using soft material dynamics: A reservoir computing approach to pneumatic artificial muscle. In 2020 3rd IEEE International Conference on Soft Robotics (RoboSoft) , 710–717 (IEEE, 2020).

- 24. Fonollosa J, Sheik S, Huerta R, Marco S. Reservoir computing compensates slow response of chemosensor arrays exposed to fast varying gas concentrations in continuous monitoring. Sens. Actuators, B Chem. 2015;215:618–629. doi: 10.1016/j.snb.2015.03.028. [ DOI ] [ Google Scholar ]

- 25. Pathak J, Hunt B, Girvan M, Lu Z, Ott E. Model-free prediction of large spatiotemporally chaotic systems from data: A reservoir computing approach. Phys. Rev. Lett. 2018;120:024102. doi: 10.1103/PhysRevLett.120.024102. [ DOI ] [ PubMed ] [ Google Scholar ]

- 26. Pathak J, et al.  Hybrid forecasting of chaotic processes: Using machine learning in conjunction with a knowledge-based model. Chaos Interdiscip. J. Nonlinear Sci. 2018;28:041101. doi: 10.1063/1.5028373. [ DOI ] [ PubMed ] [ Google Scholar ]

- 27. Fan H, Jiang J, Zhang C, Wang X, Lai Y-C. Long-term prediction of chaotic systems with machine learning. Phys. Rev. Res. 2020;2:012080. doi: 10.1103/PhysRevResearch.2.012080. [ DOI ] [ Google Scholar ]

- 28. Sangiorgio M, Dercole F. Robustness of lstm neural networks for multi-step forecasting of chaotic time series. Chaos, Solitons Fractals. 2020;139:110045. doi: 10.1016/j.chaos.2020.110045. [ DOI ] [ Google Scholar ]

- 29. Bompas S, Georgeot B, Guéry-Odelin D. Accuracy of neural networks for the simulation of chaotic dynamics: Precision of training data vs precision of the algorithm. Chaos Interdiscip. J. Nonlinear Sci. 2020;30:113118. doi: 10.1063/5.0021264. [ DOI ] [ PubMed ] [ Google Scholar ]

- 30. Vlachas PR, et al.  Backpropagation algorithms and reservoir computing in recurrent neural networks for the forecasting of complex spatiotemporal dynamics. Neural Netw. 2020;126:191–217. doi: 10.1016/j.neunet.2020.02.016. [ DOI ] [ PubMed ] [ Google Scholar ]

- 31. Thiede LA, Parlitz U. Gradient based hyperparameter optimization in echo state networks. Neural Netw. 2019;115:23–29. doi: 10.1016/j.neunet.2019.02.001. [ DOI ] [ PubMed ] [ Google Scholar ]

- 32. Gonon L, Ortega J-P. Reservoir computing universality with stochastic inputs. IEEE Trans. Neural Netwo. Learn. Syst. 2019;31:100–112. doi: 10.1109/TNNLS.2019.2899649. [ DOI ] [ PubMed ] [ Google Scholar ]

- 33. Hoerl AE, Kennard RW. Ridge regression: Biased estimation for nonorthogonal problems. Technometrics. 2012;12:55–67. doi: 10.1080/00401706.1970.10488634. [ DOI ] [ Google Scholar ]

- 34. Chai T, Draxler RR. Root mean square error (rmse) or mean absolute error (mae) Geosci. Model Dev. Discuss. 2014;7:1525–1534. [ Google Scholar ]

- 35. Lorenz EN. Deterministic nonperiodic flow. J. Atmos. Sci. 1963;20:130–141. doi: 10.1175/1520-0469(1963)020<0130:DNF>2.0.CO;2. [ DOI ] [ Google Scholar ]

- 36. Rosenstein MT, Collins JJ, De Luca CJ. A practical method for calculating largest lyapunov exponents from small data sets. Phys. D. 1993;65:117–134. doi: 10.1016/0167-2789(93)90009-P. [ DOI ] [ Google Scholar ]

- 37. Rössler OE. An equation for continuous chaos. Phys. Lett. A. 1976;57:397–398. doi: 10.1016/0375-9601(76)90101-8. [ DOI ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials

### Data Availability Statement

All data generated and analysed in the manuscript are reproducible based on the algorithms detailed in the article (see “ Model ” and the “ Results ” sections).