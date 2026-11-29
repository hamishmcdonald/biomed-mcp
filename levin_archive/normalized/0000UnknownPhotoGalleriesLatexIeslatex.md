---
title: "Automatic synchronization of multi-user photo galleries"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownPhotoGalleriesLatex"
quality: "ok"
quality_reasons: ""
---

# Automatic synchronization of multi-user photo galleries

[1]>p#1 
 E. Sansone, 
 K. Apostolidis, 
 N. Conci, 
 G. Boato, 
 V. Mezaris, 
 F.G.B. De Natale
Definition
Assumption
a_geo

## Abstract

In this paper we address the issue of photo galleries synchronization, where pictures related to the same event are collected by different users. Existing solutions to address the problem are usually based on unrealistic assumptions, like time consistency across photo galleries, and often heavily rely on heuristics, limiting therefore the applicability to real-world scenarios. We propose a solution that achieves better generali -zation performance for the synchronization task compared to the available literature. The method is characterized by three stages: at first, deep convolutional neural network features are used to assess the visual similarity among the photos; then, pairs of similar photos are detected across different galleries and used to construct a graph; eventually, a probabilistic graphical model is used to estimate the temporal offset of each pair of galleries, by traversing the minimum spanning tree extracted from this graph. The experimental evaluation is conducted on four publicly available datasets covering different types of events, demonstrating the strength of our proposed method. A thorough discussion of the obtained results is provided for a critical assessment of the quality in synchronization.

Markov Networks, Weighted Graph, Multimodal, Multimedia Synchronization, Events.

## Introduction

The proliferation of multimedia capturing devices and ubi -quitous connectivity have increased the possibility of sharing photos and other multimedia content over the Internet through social networks, shared spaces, cloud storage systems, and various other multimedia sharing services. The design of methods and systems to efficiently manage and organize this ever-increasing amount of data represents a great challenge for the multimedia research community {{cite key="survey" text="survey"}}.

A situation that frequently occurs in this context is the need of users to share media captured at an event they attended (a concert, a ceremony, a sport or public event, etc.) with others and/or within a social community interested in that event. The final goal of sharing would be the creation of a shared repository, where all the contributors, and possibly users who did not attend in person, can find an enriched view of the event by observing it from multiple perspectives, with finer granularity and better completeness. Data could then be exploited in various contexts including, for example, the creation of storyboards, automatic summaries, and persona -lized albums. An illustration of the problem is depicted in Fig. . However, in order to achieve this, data has to be organized consistently, so as to allow browsing across different dimensions, e.g. sorting based on the time of acquisition, clustering by location, and/or ranking by visual similarity according to a given query. 

Several approaches dealing with different facets of the gene -ral problem of multimedia data organization have appeared in the literature. These include techniques for clustering, summarization, visualization, and semantic analysis. Clustering techniques, e.g. {{cite key="clust1" text="clust1"}}, aim at partitioning a collection of multimedia data into clusters of similar or related items. Summarization techniques, on the other hand, e.g. {{cite key="sum1" text="sum1"}} {{cite key="sum2" text="sum2"}}, aim at producing a concise yet informative version of the original dataset. Visuali -zation methods, e.g. {{cite key="vis1" text="vis1"}}, seek to present multimedia data, be it original collections or clustered/summarized versions of them, for an enhanced user experience. Lastly, semantic analysis and annotation methods have seen great progress in the last few years. In fact, thanks to a better knowledge about *how* humans perceive and interpret the multimedia data (e.g., by means of event detection {{cite key="event1" text="event1"}} {{cite key="vid2" text="vid2"}} {{cite key="rosani" text="rosani"}}, person detection and identification {{cite key="person1" text="person1"}} {{cite key="person2" text="person2"}}, photo tagging {{cite key="refine1" text="refine1"}} {{cite key="ann4" text="ann4"}}), they provide valuable support to data organization according to a human-centered perspective. 

In order to ensure an efficient organization of media galleries, and in particular when dealing with *multi-user* collections, the temporal dimension is very critical. In such scenarios each gallery contains photos from a single user/device, therefore the timestamps of photos within a gallery are considered to be consistent, while the temporal relation of photos from different galleries is affected by an unknown offset. A consistent time annotation allows easily aligning photos belonging to different galleries along a common axis, thus making it possible to locate and cluster important sub-events, match different users' views of the same happening, and ultimately create a unique and consistent flow of information, the *story*. Therefore, the lack of temporal data annotation or its limited accuracy/reliability may cause major problems in media management. This is indeed the most common situation: although we can reasonably assume the coherence of the timestamps provided by a single device within the time-frame of an event, nothing or little can be said about the absolute correctness of such time-based annotations, and thus we cannot guarantee the coherence of timestamps generated by different devices. Possible sources of error include wrong or missing setting of the camera clock, the use of multimedia capturing devices with different time zone settings, missing timestamp information, post-processing of the media with modification or removal of timestamps. These situations prevent a correct synchronization of the different galleries provided by different users, which is indeed necessary for an effective organization of the data.

In this scenario it is necessary to estimate the temporal offset among the clocks of the different users' devices, taking into account all the available information: the metadata of the photos, when available, often stored in the EXIF header, together with the visual content of the images. As far as the EXIF metadata is concerned, we consider date and time of acquisition, together with the geo-location, according to the information provided by the GPS receiver. Note that the availability of such information is not a pre-requisite for synchronization, and in particular the GPS coordinates are often missing, while timestamps are considered consistent only for the photos captured by the same device (referred to, as a gallery).

In this paper, we present a method to achieve an automatic synchronization of multi-user galleries, which outperforms the methods found in the literature. Photo similarity is assessed by extracting Deep Convolutional Neural Network (DCNN) features. Similar photos are then used to define a graph of galleries. Each pair of galleries in the graph is finally synchronized using a probabilistic graphical model. 
Experimental results over different event types show that the proposed method is able to achieve very good synchronization precision and accuracy. 

The paper is structured as follows: reviews the related work in this research area. presents the method we propose. reports the results of experimental evaluation and comparisons on four benchmark datasets, also including a thorough commentary on the complexity of the proposed method. Concluding remarks are provided in .

## Related Work

Different pieces of information can be used by a single user to properly arrange his photo galleries, and the temporal data is generally ranked among the most useful elements, as demonstrated in graham2002time, mulhem2003home. In {{cite key="sinha2009personal" text="sinha2009personal"}} {{cite key="rabbath2011automatic" text="rabbath2011automatic"}} {{cite key="pigeau2003spatio" text="pigeau2003spatio"}} the timestamps provided in the metadata of digital photos are used for photo gallery organization purposes, as for example alignment and summarization. Such approaches are shown to be very effective on galleries captured by a single device, where the provided timestamps are consistent. 

Extending the photo organization use case to multiple cameras (as in the case of shared repositories of photo galleries, where different users share their pictures and videos of the same event), the overall consistency of the timestamps becomes questionable. This is due to the fact that different users may have different time settings (time zones, wrong clock setting) in their devices, and, as a consequence, directly using these timestamps can introduce noise in any photo organization process.

The literature reports some works that, although not matching exactly the problem we are addressing, do deal with multi-user photo galleries and introduce some notion of information alignment. In {{cite key="kim2014reconstructing" text="kim2014reconstructing"}}, storyline graphs are produced from web communities' photos, for supporting photo recommendation applications. In {{cite key="kim2014joint" text="kim2014joint"}}, still photos are temporally aligned with video footage, while in {{cite key="kim2015joint" text="kim2015joint"}} photos of different blog posts are grouped using natural language processing of the text found in the blogs. The above methods focus on summarizing media collections and, when performing media alignment with the use of photo timestamps, they treat them as if they were consistent across different photo galleries. A different photo-sequencing problem is addressed in {{cite key="moses2013space" text="moses2013space"}}: given a set of images depicting the same object, temporal ordering is achieved by computing the optimal similarity transformation of all images to the first image in the sequence. The warped images can then be animated in the computed temporal order, as a single video sequence. However, this method makes the strong assumption that all pictures depict the same rigid object. Looking a bit beyond images, the alignment of different time-series, which are typically obtained by repeated measurements of a biological, chemical or physical process, is a well studied problem (e.g. the method in {{cite key="suematsu2012time" text="suematsu2012time"}}). However, such methods rely on finding common (exact-duplicate) sub-sequences between two data time-series, and their application to our temporal photo alignment problem is therefore not straightforward.

Previous methods that deal with our problem include {{cite key="kim2013jointly" text="kim2013jointly"}} {{cite key="broilo:icip" text="broilo:icip"}} {{cite key="yang2012photo" text="yang2012photo"}} {{cite key="oliva2001modeling" text="oliva2001modeling"}} {{cite key="wang2010locality" text="wang2010locality"}}. In {{cite key="kim2013jointly" text="kim2013jointly"}}, a collective storyline of photos is constructed by exploiting the visual information. Each image is segmented in foreground objects and background, so as to assess photo similarity by detecting instances of the same objects across galleries. A user-defined parameter *K* denotes the number of foreground areas in which a photo can be split, using a Multiple Foreground Co-segmentation algorithm {{cite key="mfc" text="mfc"}}. However, real-world photo collections are not always centered on objects that can be easily segmented, e.g., photos of a music festival may contain faces from the audience, as well as musicians faces along with a complex background. An example is provided in Fig. , where we show that the segmentation results obtained by applying the algorithm proposed in {{cite key="mfc" text="mfc"}} for a selection of photos in the real-life datasets used in this paper. From these examples it is clear that this approach is not suitable for our synchronization scenario, due to the imperfections of this (and any other) segmentation algorithm. Broilo et al. {{cite key="broilo:icip" text="broilo:icip"}} attempt a content-based alignment approach to compute the estimated delay among the photos taken with different cameras by finding the suitable pairs of similar photos across the different galleries of the same event; the delay among the galleries is estimated based on the time delays between the selected pairs of pictures. In order to operate properly, however, the method relies on the hypothesis that different photographers take photos that capture the same sub-events. This condition turns out to be very restrictive, especially when considering a real and unsupervised scenario, where no control on the acquisition process can be imposed. Along with visual data, geo-location information can also be used for alignment purposes, such as in the approach by Yan et al. {{cite key="yang2012photo" text="yang2012photo"}}, in which a bipartite kernel sparse representation of visual and spatial similarities is used for photo stream alignment and summarization. However, the framework of {{cite key="yang2012photo" text="yang2012photo"}} requires considerable computational power and cannot scale well beyond approximately a hundred images.
Several recent works that study the synchronization problem of generic multi-user photo galleries have been proposed and evaluated in relation to the MediaEval SEM (Synchronization of multi-user Event Media) benchmarking activity that was organized in 2014 {{cite key="conci:sem" text="conci:sem"}} and 2015 {{cite key="sem15_overview" text="sem15_overview"}}. Concerning the features used for similarity assessment of the images, Zaharieva et al. {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}} propose exploiting the MPEG-7 Color Structure Descriptor {{cite key="messing2001mpeg" text="messing2001mpeg"}} and a Joint Composite Descriptor. In {{cite key="apostolidis2014certh" text="apostolidis2014certh"}} {{cite key="semJRS" text="semJRS"}} {{cite key="sem15jrs" text="sem15jrs"}} the SIFT local descriptor is used, while in {{cite key="semMRF" text="semMRF"}} the SURF local descriptor and HSV color histograms are employed. 

In {{cite key="apostolidis2014certh" text="apostolidis2014certh"}}, the most similar photos between different galleries are detected and a graph of photo similarities is employed to find paths between each gallery and the reference one. In {{cite key="semJRS" text="semJRS"}}, temporal offsets are expressed as a non-homogeneous linear equation system, and an approximate solution is calculated. In {{cite key="semMRF" text="semMRF"}}, a probabilistic graphical model is built, in which each temporal displacement is identified by a set of nearest-neighbor photo pairs across the galleries. The method in {{cite key="sem15certh" text="sem15certh"}} is an extension of the method in {{cite key="apostolidis2014certh" text="apostolidis2014certh"}} that can also handle galleries that include video and audio. Finally, in {{cite key="sem15jrs" text="sem15jrs"}} a probabilistic algorithm is employed, where in each run a hypothesis is calculated for the set of time offsets with respect to a reference gallery. The final set of time offsets is calculated as the medoid of all hypotheses. The most relevant works mentioned in this section are summarized in Table .

In this work we build on our preliminary methods {{cite key="huevent15apo" text="huevent15apo"}} and {{cite key="semMRF" text="semMRF"}}, which we combine and extend in several ways. Specifically, the novelties of the proposed method compared to our older methods (or a straightforward combination thereof), and to the methods of the literature are: [i)]
 The use of DCNN-based features to assess the semantic similarity of photos. By replacing the hand-crafted features of {{cite key="huevent15apo" text="huevent15apo"}}, {{cite key="semMRF" text="semMRF"}} with DCNN-based features, we take advantage of the significant progress made in deep learning. To our knowledge, this is the first work that uses this kind of features for the specific problem of multi-user photo gallery synchronization.
 The combination of graph-based representation of galleries and a probabilistic model to perform the synchronization. Graph-based representations in image and video analysis problems are not new (e.g. in {{cite key="new_lin_shot" text="new_lin_shot"}} and {{cite key="new_lin_scene" text="new_lin_scene"}} the problems of video-shot and image scene categorization, respectively, are formed as graph partitioning tasks; similarly, the photo synchronization problem in {{cite key="huevent15apo" text="huevent15apo"}} is transformed to a graph-search). Also, the use of a probabilistic model for photo synchronization was first briefly sketched in {{cite key="semMRF" text="semMRF"}}. However, by extending and combining these two notions we obtain significant benefits: a) we remove the constraint of a fixed reference gallery, by employing the probabilistic model on top of the constructed graph of galleries (in contrast to {{cite key="semMRF" text="semMRF"}}, which made the restrictive assumption that a single reference gallery was specified in advance, and all other galleries shared similar photos with it). b) We relieve the probabilistic graphical model from the need of using visual features, which are only employed at the graph construction stage to assess the visual similarity between photos and to define the potential temporal offsets. c) Compared to {{cite key="semMRF" text="semMRF"}}, in which all possible offsets are taken into account, we treat as potential candidates in the probabilistic graphical model only the finite number of values that correspond to the time differences between similar photos across each pair of galleries in the graph. Overall, the changes to the model lead to a speed-up of three orders of magnitude in the inference stage, compared to {{cite key="semMRF" text="semMRF"}}. d) Adopting the aforementioned probabilistic model, we perform global optimization on the offsets available for each pair of galleries (as opposed to {{cite key="huevent15apo" text="huevent15apo"}}).
 The construction of an overall photo synchronization method that is free of thresholds (as opposed to both {{cite key="semMRF" text="semMRF"}} and {{cite key="huevent15apo" text="huevent15apo"}}) and thus is able to yield good results in diverse datasets.
 
These elements guarantee the effectiveness of the proposed approach on all datasets, as will be discussed in Section .

## Temporal Synchronization of Multi-User Photo Galleries

### Problem Statement

Let us assume we are given two photo galleries, namely $P^1=(I_1^1,I_2^1,,I_N_1^1)$ and $P^2=(I_1^2,I_2^2,,I_N_2^2)$, with the associated sequence of timestamps $T^1=(t_1^1,t_2^1,,t_N_1^1)$ and $T^2=(t_1^2,t_2^2,,t_N_2^2)$. In this case, $I_l^i$ is the $l$-th photo of the $i$-th gallery and $t_l^i$ is the corresponding timestamp. Considering that each gallery is acquired by a single device, we can assume that the relative time differences between the elements in $P^1$ (and similarly for $P^2$) are correct. 

Conversely, we do not know if the two sets $T^1$ and $T^2$ have the same absolute reference time or if they have been affected by an unknown offset. Therefore the problem consists of estimating the value of this temporal offset, called $ T^*$, and estimating one (in general, different) such value for each different pair of galleries. A visual representation of the problem is shown in Fig. .

### General Approach

Figure illustrates the main stages of the proposed approach for the automatic temporal synchronization of multi-user photo galleries. Initially, similar photos across different galleries are identified. Visual similarity is evaluated exploiting the features extracted from a pre-trained Deep Convolutional Neural Network (DCNN), as explained in Section . The most similar photos from different galleries are considered as links between different pairs of photo galleries. Subsequently, we construct a graph where nodes represent galleries, and edges represent the discovered links between them, as explained in Section . Temporal synchronization of the galleries is achieved exploiting a probabilistic graphical model. As explained in Section , for this purpose visual similarity is modeled through potential functions, and the max-sum algorithm is used for the temporal offsets estimation. In order to get a fast response without sacrificing the accuracy, we apply a coarse-to-fine optimization approach.

### Photo Similarity Assessment

As can be ascertained from Section , local descriptors (e.g. SIFT, SURF) are most often used to produce a representation of the visual content of the photos. Driven by the success of DCNNs in large scale image classification tasks, DCNN-based visual representations are quickly gaining ground and are used in image retrieval tasks as well, exhibiting state-of-the-art performance ({{cite key="zagoruyko2015learning" text="zagoruyko2015learning"}} {{cite key="ng2015exploiting" text="ng2015exploiting"}} {{cite key="xie2015image" text="xie2015image"}} {{cite key="new_lin_deep_hash" text="new_lin_deep_hash"}} {{cite key="song2015rank" text="song2015rank"}} {{cite key="song2015top" text="song2015top"}}).

To identify similar photos of different galleries, we adopted the method proposed in {{cite key="ng2015exploiting" text="ng2015exploiting"}}, which uses DCNN-based features to assess the similarity of photos. We choose to use the GoogLeNet network {{cite key="googlenet" text="googlenet"}}, due to its fast response in the testing phase. The network is pre-trained on ImageNet data using the Caffe deep learning framework {{cite key="caffe" text="caffe"}}, and is publicly available on the Caffe model zoo. In the 22-layer deep GoogLeNet network, there are 9 inception layers sequentially connected. 
According to {{cite key="googlenet" text="googlenet"}}, any input image is resized to $224 224$ pixels and segmented to equal and non-overlapping regions. An inception layer extracts convolutional filters’ responses from each such region of the input image, which can be used as features to describe the visual content of the specific region (the number of regions that an image is segmented to, as well as the size of each region and of the corresponding feature vector, are reported in Table ). In this way we generate a single collection of L2-normalized filter responses from a selected DCNN layer (i.e., one collection for all regions of all images, and all filters of that layer), and we perform k-means clustering in this collection to obtain a vocabulary of 256 words. Then, each filter response vector is assigned to its nearest visual word, enabling the subsequent encoding of all the filter responses from all regions into one feature vector using VLAD encoding {{cite key="vlad" text="vlad"}}. Finally, the VLAD descriptors are normalized by intra-normalization {{cite key="vlad_norms" text="vlad_norms"}}.

Taking into consideration the evaluation carried out in {{cite key="ng2015exploiting" text="ng2015exploiting"}}, we choose to experiment with features from the ``conv2/norm2'', ``inception3a/output'', ``inception4a/output'' and ``inception5a/output'' layers as these layers scored the best results in different datasets. For the sake of completeness we also conducted two additional experiments: we used directly the final classifier layer (``loss3/classifier'', without any further encoding of its output) and we also implemented a fusion approach on features of all the above selected layers (except the ``loss3/classifier''), obtained by averaging the corresponding similarity matrices. The resulting feature vector size after VLAD aggregation, for the different layers we test, is reported in Table . The preliminary experiments with these different layers, which lead to the final choice adopted in our method, are reported in Section .

We construct the visual similarity matrix $$ of all images in a collection as:

(i,j) = -D(V_i,V_j) , : i,j 1,,N where $V_i$ and $V_j$ are the VLAD vectors of $I_i$ and $I_j$ photos, respectively, $D$ is the Euclidean distance function and $N$ is the total number of images in the collection. Each pair of photos $I_i^k$ and $I_j^l$, where $k l$ (i.e., the photos do not belong to the same gallery), is treated as a potential link between the $k$ and $l$ galleries. To define the number of links that we utilize for each pair of galleries we introduce two alternative approaches:

 *exact* approach: for each pair of galleries we keep the $ $ most significant links, where $N$ is the total number of images in the collection (and $$ is a constant). 
 *coverage* approach: we define graph coverage as the ratio of connected galleries pairs to the total number of possible gallery pairs. The latter is equal to $k(k-1)/2$, where $k$ is the number of galleries in the collection. We start by selecting the most significant link (i.e., the pair of photos with the highest visual similarity) and we compute the current graph coverage. We repeat this process, and when we reach certain values of graph coverage we stop collecting new links for the pairs of galleries, which have at least $ $ links. These values of graph coverage are arbitrarily set starting from $10 For all the experiments conducted in Section , we set $=0.1$ based on a set of preliminary evaluations that indicated good balance between processing speed and detection accuracy.

### Galleries Graph Construction

Having identified potential links for at least some gallery pairs, it is relatively straightforward to construct a weighted graph, whose nodes represent the galleries, and edges represent the links between galleries. The weight assigned to each edge is calculated as the median of the similarity values of the photos pairs that serve as links between the two galleries. We follow this approach for calculating the edges' weights, in contrast to {{cite key="huevent15apo" text="huevent15apo"}}, based on preliminary experiments, which showed that this can slightly improve the performance (compared to {{cite key="huevent15apo" text="huevent15apo"}}) in three out of the four datasets employed in this work (see Section for details on the employed datasets). Finally, using this graph, the temporal offsets of each gallery will be computed against one (random) gallery that is considered as the reference. Any gallery can be considered as the reference one, since we are aiming for relative synchronization; we neither assume nor need one gallery's timestamps to accurately match the true time.

It should be stressed here that both the *exact* and *coverage* approaches discussed in Section do not guarantee the discovery of links between the reference gallery and every other gallery, as shown in Fig. . In the figure, representing the galleries graph of one of the datasets used for evaluation, the first gallery is arbitrarily chosen as the reference gallery, and the corresponding node $C1$ is shown as an orange circle.

Nodes corresponding to galleries that have direct links to the reference gallery, identified using the procedure described in Section , are depicted as blue rectangles. All other nodes of the graph are depicted as white rectangles. Attempting to directly compute the pairwise offsets between the reference gallery and each other gallery would not work, since only a portion of the galleries is directly connected with the reference gallery (regardless of which gallery was chosen as the reference, since the graph of Fig. is not fully connected). Instead, we must find a way to properly traverse the graph in order to estimate an offset for each gallery. 

### Temporal Offsets Estimation

Given the graph of galleries, the simplest approach to estimate the temporal offsets would be to use the method presented in {{cite key="huevent15apo" text="huevent15apo"}} and traverse the minimum spanning tree (MST) of the galleries graph, synchronizing each pair of galleries using the median of the temporal offsets of all links connecting the two galleries. However, in order to improve the performance, we propose here a more elaborate approach based on probabilistic graphical models that substitutes the use of median, while still traversing the graph in the order specified by the MST (i.e., selecting pairs of galleries for offset estimation). 

Probabilistic graphical models allow to handle dependencies between random variables and to simultaneously take into account the uncertainty of inference. More specifically, we adopt undirected graphs, namely Markov Random Fields (MRFs), to model the similarities between photos as mutual dependence properties. 

From the minimum spanning tree, we compute the offset between galleries by finding the best correspondences of photos. In Fig. black stripes and black vertical segments are used to symbolize galleries and photos, respectively. In each sub-figure, the lower stripe corresponds to the reference gallery, while the upper stripe is the gallery to be synchronized. The two examples depict two different situations with different offsets. Each of these offsets is defined according to a pair of visually similar images, which correspond to a potential link discovered at the previous stage (and visualized as continuous blue line). All other images are compared against their closest reference neighbors given that offset (shown as dotted blue lines). The set of all image comparisons is called the set of correspondences. It is evident from Fig. , that the first offset produces a better set of correspondences than the second one, due to a better satisfaction of the temporal constraints imposed by the acquisition timestamps of images in both galleries. This definition of offsets, and thus correspondences, considerably differs from the model in {{cite key="semMRF" text="semMRF"}}. In fact, the possible offsets in {{cite key="semMRF" text="semMRF"}} are obtained by discretizing the temporal axis and by considering only those time instants that produce different sets of correspondences. Here, the offsets are defined based on the potential links obtained in the previous stage and the set of correspondences are defined according to each of these possible offsets. As mentioned previously, the advantage of this definition compared to the one proposed in {{cite key="semMRF" text="semMRF"}} is twofold: (i) a speedup of the inference stage due to a decreased set of possible solutions; (ii) the removal of the discretization parameter, which required in {{cite key="semMRF" text="semMRF"}} two different types of synchronization (a coarse and a fine synchronization).

Notice that the number of images in each gallery in input to the graphical model is generally smaller compared to their original versions, since only visually similar images are now considered. In order not to complicate the notation, we keep denoting with $N_1$ and $N_2$ the size of the processed galleries (namely, the ones provided by the graph construction stage, see Section ).
Let us now assume that gallery $P^1$ is the reference and that $P^2$ has to be synchronized with respect to $P^1$. We start by defining the set of all possible temporal offsets as $ T_m: m=1,,Q $ ($Q$ is the cardinality of the set); these offsets are determined by the potential links (see Section ) of the two galleries, namely by the pairs of visually similar photos that have been found (the difference of timestamps between the photos in each pair is considered a possible temporal offset). Then, by defining the sequence of correspondences between the two galleries, and given the offset $ T_m$, as , where $x^ T_m_l$ represents the photo in the reference gallery associated with photo $I_l^2$, the synchronization can be formulated as an optimization problem. In other words,

 T^*= _ T_mf(^ T_m)

where $f:X$ is the function that assigns a similarity score to each sequence of correspondences and $X= ^ T_m:m=1,,Q $ is the set of all possible candidate solutions. Therefore, the optimization consists of finding the best set of correspondences in order to maximize the similarity between galleries.

By introducing the sequence of observed nodes $=(y_1,,y_i,,y_N_2)$, where $y_i$ refers to photo $I_i^2$ in $P^2$, and considering the sequence of latent variables $=(x_1,,x_i,,x_N_2)$ with event space $X$, it is possible to define an undirected graphical model, as shown in Fig. . The edges of the graph serve two purposes: edges between nodes in $$ and $$ are used to compare images across the two galleries, while edges between nodes belonging to the sequence $$, are used to catch the temporal correlation between images within the same gallery.

Function $f$ in is defined as the conditional distribution of $$ given $$. The dependence properties defined by the graph in Fig. permit to factorize the distribution, namely considering a potential function for each maximal clique, where in our case a maximal clique consists of just a single edge in the graph:

f() p(|)=Z_i (x_i,x_i+1)_k(x_k,y_k).

In , $(x_i,x_i+1)$ and $(x_k,y_k)$ are the potential functions associated to the edge connecting $x_i$ and $x_i+1$ and to the edge connecting $x_k$ and $y_k$, respectively, while $Z$ is the normalization constant.

#### Definition of the potential functions

The potential $(x_k,y_k)$ in () quantifies the dissimilarity between pairs of photos across the two galleries according to localization information. Intuitively, photos acquired from the same location are more likely to refer to the same event. Conversely, photos acquired in completely different locations are more likely to be related to different events.

When available, the GPS information stored in the photo headers is used to compare a pair of photos on the basis of the spatial distance between their acquisition locations. GPS coordinates, expressed in terms of latitude and longitude, can be transformed into spherical coordinates by assuming that the Earth is spheric. In fact, if $u_I^G$ and $v_I^G$ are the latitude and the longitude coordinates for photo $I$ and $u_I^S, v_I^S$ and $w_I^S$ are used to identify the correspondent spherical components, then it is possible to apply the following transformation:

_I=
c
l
u_I^S=R(2 u_I^G360)(2 v_I^G360) v_I^S=R(2 u_I^G360)(2 v_I^G360) w_I^S=R(2 u_I^G360) where $**z**_I=(u_I^S,v_I^S,w_I^S)$ is introduced for notation compactness and $R$ is the average radius of the Earth. The orthodromic distance between the acquisition locations of two photos $I_1$ and $I_2$ can be therefore computed using the following relation:

D_G(I_1,I_2) = 2Rsin^-1(D(_I_1,_I_2)2R)

where $D(_I_1,_I_2)$ is the Euclidean distance between $_I_1$ and $_I_2$. In case images are not geo-tagged, the distance in is set to $0$ and the localization information does not therefore contribute to the estimation of the offset.

The potential $(x_k,y_k)$ in is defined as:

(x_k,y_k) =& -D_G(x_k,y_k)D_G^max(k) where $x_k$ and $y_k$ are the observed and hidden nodes of the MRF model, respectively, $D_G^max(k)=_x_k D_G(x_k,y_k) $ is the normalization term and $$ is a real positive parameter used to scale the importance of the orthodromic distance to offset estimation. 

The potential $(x_i,x_i+1)$ in is instead used to account for the temporal dimension. In particular, it considers pairs of photos for both galleries and measures the quality of the alignment given a particular offset. The measure is based on the distance $D_T$ using a metric, namely the $l_1$-norm:

D_T(x_i,x_i+1)= |

-
 |_1

where $t_y_i$ and $t_y_i+1$ denote the timestamps of the $i$-th and $i+1$-th image in $P^2$, while $t_x_i$ and $t_x_i+1$ are the timestamps of the corresponding images in $P^1$.

If $t_y_j=t_x_j$ and $t_y_i=t_x_i$, then the image pairs are perfectly aligned and $D_T(x_i , x_i+1) = 0$. The potential $(x_i,x_i+1)$ can then be defined similarly to :

(x_i,x_i+1) = exp -D_T(x_i, x_i+1)D_T^max(i) where $D_T^max(i)=_x_i,x_i+1 D_T(x_i, x_i+1) $ is the normali -zation term and $$ is a real positive parameter used to weight the temporal distance component.

It is worth mentioning that the potentials $(x_k,y_k)$ and $(x_i,x_i+1)$ are defined so that the objective function in is maximized when the correspondences between photos across the two galleries have both strong location similarity and precise temporal alignment. The contribution to the offset estimation of these two terms can be weighted by setting differently the values of the potentials parameters, namely $, $.

#### Parameter estimation

Starting from a training set of galleries provided with the ground truth related to the synchronization offset, it is possible to estimate the parameters of the model described in the previous subsections. In fact, if $$ is the parameters vector, namely , and is the sequence of visually similar photos between a pair of training galleries given the true offset (which can be obtained by using the stages preceding the MRF model), then the optimal parameters are estimated as follows:

^* &= arg , max_ p(^*|) &= arg , max_ exp -_i_ih_i(^*) _exp -_i_ih_i() where the second equality in is obtained by substituting and into and by exploiting the following relations:

h_1() & _k=1^N_2D_G(x_k,y_k)D_G^max(k) h_2() & _i=1^N_2-1D_T(x_i,x_i+1)D_T^max(i).

It is worth mentioning that, since the objective in is convex, the optimal parameters vector can be estimated through standard approaches to convex optimization like the gradient descent algorithm. Another important aspect is that the model can be easily integrated with other types of features when available, including textual tags or data crawled from social networks. The wider the set of features, the more robust the model can be in estimating the offset. 

#### Offset estimation

After the parameters of the potentials are estimated, the offset is found by computing the optimal sequence of states over the set $X$, namely finding:

_max &= arg , max_ p(|) &= arg , max_ _i (x_i,x_i+1)_k(x_k,y_k) where the second equality holds since the normalization constant $Z$ in does not affect the maximization. The expression above can be solved efficiently through exact inference thanks to the tree-structured shape of our graphical model. In particular, the max-sum algorithm is adopted: firstly, the Markov network has to be converted into an equivalent factor graph; secondly, messages are propagated from the leaves to the root, which can be chosen arbitrarily, and finally the maximization is performed. Fig. shows the exact flow of messages heading towards the root $x_N_2$, highlighted by blue arrows. 

By following the approach in {{cite key="bishop2006pattern" text="bishop2006pattern"}} and by introducing $_a b$ as the message propagating from a generic point $a$ of the graph to any other point $b$, it is possible to define the complete set of messages in the following way:

_y_k(x_k,y_k)(y_k) & 0 _(x_k,y_k) x_k(x_k) &((x_k,y_k)) _x_i(x_i,x_i+1)(x_i) &_(x_i-1,x_i) x_i(x_i)+ & +_(x_i,y_i) x_i(x_i) _(x_i-1,x_i) x_i(x_i) &((x_i-1,x_i))+ & +_x_i-1(x_i-1,x_i)(x_i-1)

where $k=1,,N_2$ and $i=1,,N_2-1$.

Once all messages arrive to the root $x_N_2$, the best state, and consequently the best offset, is computed through the maximization:

x_N_2^max=& ,_x_N_2 ((x_N_2,y_N_2))+ & +_(x_N_2-1,x_N_2) x_N_2(x_N_2) .

## Experimental Results

In this section we present our experimental results. In we describe the datasets and the evaluation procedure we adopt. In we investigate the impact of different approaches used to identify the most similar images between different galleries and the impact of features extracted from different layers of the GoogLeNet DCNN used to assess visual similarity. Subsequently, in we evaluate the effectiveness of the proposed method and compare it to state-of-the-art methods from the literature. Finally, in we discuss time complexity and storage requirements of the proposed method.

### Datasets and Evaluation Framework

For the experimental validation of the proposed methods we employ the two datasets of the MediaEval 2014 SEM task {{cite key="conci:sem" text="conci:sem"}}, consisting of photos from various users taken during two Olympic Games events, and two datasets of the MedialEval 2015 SEM task {{cite key="sem15_overview" text="sem15_overview"}}, consisting of photos from an exhibition and a cycling event, for a total of four different datasets. All photos for each of these datasets are organized in galleries (each gallery captured using a single device) and come with timestamps, which are consistent within each gallery but may have considerable temporal offsets across different galleries. Furthermore, some galleries include geo-location information, while others do not. We strictly followed the experimental setup and evaluation procedure of the MediaEval SEM tasks, making our results directly comparable to the results reported by the tasks participants.

The first test dataset, *Vancouver*, is about the Winter Olympics Games held in 2010, consisting of 1351 photos arranged in 35 galleries, while the second, *London*, is about the Olympic Games held in 2012 and consists of 2124 photos arranged in 37 galleries. The third dataset concerns the famous exhibition held every year in California for music merchants (*NAMM15*), consisting of 420 images and 32 videos, split into 19 galleries with each user gallery containing a variable number of media. In the context of this work we deal only with the images included in the dataset, for simplicity (but our algorithm can be easily extended to take into account videos files as well). Finally, the fourth dataset is related to the Tour de France event held in 2014 (*TDF14*). The dataset is split into 33 galleries and covers the entire competition. As part of the adopted experimental setup, in all datasets the first gallery is considered as the reference one. Table summarizes the four datasets that we use.

As far as the evaluation metrics are concerned, we have adopted the *precision* and *accuracy* to assess the quality in synchronization, as defined in {{cite key="conci:sem" text="conci:sem"}}, and briefly reported hereafter for convenience.

**1) Precision** ($P$) corresponds to the ratio between the number of synchronized galleries ($M_syn$), and the total number of galleries ($M - 1$, excluding the reference gallery) in the dataset. A gallery is considered to be synchronized if the difference between the estimated timestamps of its photos and the corresponding ground truth is lower than a maximum accepted temporal offset ($maxError$). The value of $maxError$ is set to $1800$ seconds as per the guidelines in {{cite key="conci:sem" text="conci:sem"}}. The Precision measure is defined as:

P = M_synM-1.

**2) Accuracy** ($A$) is the average temporal offset calculated over the synchronized galleries, normalized with respect to the maximum accepted temporal offset ($maxError$). The synchronization error for gallery $P^i$ with respect to the reference gallery $r$ is defined as $ E_ir = | T_ir - T_ir^* |$, where $ T_ir$ and $ T_ir^*$ are the offset between gallery $i$ and gallery $r$ obtained from the method and the ground truth, respectively. Thus, the Accuracy measure is defined as: 

A = 1 - _i=1^M_syn E_irM_syn .

**3) Harmonic mean** ($H$). We combine the aforementioned measures according to: 

H = (2 ! ! P ! ! A)/(P ! + ! A).

In the subsequent experiments, we also report the average and standard deviation of each of the aforementioned evaluation metrics, across the four datasets used.

### Impact of Different Design Choices

In order to understand the impact of different approaches for constructing the galleries graph, as discussed in , we conducted experiments on:

 The different DCNN layers to extract features from ("loss3/classifier", "conv2/norm2", "inception3a/output", "inception4a/output" and "inception5a/output"), as well as their combination by means of late fusion,
 The two alternative approaches for identifying the most similar images per gallery pair (*exact*, *coverage*).

The results are shown in Table , where we report the synchronization precision and accuracy for each dataset, as well as the averages across all datasets for all three metrics defined in Section (precision, accuracy, harmonic mean). The best results for each column of this table are shown in bold. According to these results, the "loss3/classifier" layer's features exhibit the worst performance, since this kind of features assesses the purely semantic (rather than visual) similarity of images. In contrast, the best overall results are achieved when using the "inception3a/output" layer's features and the *exact* approach: the harmonic mean reaches $81.7 ### Comparison with the State-of-the-Art

We compare the proposed method against the most relevant approaches of the literature {{cite key="broilo:icip" text="broilo:icip"}} {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}} {{cite key="semJRS" text="semJRS"}} {{cite key="apostolidis2014certh" text="apostolidis2014certh"}} {{cite key="sem15jrs" text="sem15jrs"}} {{cite key="sem15certh" text="sem15certh"}} and also against the preliminary works {{cite key="semMRF" text="semMRF"}} {{cite key="huevent15apo" text="huevent15apo"}} that the proposed method is based on. To demonstrate the superiority of the MRF-based technique for the calculation of the galleries' offsets, we also include in the comparison: i) a modified version of our earlier method of {{cite key="huevent15apo" text="huevent15apo"}} using the DCNN-based features; ii) a similarly modified version of {{cite key="semMRF" text="semMRF"}}; iii) a straightforward combination (cascade) of {{cite key="huevent15apo" text="huevent15apo"}} and {{cite key="semMRF" text="semMRF"}}, in which the MST-based procedure of {{cite key="huevent15apo" text="huevent15apo"}} is replaced by the original MRF-based method of {{cite key="semMRF" text="semMRF"}} in order to estimate the temporal offsets.
For the literature works that reported results of different variants of the algorithm, we include in Table only the best results. 
As already mentioned, we strictly followed the experimental setup of the MediaEval SEM task and used the provided datasets and ground truth annotations to compare directly with the works of {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}} {{cite key="apostolidis2014certh" text="apostolidis2014certh"}} {{cite key="semJRS" text="semJRS"}} {{cite key="sem15jrs" text="sem15jrs"}} {{cite key="sem15certh" text="sem15certh"}}. To compare with {{cite key="broilo:icip" text="broilo:icip"}}, we re-implemented the method and tested it under the same experimental setup. For methods {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}} {{cite key="semJRS" text="semJRS"}} {{cite key="sem15jrs" text="sem15jrs"}} we report the published results; thus, for {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}} {{cite key="semJRS" text="semJRS"}} we report the results for the *Vancouver* and *London* datasets, while for {{cite key="sem15jrs" text="sem15jrs"}}, we report the results for the *NAMM15* and *TDF14* datasets. The best results for each column in this table are shown in bold.

 According to these results, the proposed method achieves the best precision in almost all datasets and outperforms on average all other approaches in the literature ({{cite key="broilo:icip" text="broilo:icip"}} {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}} {{cite key="apostolidis2014certh" text="apostolidis2014certh"}} {{cite key="semJRS" text="semJRS"}} {{cite key="sem15jrs" text="sem15jrs"}} {{cite key="sem15certh" text="sem15certh"}}). Regarding accuracy, {{cite key="semJRS" text="semJRS"}} scored the best accuracy in the *London* dataset but managed to synchronize a very small portion of the galleries. The same holds for the method of {{cite key="sem15jrs" text="sem15jrs"}} and the *TDF14* dataset. Jointly considering precision and accuracy, by calculating the harmonic mean measure across all datasets (last column of Table ), reveals that the proposed method performs the best in comparison to all literature works, by a large margin.

 Concerning {{cite key="semMRF" text="semMRF"}}, the proposed method significantly outperforms it, primarily due to {{cite key="semMRF" text="semMRF"}} managing to synchronize only a small number of galleries (precision ranging from $15.6 The straightforward combination of our preliminary methods {{cite key="huevent15apo" text="huevent15apo"}} and {{cite key="semMRF" text="semMRF"}} performs poorly, especially in terms of precision, which means that only few galleries are correctly synchronized. This is mainly due to the fact that {{cite key="semMRF" text="semMRF"}} relies on the assumption that all galleries must have a considerable overlap with the reference gallery (i.e., there should be several links from the reference to all other galleries). It is clear that when straightforwardly combining {{cite key="huevent15apo" text="huevent15apo"}} and {{cite key="semMRF" text="semMRF"}}, there is no guarantee that a reasonably high number of links (or even at least one link) will be obtained for each pair of galleries. Due to this lack of links, the offset error propagated along the graph is higher than using our proposed approach, and the number of galleries correctly synchronized is very low.

A qualitative example of the temporal synchronization achieved by the proposed method is shown, for a small subset of photos from the *Vancouver* dataset, in Fig. .

### Computational Complexity Concerns

In this subsection, we derive the time and storage complexi -ty required by our algorithm. To simplify the analysis without loosing generality, we assume that all galleries have the same number of photos, namely $$.$$ can be regarded as the average number of photos per gallery, if one wants to relax this assumption. Therefore, the total number of photos is $n=k$.

For simplicity, in the subsequent tables and discussion we use the following notation for the different stages of the proposed method's pipeline:

 **FE**: Feature extraction (Section )
 **SIM**: Construction of the visual similarity matrix of all images (Section )
 **GL**: Identification of the most similar photos between different galleries (Section )
 **GC**: Construction of the galleries graph (Section )
 **MST**: Finding of the MST in the galleries graph (Section ) 
 **MRF**: Calculation of the temporal offsets using MRF (Section )

In Table we report the time needed (in seconds) for each of the aforementioned stages, on a Windows 7 64-bit machine with Intel i7 processor and 16GB of RAM.

Concerning time and space complexity (Table ), it is easy to derive the worst case for the **FE**, **SIM**, **GL** and **GC** stages. Regarding the computation of the MST of the galleries graph (**MST** stage), we consider that: if $E$ is the number of edges and $V$ is the number of vertices in a graph, the Kruskal algorithm, which we employ is known to run in $O(E)$ time. Since, in our case $V=k$ and $E k^2$ the time complexity is $O()$. The storage complexity of this stage is $O(k)$, since in the worst case one needs to hold all vertices (galleries) in the queue. In the **MRF** stage, inference is performed through the max-sum algorithm described in . Also in this case it is worth noting that the number of possible states/offsets for $$ is at most $=^2$, but this number tends to be smaller when good matches across galleries are found. Similarly to {{cite key="bishop2006pattern" text="bishop2006pattern"}}, one can easily derive the time and storage complexities of the max-sum algorithm for our graphical model, namely $O((-1))$ and $O()$, respectively. 

We notice from the data reported in Table that the **SIM** stage exhibits the highest complexity if the number of users is large. Especially if the number of photos increases significantly the pairwise photo comparisons stage could consume considerable computational resource. However, the complexity of this stage can be reduced by using known data indexing schemes, such as Locality Sensitive Hashing and KD-trees, to avoid computing the similarities for all $n^2$ possible pairs of photos. The **MRF** stage is more computationally expensive in case of very large photo collections. 

Nevertheless, it is clear from our empirical time measurements (Table ), that even stages with relatively high complexity have very short running times in practice.

## Conclusions

In this paper we presented a method addressing the pro -blem of synchronizing multiple photo galleries. 
The proposed approach exploits Deep Convolutional Neural Network features to measure photo similarity; subsequently, similar photos are used to define a graph of galleries, and finally each pair of galleries in the graph is synchronized using a probabilistic graphical model.

Extensive experiments on four benchmark datasets documented the merit of the proposed method, which achieves very good synchronization precision and accuracy and outperforms the state of the art.

## Bibliography

- {{cite key="survey" text="survey"}}  ().
- {{cite key="clust1" text="clust1"}}  ().
- {{cite key="sum1" text="sum1"}}  ().
- {{cite key="sum2" text="sum2"}}  ().
- {{cite key="vis1" text="vis1"}}  ().
- {{cite key="event1" text="event1"}}  ().
- {{cite key="vid2" text="vid2"}}  ().
- {{cite key="rosani" text="rosani"}}  ().
- {{cite key="person1" text="person1"}}  ().
- {{cite key="person2" text="person2"}}  ().
- {{cite key="refine1" text="refine1"}}  ().
- {{cite key="ann4" text="ann4"}}  ().
- {{cite key="sinha2009personal" text="sinha2009personal"}}  ().
- {{cite key="rabbath2011automatic" text="rabbath2011automatic"}}  ().
- {{cite key="pigeau2003spatio" text="pigeau2003spatio"}}  ().
- {{cite key="kim2014reconstructing" text="kim2014reconstructing"}}  ().
- {{cite key="kim2014joint" text="kim2014joint"}}  ().
- {{cite key="kim2015joint" text="kim2015joint"}}  ().
- {{cite key="moses2013space" text="moses2013space"}}  ().
- {{cite key="suematsu2012time" text="suematsu2012time"}}  ().
- {{cite key="kim2013jointly" text="kim2013jointly"}}  ().
- {{cite key="broilo:icip" text="broilo:icip"}}  ().
- {{cite key="yang2012photo" text="yang2012photo"}}  ().
- {{cite key="oliva2001modeling" text="oliva2001modeling"}}  ().
- {{cite key="wang2010locality" text="wang2010locality"}}  ().
- {{cite key="mfc" text="mfc"}}  ().
- {{cite key="conci:sem" text="conci:sem"}}  ().
- {{cite key="sem15_overview" text="sem15_overview"}}  ().
- {{cite key="zaharieva2014multimodal" text="zaharieva2014multimodal"}}  ().
- {{cite key="messing2001mpeg" text="messing2001mpeg"}}  ().
- {{cite key="apostolidis2014certh" text="apostolidis2014certh"}}  ().
- {{cite key="semJRS" text="semJRS"}}  ().
- {{cite key="sem15jrs" text="sem15jrs"}}  ().
- {{cite key="semMRF" text="semMRF"}}  ().
- {{cite key="sem15certh" text="sem15certh"}}  ().
- {{cite key="huevent15apo" text="huevent15apo"}}  ().
- {{cite key="new_lin_shot" text="new_lin_shot"}}  ().
- {{cite key="new_lin_scene" text="new_lin_scene"}}  ().
- {{cite key="zagoruyko2015learning" text="zagoruyko2015learning"}}  ().
- {{cite key="ng2015exploiting" text="ng2015exploiting"}}  ().
- {{cite key="xie2015image" text="xie2015image"}}  ().
- {{cite key="new_lin_deep_hash" text="new_lin_deep_hash"}}  ().
- {{cite key="song2015rank" text="song2015rank"}}  ().
- {{cite key="song2015top" text="song2015top"}}  ().
- {{cite key="googlenet" text="googlenet"}}  ().
- {{cite key="caffe" text="caffe"}}  ().
- {{cite key="vlad" text="vlad"}}  ().
- {{cite key="vlad_norms" text="vlad_norms"}}  ().
- {{cite key="tappen2003comparison" text="tappen2003comparison"}}  ().
- {{cite key="xu2012improved" text="xu2012improved"}}  ().
- {{cite key="hochbaum2001efficient" text="hochbaum2001efficient"}}  ().
- {{cite key="ghahramani2000variational" text="ghahramani2000variational"}}  ().
- {{cite key="hirschberg1975linear" text="hirschberg1975linear"}}  ().
- {{cite key="ojala1994performance" text="ojala1994performance"}}  ().
- {{cite key="bishop2006pattern" text="bishop2006pattern"}}  ().
