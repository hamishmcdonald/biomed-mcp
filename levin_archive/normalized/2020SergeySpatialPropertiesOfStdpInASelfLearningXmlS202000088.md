---
title: "Spatial Properties of STDP in a Self-Learning Spiking Neural Network Enable Controlling a Mobile Robot"
year: "2020"
doi: "10.3389/fnins.2020.00088"
source_format: "xml"
source_path: "levin_archive/papers/2020SergeySpatialPropertiesOfStdpInASelfLearning.xml"
quality: "ok"
quality_reasons: ""
---

# Spatial Properties of STDP in a Self-Learning Spiking Neural Network Enable Controlling a Mobile Robot

## Abstract

Development of spiking neural networks (SNNs) controlling mobile robots is one of the modern challenges in computational neuroscience and artificial intelligence. Such networks, being replicas of biological ones, are expected to have a higher computational potential than traditional artificial neural networks (ANNs). The critical problem is in the design of robust learning algorithms aimed at building a “living computer” based on SNNs. Here, we propose a simple SNN equipped with a Hebbian rule in the form of spike-timing-dependent plasticity (STDP). The SNN implements associative learning by exploiting the spatial properties of STDP. We show that a LEGO robot controlled by the SNN can exhibit classical and operant conditioning. Competition of spike-conducting pathways in the SNN plays a fundamental role in establishing associations of neural connections. It replaces the irrelevant associations by new ones in response to a change in stimuli. Thus, the robot gets the ability to relearn when the environment changes. The proposed SNN and the stimulation protocol can be further enhanced and tested in developing neuronal cultures, and also admit the use of memristive devices for hardware implementation.

## Introduction

The adoption of brain-inspired spiking neural networks (SNNs) constitutes a relatively novel paradigm in neural computations with high potential, yet not fully discovered. One of the most intriguing and promising experimental illustrations of SNNs was the development of robots controlled by biological neurons, the so-called neuroanimates, proposed at the end of the XX century and currently attracting much attention ({{cite key="B36" text="B36"}}; {{cite key="B46" text="Potter S. M., 1997"}}; {{cite key="B47" doi="10.1162/106454600300103656" pmid="11348584" text="B47"}}; {{cite key="B20" doi="10.1016/S0303-2647(02)00067-9" pmid="12459288" text="B20"}}; {{cite key="B41" doi="10.1177/1535370214537738" pmid="24912505" text="B41"}}; {{cite key="B7" doi="10.1152/jn.00575.2016" pmid="28031399" text="B7"}}). In those experiments, neural networks self-organized in dissociated neuronal cultures, which was suggested to be used as a decision-making element in robotic systems. In the earlier 1990s, Meyer and Wilson introduced the term an animat, as a composition of words “animal” and “automat,” referring to a robot exhibiting the behavior of an animal ({{cite key="B36" text="B36"}}). Later, several research groups developed prototypes of hybrid systems composed of a robot controlled by a living neural network. The main idea was to achieve adaptive learning in biological SNNs with a real physical embodiment.

Learning is inevitably linked with the interaction of an agent with its environment. Therefore, to implement learning *in vitro*, a neural network should be equipped with a “body” interacting with the environment. The first neuroanimat was proposed by Mussa-Ivaldi’s group ({{cite key="B47" doi="10.1162/106454600300103656" pmid="11348584" text="B47"}}). To control a tiny wheeled robot Khepera, they used electric potentials recorded from brain slices of the sea lamprey fed by signals from light sensors. Almost in parallel with this study, {{cite key="B46" text="Potter S. M., 1997"}} suggested connecting a neuronal culture grown on a multielectrode array (MEA) to animate a roving robot ({{cite key="B9" doi="10.1023/a:1012407611130" pmid="18584059" text="B9"}}). They succeeded in constructing a virtual neuroanimat capable of moving in the desired direction within 60° corridor after 2 h of “training” with a success rate of 80% ({{cite key="B1" doi="10.1088/1741-2560/5/3/004" pmid="18714127" text="B1"}}). {{cite key="B49" doi="10.1371/journal.pcbi.1000228" pmid="19023409" text="B49"}} used ultrasonic sensors detecting the presence of an obstacle in the trajectory of a neuroanimat by stimulating a neuronal culture, which, in turn, controlled the movement. Obstacles located on the right or left side provoked population bursts with different spiking signatures. Then, a computer algorithm detected and classified the population bursts and moved the robot in the corresponding direction.

Despite extensive experimental studies conducted over the last decades, the high computational potential of SNNs has not been really achieved. The main problem faced by the researchers building “living computers” is the absence of robust learning algorithms. Unlike the backpropagation algorithm ({{cite key="B48" doi="10.1038/323533a0" text="B48"}}) and deep learning approaches ({{cite key="B28" doi="10.1109/5.726791" text="B28"}}), which revolutionized artificial neural networks (ANNs), SNNs still lack similar methodology. In a more general context, the learning principles of biological neural networks are not explored up to the level sufficient for designing engineering solutions ({{cite key="B15" doi="10.1016/j.plrev.2018.09.005" pmid="30366739" text="B15"}}). Several attempts were made to adapt the backpropagation algorithm and its variations to SNNs ({{cite key="B17" text="Hong S., 2010"}}; {{cite key="B60" doi="10.1016/j.neunet.2013.02.003" pmid="23500504" text="B60"}}). Within this approach, an ANN is subject to learning, and then the obtained weights are transferred with some limitations to a similar SNN ({{cite key="B12" doi="10.1073/pnas.1604850113" pmid="27651489" text="B12"}}). However, SNNs trained in such a way usually do not achieve a level of accuracy similar to their ANN counterparts. This can be explained both by the formulation of the recognition problem and by the nature of the tests ({{cite key="B53" doi="10.1016/j.neunet.2018.12.002" pmid="30682710" text="B53"}}).

One of the intriguing brain features is the ability to associative learning. It is based on synaptic plasticity, most likely of a Hebbian type ({{cite key="B16" text="B16"}}). A classic example of associative learning is Pavlovian conditioning ({{cite key="B42" doi="10.5214/ans.0972-7531.1017309" pmid="25205891" text="B42"}}). Generally, it binds a conditional stimulus (CS) with an unconditional stimulus (US). The US always evokes a response in the nervous system, whereas the CS initially does not. After several presentations of the US and CS together, the nervous system starts responding to the CS alone. Hebbian associative learning can be extremely efficient, given that the neural input dimension is high enough ({{cite key="B15" doi="10.1016/j.plrev.2018.09.005" pmid="30366739" text="B15"}}; {{cite key="B55" doi="10.1007/s11538-018-0415-5" pmid="29556797" text="B55"}}). Experimentally, associative learning is often achieved in the form of operant or instrumental conditioning, which is characterized by the presentation of stimuli to an animal depending on its behavior ({{cite key="B42" doi="10.5214/ans.0972-7531.1017309" pmid="25205891" text="B42"}}; {{cite key="B19" text="B19"}}; {{cite key="B8" text="B8"}}).

There are several approaches to implement associative learning in mathematical models. One is to incorporate US and CS events as spiking waves or patches of activity propagating in neural tissue and associate them through a spatiotemporal interaction. Learning underlying such a “spatial computation” can be implemented by using spike-timing-dependent plasticity (STDP) ({{cite key="B14" doi="10.1371/journal.pcbi.1000611" pmid="20019807" text="B14"}}; {{cite key="B40" doi="10.3389/fncom.2014.00079" pmid="25120462" text="B40"}}). The STDP implements the Hebbian rule. In this case, repeated arrival of presynaptic spikes a few milliseconds before the generation of postsynaptic action potentials leads to potentiation of the synapse, whereas the occurrence of presynaptic spikes after postsynaptic ones provokes synaptic depression ({{cite key="B35" doi="10.1126/science.275.5297.213" pmid="8985014" text="B35"}}; {{cite key="B2" doi="10.1523/jneurosci.18-24-10464.1998" pmid="9852584" text="B2"}}; {{cite key="B50" doi="10.1016/S0896-6273(01)00542-6" pmid="11754844" text="B50"}}). A different approach to the conditioning paradigm uses reinforcement learning, e.g. on the basis of an eligibility trace and dopamine modulated STDP ({{cite key="B18" text="B18"}}; {{cite key="B23" doi="10.1093/cercor/bhl152" pmid="17220510" text="B23"}}). Based on this type of plasticity, a robot interacting with humans capable of associating color and touch patterns was recently designed ({{cite key="B5" doi="10.3389/fnbot.2015.00006" pmid="26257639" text="B5"}}). However, this approach is quite complicated and was implemented only in model neural networks.

Many attempts to implement learning features in neuroanimats have been made in cultured neural networks grown *in vitro*. The use of synaptic plasticity as a mechanism of reinforcement or control of functional connections was demonstrated only in the case of relatively simple adaptive changes in the network. It has been suggested that the network homogeneity (e.g. unstructured connectivity) precludes the emergence of more complex forms of learning ({{cite key="B45" doi="10.3389/fncir.2013.00087" pmid="23745105" text="B45"}}, {{cite key="B44" doi="10.1007/s11571-016-9380-6" pmid="27468317" text="B44"}}). Earlier, we proposed an approach to explain the problems of learning in unstructured neural networks by the competition between different pathways conducting excitation to a neuron or set of neurons ({{cite key="B32" doi="10.1051/mmnp/201712409" text="B32"}}; {{cite key="B33" text="B33"}}). Recently, the possibility to structure the network geometry by directing axon growth was demonstrated experimentally ({{cite key="B34" doi="10.1088/1742-6596/643/1/012025" text="B34"}}; {{cite key="B13" doi="10.1038/s41598-017-15506-2" pmid="29142321" text="B13"}}), which opens a new venue to build network architectures *in vitro*.

In this article, we study how spatial or topological properties of STDP can be used to implement associative learning in small SNNs. We show that the competition of spike-conducting pathways in a network plays an essential role in establishing the association of neural connections. In particular, on the network scale, STDP potentiates the shortest neural pathways and depresses alternative longer pathways. It permits replacing irrelevant associations by new ones in response to changes in the structure of external stimuli. We show that a roving robot controlled by an especially designed SNN can exhibit classical and operant conditioning. Application of the shortest-pathway rule allows the robot to relearn sensory-motor skills by rewiring the SNN on the fly when the environment changes. The developed SNN topology and the stimulation protocol can be adapted further for structured neural network cultured *in vitro* and for designing hardware SNNs based on, e.g. memristive plasticity.

## Materials and Methods

## The SNN Model

To simulate the dynamics of a SNN, we adopt the approach described elsewhere ({{cite key="B32" doi="10.1051/mmnp/201712409" text="B32"}}). Briefly, the dynamics of a single neuron is given by {{cite key="B21" doi="10.1109/TNN.2003.820440" pmid="18244602" text="B21"}}:

(1)d⁢vd⁢t=0.04⁢v2+5⁢v+140-u+I⁢(t),(2)d⁢ud⁢t=a⁢(b⁢v-u),where *v* is the membrane potential, *u* is the recovery variable, and *I*(*t*) is the external driving current. If *v* ≥ 30, then *v* ← *c*, *u* ← *u* + *d*, which corresponds to generation of a spike. We set *a* = 0.02, *b* = 0.2, *c* = −65, and *d* = 8. Then, the neuron is silent in the absence of the external drive and generates regular spikes under a constant stimulus, which is a typical behavior of cortical neurons ({{cite key="B21" doi="10.1109/TNN.2003.820440" pmid="18244602" text="B21"}}, {{cite key="B22" doi="10.1109/TNN.2004.832719" pmid="15484883" text="B22"}}). The driving current is given by:

(3)I⁢(t)=ξ⁢(t)+Is⁢y⁢n⁢(t)+Is⁢t⁢m⁢l⁢(t),where *ξ*(*t*) is an uncorrelated zero-mean white Gaussian noise with variance *D*, *I**s**y**n*(*t*) is the synaptic current, and *I**s**t**m**l*(*t*) is the external stimulus. As a stimulus, we use a sequence of square electric pulses of the duration of 3 ms delivered at 10 Hz rate, with the amplitude sufficient to excite the neuron.

The synaptic current is the weighted sum of all synaptic inputs to the neuron:

(4)Is⁢y⁢n⁢(t)=∑jgj⁢wj⁢(t)⁢yj⁢(t),where the sum is taken over all presynaptic neurons, *w**j* is the strength of the synaptic coupling directed from neuron*j*, *g**j* is the scaling factor, in this paper we set them equal to 20 or -20 ({{cite key="B32" doi="10.1051/mmnp/201712409" text="B32"}}) for excitatory and inhibitory neurons, respectively, and *y**j*(*t*) describes the amount of neurotransmitters released by presynaptic neuron *j*.

To model the neurotransmitters, we use Tsodyks-Markram’s model ({{cite key="B54" doi="10.1162/089976698300017502" pmid="9573407" text="B54"}}) that accounts for short-term depression and facilitation. We use this model with the following parameters: the decay constant of postsynaptic currents τ*I* = 10 ms, the recovery time from synaptic depression τ*rec* = 50 ms, the time constant for facilitation τ*f**a**c**i**l* = 1 s.

The dynamics of the synaptic weight *w**ij* of coupling from an excitatory presynaptic neurons *j* to a postsynaptic neuron *i* is governed by the STDP with two local variables ({{cite key="B51" doi="10.1038/78829" pmid="10966623" text="B51"}}; {{cite key="B39" doi="10.1007/s00422-008-0233-1" pmid="18491160" text="B39"}}). Assuming that τ*ij* is the time delay of spike transmission between neurons *j* and *i*, a presynaptic spike fired at time *t**j* and arriving to neuron *i* at *t**j* + τ*i**j* induces a weight decrease proportional to the value of the postsynaptic trace *s**i*. Similarly, a postsynaptic spike at *t**i* induces a weight potentiation proportional to the value of the presynaptic trace *s**j*. The weighting functions obey the multiplicative updating rule ({{cite key="B51" doi="10.1038/78829" pmid="10966623" text="B51"}}; {{cite key="B39" doi="10.1007/s00422-008-0233-1" pmid="18491160" text="B39"}}). Thus, the weight dynamics is given by:

(5)d⁢sid⁢t=-siτS+∑tiδ⁢(t-ti),(6)d⁢sjd⁢t=-sjτS+∑tjδ⁢(t-tj-τi⁢j),(7)d⁢wi⁢jd⁢t=λ⁢[(1-wi⁢j)⁢sj⁢δ⁢(t-ti)-α⁢wi⁢j⁢si⁢δ⁢(t-tj-τi⁢j)],where τ*S* = 10 ms is the time constant of spiking traces, λ = 0.001 is the learning rate, and α = 5 is the asymmetry parameter.

We implemented the SNN model (see below) as custom software NeuroNet developed in QT C++ environment. For the axonal delays, we used τ*ij* = 3 ms for parallel connections and τ*ij* = 4.2 ms for diagonal coupling. The selected delays are proportional to the interneuron distances and thus take into account the network topology. The app supports SNNs with up to 104 neurons. On an Intel® CoreTM i3 processor, the simulation can be performed in real time for a SNN with tens of neurons.

## Mobile Robot and Unconditional Motor Response

We built a robotic platform from a LEGO® NXT Mindstorms® kit. Figure 1A shows the mapping of the robot sensors and motors to the sensory- and motoneurons, respectively. NeuroNet software was used to implement SNNs of different types controlling the robot behavior. Figure 1B illustrates the simplest SNN providing the robot with unconditional responses to touching events (see below). The software was run on a standalone PC connected to the robot controller through a Bluetooth interface.

The robot is equipped with two touch sensors and two ultrasonic sonars (Figure 1C). A sensitive bumper detects touch stimuli (collisions with obstacles) from the left and right side of the robot (Figure 1B). When a touch sensor is on, the corresponding sensory neuron (either N3 or N4) is stimulated by a train of pulses delivered at 10 Hz rate (Figure 1C, top-left panel). Such stimulation models signal processing in the sensory system of animals. The ultrasonic sonars are located above the bumper and are coupled to sensory neurons N1 and N2 (Figure 1C, bottom-left panel). A sonar sensor turns on if the distance to an obstacle is less than 15 cm. Then, the corresponding neuron is stimulated by a train of square pulses delivered at 10 Hz rate.

The SNN controls the robot movements through the activation of motoneurons. Motor neuron N7 produces tonic spiking with the mean frequency *F*, which is mapped simultaneously to the left and right motors. As a result, the robot moves straightforward with the velocity proportional to *F*. Neurons N5 and N6 are coupled to the right and left motors, respectively. The amount of neurotransmitters released by these neurons modulates the rotation velocity of the corresponding motor. When N5 (N6) fires, the right (left) motor slows down (or even rotates backward if, e.g. *F* = 0), and the robot turns to the right (left).

The robot also has three LEDs facilitating its recognition in the arena by a zenithal video camera. Video frames, captured at 29 Hz rate, were analyzed offline. Trajectory tracking was performed by employing a computer vision algorithm implemented in the OpenCV library. Robot detection is based on the fact that the robot image is a high gradient area. The LEDs turn off when a touch sensor is activated, which allows such events to be detected by analyzing the overall glow of the robot image.

The touch sensors mediate US (Figures 1B,C, top). When one of them is activated due to a collision with an obstacle, the corresponding sensory neuron (N3 or N4) starts firing and directly excites a motoneuron (N5 or N6, Figure 1B). As a result, the corresponding motor starts rotating backward, and the robot turns away from the obstacle and thus avoids the negative stimulus (Supplementary Video S1).

The sonars are connected to sensory neurons N1 and N2 and mediate CS. At the beginning of learning, the CS in the form of an approaching obstacle does not evoke any robot’s response. The goal of learning is to associate CS with US to avoid the obstacles in advance without touching them. To provide stimulation of “sensory neurons”, according to the STDP protocol, the stimulating pulses from the touch sensors have a 10-ms delay relative to the sonar pulses (Figure 1C).

## Results

## The Shortest Pathway Rule

Let us consider a pair of unidirectionally coupled neurons driven by periodic stimuli applied to one of them (Figure 2A). Stimuli excite the first neuron, and then the activation propagates along the “chain” to the second cell, which fires, given that the coupling strength *w**21* is strong enough. Then, the presynaptic spikes precede the postsynaptic ones, and, as a result, the weight increases following the STDP rule (the first term in the right-hand side of Eq. 7). Such a situation can be extended into a chain of three or even more neurons (Figure 2B). Thus, STDP increases the corresponding synaptic weights.

However, if we add a new connection from the first neuron to the third one (Figure 2C), the weight dynamics changes crucially. Although all synapses are excitatory, the coupling directed from the second to the third neuron is depressed, while the other two are potentiated. This occurs because the axonal delay via the direct way N1–N3 (τ31, Figure 2C) is significantly shorter than the delay via the pathway N1–N2–N3 (τ321 = τ21 + τ32, Figure 2C). Thus, the first neuron makes fire directly the third one (which is also postsynaptic for *w**32*), and its spikes appear ahead of the spikes coming from the second neuron (presynaptic for *w**32*). Such an inverse sequence (Figure 2D) forces depression of the coupling *w**32* according to the STDP rule (the second term in the right-hand side of Eq. 7). We thus can formulate the shortest pathway rule:

•On the network scale, STDP potentiates the shortest neural pathways and depresses alternative longer pathways.

## SNN Exhibiting Non-trivial Associative Learning

Let us now employ the shortest-pathway rule to implement conditional learning in an SNN. Figure 3A shows a simple SNN consisting of four neurons, which can exhibit associative learning. The SNN receives two types of inputs: CS and US applied to neurons N1 and N3, respectively. To comply with the STDP protocol of paired stimulation, we assume that the US pulses arrive with a delay of 10 ms relative to CS pulses (see also Figure 1C).

At the beginning, the coupling between N1 and N3, *w**31*, is not sufficient to excite N3 through the CS pathway. However, under stimulation, it is potentiated due to the appropriate delay between US and CS. At the same time, the coupling between N2 and N3, *w**32*, is depressed due to the shortest pathway rule. Thus, after learning, we get the network shown in Figure 3B and the CS alone can activate neuron N3 and then the motoneuron. We also note that, similarly, if the CS is applied to N2 instead of N1, then *w**32* will be potentiated, while *w**31* depressed, and we get the same effect of associative learning.

## SNN Driving Robot

The above-discussed SNN (Figure 3) has one motoneuron and hence can drive one motor channel. To process events coming from the right and left sensors of the robot, we need to extend the SNN to account for two motor channels. Thus, we duplicate the SNN shown in Figure 3 but, at the same time, share some of the neurons between two copies of the SNN (Figure 4A). The resulting SNN contains four sensory neurons (N1, N2 for CS and N3, N4 for US, Figure 4A) and two motoneurons N5, N6 modulating the rotation velocities of the left and right motors, respectively (see also Figure 1). Neurons N3 and N4 are mutually inhibitory coupled with fixed synaptic weights (*w*34 = *w*43 = 1).

The pair of neurons receiving CS (N1, N2) can be connected to the pair of sonars in an arbitrary order (left–right or right–left). Depending on the connection, there can be two types of associations between the stimuli and motors: either with strong “parallel” (PA) or strong “diagonal” (DA) pathways (Figure 4B). Such freedom ensures that there is no *a priori* chosen structure in the complete SNN. Instead, the SNN adapts to the stimuli coming from the environment. Thus, the mutual exchange of the CS sources can simulate a situation with a change in the environment, which should induce relearning in the SNN and adaptation to novel conditions. Note that the bidirectional coupling between neurons N1 and N2 plays a fundamental role by providing synaptic competition while training couplings to neurons N3 and N4.

## Classical or Pavlovian Conditioning

To implement Pavlovian (classical) conditioning, let us, for a moment, deactivate neuron N7 responsible for forward movement. If an object approaches the robot from one side, the corresponding touch sensor is activated, and we get an unconditional response (Figure 4C and Supplementary Video S1). At the same time, the corresponding sonar is also triggered on, and paired trains of stimuli innervate sensory neurons with a time delay of 10 ms.

We repeated such a stimulation alternately on the left and right sides of the robot. This protocol led to the potentiation of two associations for the left and right sides. Five stimulating cycles applied to the right and left sides were sufficient to achieve robust learning. After switching the connections of the sonars between sensory neurons N1 and N2, the SNN was able to relearn the associations (i.e. to switch between PA and DA, Figure 4B) after about 10–15 stimulus cycles.

In practice, to avoid obstacles successfully, the robot should gain high selectivity of the right and left channels. Then, in the presence of an obstacle on the left side, neuron N5 fires while neuron N6 is silent, which occurs in part due to inhibitory connections between neurons N3 and N4. Experimentally, the channel selectivity can be monitored by measuring the ratio of synaptic weights of “parallel” and “diagonal” connections:

(8)wP=(w31+w42)/2,wD=(w41+w32)/2.Figure 4D shows the dynamics of these connections when simulating classical conditioning. Note that in the case of PA, the parallel connection *w**P* is potentiated, while the diagonal connection *w**D* is depressed. This happens due to simultaneous potentiation/depression of the pairs (*w*31,*w*42) and (*w*41,*w*32), according to the shortest pathway rule. After switching the CS inputs (Figure 4D, DA arrow), the opposite effect is observed, which leads to relearning in the SNN.

To achieve a high learning rate, our experiments show that the SNN should satisfy the following conditions:

Intermediate noise variance (*D* = 5.5 in experiments).

Bidirectional coupling between CS neurons (N1 and N2, Figure 4A).

Couplings between CS and US neurons are STDP-driven.

Inhibitory connections between US neurons (N3 and N4, Figure 4A).

Condition (1) agrees with our previous findings showing that the network rearrangement under stimulation takes place in a certain interval of the noise intensity ({{cite key="B32" doi="10.1051/mmnp/201712409" text="B32"}}). At low noise intensity, the neuronal activation may not reach the level necessary for STDP-ordered pre and post-synaptic spiking. At high noise intensity, random STDP events dominate and break learning (see Supplementary Figure S1). Condition (2) expresses competition between the synapses involved in the associations increasing the SNN selectivity. Thus, competition plays a positive role in learning, unlike the case study reported previously ({{cite key="B33" text="B33"}}). Condition (3) implies a reduction of the SNN selectivity due to a negative effect that STDP can have on the synaptic couplings between CS neurons (*w**21* and *w**12*). Condition (4) leads to competition between neurons “for the right” to be activated and, as a result, to an increase in the selectivity of the connections of the right and left channels.

## Operant or Instrumental Conditioning

Animals learn behaviors through active interaction with the environment. To model such natural learning, we use operant (or instrumental) conditioning. To implement it, we activated motoneuron N7 (Figures 1B,C) responsible for forward movement and introduced the robot in an arena with several obstacles (Figure 5A).

In the beginning, the robot could avoid obstacles only after touching them due to US (Figure 5A). Then, learning progressively established associations between approaching obstacles (sonars, CS) and touching events (US). Thus, the robot learned to avoid obstacles in advance, without touching them (Figure 5B and Supplementary Videos S2, S3). We then switched sonars. Similarly to classical conditioning, the robot was able to relearn the associations (Figure 5C, PA arrow).

The learning rate depends on the total time of activation of the touch sensors. In turn, this time depends on the configuration of the arena, i.e. the arena size and the number of obstacles. In the Morris water maze (Figure 5A, 1 m2), learning takes about 2 min. In a larger room (50 m2) with a few obstacles, the learning time increases to 10–20 min. Relearning takes about twice a longer time.

In the operant conditioning, the SNN selectivity did not reach the value achieved in classical conditioning (compare Figures 4D, 5C). It occurs due to the fact that in the arena, the robot can approach objects in front. In this case, both sonars detect them, which leads to a simultaneous generation of stimuli on the left and right sides and competition between two connections from the same sensory neuron. Technical constraints, such as a narrow sensing angle of the sonars, also affect the correct implementation of the obstacle-avoidance task negatively. All these factors diminish the learning quality. Therefore, the robot sometimes collides with obstacles. Thus, in a real environment, learning does not reach 100% collision avoidance.

## Discussion

Competition is a universal paradigm well-extended both in neurophysiology, e.g. in the form of lateral inhibition ({{cite key="B24" text="B24"}}) and the ANN studies, e.g. in the form of competitive learning in Kohonen networks ({{cite key="B26" doi="10.1007/bf00337288" text="B26"}}) or imitation learning ({{cite key="B4" doi="10.1103/PhysRevE.97.052308" pmid="29906958" text="B4"}}). In this work, we have proposed an SNN model implementing associative learning through an STDP protocol and temporal coding of sensory stimuli. To achieve successful learning, the SNN makes use of two mechanisms of competition. The first type is neuronal competition, i.e. different neurons compete to be the first to get excited. In our case, this mechanism was provided by inhibitory connections between US neurons.

The second type of mechanism is synaptic competition; i.e. different synaptic inputs to a single neuron compete to be the one exciting the neuron. This mechanism has been less addressed in the literature on learning. Earlier, it was shown that in unstructured networks, synaptic competition leads to negative consequences for learning ({{cite key="B32" doi="10.1051/mmnp/201712409" text="B32"}}; {{cite key="B33" text="B33"}}). We have shown that the proposed structured architecture of the SNN, together with synaptic competition implementing the STDP-mediated rule of the shortest pathway, can ensure learning. We also note that the proposed mechanism of synaptic competition works well in the case of temporal coding of stimuli. Stimulus coding by the firing rate may require the development of a different approach. For example, in our recent study ({{cite key="B31" doi="10.3390/s20020500" pmid="31963143" text="B31"}}), we implemented synaptic competition using synaptic forgetting, depending on the activity of the postsynaptic neuron. This allowed performing a mixed type of coding (temporal and rate) in the problem of recognition of electromyographic signals.

To test the SNN, we used it for controlling a mobile robot. We have shown that indeed, the robot exhibits successful learning at the behavioral level in the form of classical and operant conditioning. During navigation in an arena, the SNN self-organizes in such a way that after learning, the robot avoids obstacles without collisions, relying on CS only. Moreover, it can also relearn if the connection of CS sensors is switched between the corresponding sensory neurons, and a network rewiring, widely observed in biological neural networks, is required ({{cite key="B3" doi="10.1016/j.cnsns.2019.105065" text="B3"}}). The mechanism of relearning can be considered as a model of the animals’ ability to adapt to changes in the environment. In the SNN, it is possible due to synaptic competition. Our experiments have also shown that learning is robust. The robot can operate in environments of different sizes and with varying densities of obstacles.

The proposed SNN implements a model with two associations: left and right sensors “coupled” to the right and left turns. In general, such associative learning can be extended to multiple inputs and outputs. Thus, the proposed architecture can be considered as a perceptron composed of spiking neurons with two inputs and two outputs, where logical 1 or 0 at an input corresponds to the presence or absence of a CS, respectively. Then, the US provides a learning mechanism on how to excite the target neuron in the output layer, i.e. how to obtain the desired output. Thus, we get a simple mechanism for supervised learning, i.e. a replacement of the backpropagation algorithm for SNNs. However, the question of how many neurons such a spiking perceptron can contain and, hence, how many classes can be discriminated in this way requires additional studies.

We note that the parameters of sensory stimuli play a crucial role in the learning of behaviors. For example, longer delays between stimuli or their inverse order (CS after US) can impair learning. In this sense, the temporal coding in SNNs requires fine-tuning of the neuronal circuits and maybe not robust. The rate coding using, e.g. the triplet-based STDP rule ({{cite key="B43" doi="10.1523/JNEUROSCI.1425-06.2006" pmid="16988038" text="B43"}}), voltage-based STDP with homeostasis ({{cite key="B6" doi="10.1038/nn.2479" pmid="20098420" text="B6"}}), or STDP together with BCM rule ({{cite key="B56" text="Wade J. J., 2008"}}; {{cite key="B30" doi="10.1109/TNNLS.2018.2854291" pmid="30072349" text="B30"}}) is likely to increase the reliability of robot control. However, in this case, we may end up with a mixed type of coding (temporal and rate).

Due to structural simplicity, the proposed SNN and the learning algorithm admit a hardware implementation by, e.g. using memristors, which are adaptive circuit elements with memory. Memristors change their resistance depending on the history of electrical stimulation ({{cite key="B57" doi="10.1063/1.5042281" text="B57"}}). Since the first experiments and simulations ({{cite key="B29" doi="10.3389/fnins.2011.00026" pmid="21442012" text="B29"}}), significant progress has been achieved in the implementation of excitatory and inhibitory STDP by using resistive-switching devices (RRAM), which are a particular class of memristors with two-terminal metal–insulator–metal structure. Although most of STDP demonstrations still rely on a time overlap of pre- and postsynaptic spikes ({{cite key="B61" doi="10.1109/TED.2011.2147791" text="B61"}}; {{cite key="B27" doi="10.1088/0957-4484/24/38/382001" pmid="23999572" text="B27"}}; {{cite key="B11" doi="10.1016/j.mee.2019.110988" text="B11"}}), the rich internal dynamics of higher-order memristive devices related to multi-time-scale microscopic transport phenomena provides timing- and frequency-dependent plasticity in response to non-overlapping input signals in a biorealistic fashion ({{cite key="B10" doi="10.1002/adfm.201501427" text="B10"}}; {{cite key="B25" doi="10.1021/acs.nanolett.5b00697" pmid="25710872" text="B25"}}). Memristive plasticity can be realized at different time scales, in particular with STDP windows of the order of microseconds ({{cite key="B25" doi="10.1021/acs.nanolett.5b00697" pmid="25710872" text="B25"}}), which is essential for the development of fast spike encoding systems.

Upon reaching the technology maturity, arrays of memristive synapses offer unique scalability being integrated with CMOS layers and showing spatiotemporal functions ({{cite key="B58" doi="10.1126/sciadv.aat4752" pmid="30214936" text="B58"}}), as well as combined with artificial memristive neurons ({{cite key="B59" doi="10.1038/s41928-018-0023-2" text="B59"}}) within a single network. Simple spiking architectures of Pavlov’s dog association have been proposed on memristors ({{cite key="B62" doi="10.1002/adfm.201200244" text="B62"}}; {{cite key="B37" text="Milo V., 2017"}}; {{cite key="B52" doi="10.1038/s41598-017-00849-7" pmid="28386075" text="B52"}}; {{cite key="B38" doi="10.1038/s41598-019-47263-9" pmid="31346245" text="B38"}}). However, more sophisticated architectures are required to reproduce different types of associative learning to be adopted in advanced robotic systems. We anticipate that, soon, artificial neurons can be realized on the CMOS architecture, whereas the STDP can be implemented by incorporating memristors ({{cite key="B11" doi="10.1016/j.mee.2019.110988" text="B11"}}). It seems convenient to have paired micro-scaled memristive devices to reproduce bipolar synaptic weights. They can be mounted in a standard package for easier integration into the SNN circuits.

Finally, we also foresee that the provided architecture can be implemented in biological neural networks grown in neuronal cultures *in vitro.* Modern technology of microfluidic channels permits building different network architectures ({{cite key="B13" doi="10.1038/s41598-017-15506-2" pmid="29142321" text="B13"}}). On the one hand, such a living SNN could verify if our understanding of the learning mechanism at the cell level is correct. From the other side, biological neurons have a much higher level of flexibility mediated by different molecular mechanisms that may shed light on how learning and sensory-motor control are organized in nature.

## Data Availability Statement

The datasets generated for this study are available on request to the corresponding author.

## Author Contributions

SL, VM, and VK conceived and designed the research. SL developed the NeuroNet software, designed the robot configuration, and implemented the control of the robot by SNN. SL and MS carried out experiments with the robot and video tracking the movements of the robot. AM suggested the approach for emulating synaptic plasticity by memristive microdevices. All authors participated in the interpretation of the results and wrote the manuscript.

## Conflict of Interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## Footnotes

**Funding.** This work was supported by the Russian Science Foundation (project 19-12-00394, the SNN development and implementation), by the Russian Foundation for Basic Research (grant 18-29-23001, the emulation of synaptic plasticity by using memristive microdevices), and by the Spanish Ministry of Science, Innovation, and Universities (grant FIS2017-82900-P, the analysis of the robot dynamics).

## Supplementary Material

The Supplementary Material for this article can be found online at: https://www.frontiersin.org/articles/10.3389/fnins.2020.00088/full#supplementary-material

Click here for additional data file.

Click here for additional data file.

Click here for additional data file.

Click here for additional data file.

## References

J. Neural Eng.J. Neurosci.Commun. Nonlinear Sci. Numer. Simul.Phys. Rev.Front. Neurorobot.Nat. Neurosci.J. Neurophysiol.Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems.Auton. RobotsAdv. Funct. Mater.Microelectron. Eng.Proc. Natl. Acad. Sci. U.S.A.Sci. Rep.PLoS Comput. Biol.Phys. Life Rev.The Organization of Behavior: A Neuropsychological Theory.Proceedings of the 14th International Conference on Computer Supported Cooperative Work in DesignModel. Inf. Process. Basal GangliaPrinciples of Behavior: An Introduction to Behavior Theory.BiosystemsIEEE Trans. Neural Netw.IEEE Trans. Neural Netw.Cereb. CortexPrinciples of Neural ScienceNano Lett.Biol. Cybern.NanotechnologyProc. IEEEFront. Neurosci.IEEE Trans. Neural Netw. Learn. Syst.SensorsMath. Model. Nat. Phenom.Proceedings of the 5th International Congress on Neurotechnology, Electronics and InformaticsJ. Phys.ScienceFrom Animals to Animats: Proceedings of the First International Conference on Simulation of Adaptive Behavior.Proceedings of the 2017 IEEE International Electron Devices Meeting (IEDM)Sci. Rep.Biol. Cybern.Front. Comput. Neurosci.Exp. Biol. Med.Conditioned Reflexes: An Investigation of the Physiological Activity of the Cerebral Cortex.J. Neurosci.Cogn. Neurodyn.Front. Neural CircuitsProceedings of the 4th Joint Symposium on Neural Computation, UCSDArtif. LifeNaturePLoS Comput. Biol.NeuronNat. Neurosci.Sci. Rep.Neural Netw.Neural Comput.Bull. Math. Biol.Proceedings of the 2008 IEEE International Joint Conference on Neural Networks (IEEE World Congress on Computational Intelligence)J. Appl. Phys.Sci. Adv.Nat. Electron.Neural Netw.IEEE Trans. Electron DevicesAdv. Funct. Mater.

## Associated Data

## Supplementary Materials

Click here for additional data file.

Click here for additional data file.

Click here for additional data file.

Click here for additional data file.

## Data Availability Statement

The datasets generated for this study are available on request to the corresponding author.

## Bibliography

- {{cite key="B1" doi="10.1088/1741-2560/5/3/004" pmid="18714127" text="B1"}}  (2008). Bakkum D. J., Chao Z. C., Potter S. M. (2008). Spatio-temporal electrical stimuli shape behavior of an embodied cortical network in a goal-directed learning task.
J. Neural Eng.
5
310–323. 10.1088/1741-2560/5/3/004
- {{cite key="B2" doi="10.1523/jneurosci.18-24-10464.1998" pmid="9852584" text="B2"}}  (1998). Bi G., Poo M. (1998). Synaptic modifications in cultured hippocampal neurons: dependence on spike timing, synaptic strength, and postsynaptic cell type.
J. Neurosci.
18
10464–10472. 10.1523/jneurosci.18-24-10464.1998
- {{cite key="B3" doi="10.1016/j.cnsns.2019.105065" text="B3"}}  (2020). Calvo Tapia C., Makarov V. A., van Leeuwen C. (2020). Basic principles drive self-organization of brain-like connectivity structure.
Commun. Nonlinear Sci. Numer. Simul.
82:105065
10.1016/j.cnsns.2019.105065
- {{cite key="B4" doi="10.1103/PhysRevE.97.052308" pmid="29906958" text="B4"}}  (2018). Calvo Tapia C., Tyukin I. Y., Makarov V. A. (2018). Fast social-like learning of complex behaviors based on motor motifs.
Phys. Rev.
97:052308. 10.1103/PhysRevE.97.052308
- {{cite key="B5" doi="10.3389/fnbot.2015.00006" pmid="26257639" text="B5"}}  (2015). Chou T.-S., Bucci L., Krichmar J. (2015). Learning touch preferences with a tactile robot using dopamine modulated STDP in a model of insular cortex.
Front. Neurorobot.
9:6. 10.3389/fnbot.2015.00006
- {{cite key="B6" doi="10.1038/nn.2479" pmid="20098420" text="B6"}}  (2010). Clopath C., Büsing L., Vasilaki E., Gerstner W. (2010). Connectivity reflects coding: a model of voltage-based STDP with homeostasis.
Nat. Neurosci.
13
344–352. 10.1038/nn.2479
- {{cite key="B7" doi="10.1152/jn.00575.2016" pmid="28031399" text="B7"}}  (2016). Dauth S., Maoz B. M., Sheehy S. P., Hemphill M. A., Murty T., Macedonia M. K., et al. (2016). Neurons derived from different brain regions are inherently different in vitro: a novel multiregional brain-on-a-chip.
J. Neurophysiol.
117
1320–1
- {{cite key="B8" text="B8"}}  (2001). Dayan P., Abbott L. F. (2001). Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems.
Cambridge, MA: The MIT Press.
- {{cite key="B9" doi="10.1023/a:1012407611130" pmid="18584059" text="B9"}}  (2001). DeMarse T. B., Wagenaar D. A., Blau A. W., Potter S. M. (2001). The neurally controlled animat: biological brains acting with simulated bodies.
Auton. Robots
11
305–310.
- {{cite key="B10" doi="10.1002/adfm.201501427" text="B10"}}  (2015). Du C., Ma W., Chang T., Sheridan P., Lu W. D. (2015). Biorealistic implementation of synaptic functions with oxide memristors through internal ionic dynamics.
Adv. Funct. Mater.
25
4290–4299. 10.1002/adfm.201501427
- {{cite key="B11" doi="10.1016/j.mee.2019.110988" text="B11"}}  (2019). Emelyanov A. V., Nikiruy K. E., Demin V. A., Rylkov V. V., Belov A. I., Korolev D. S., et al. (2019). Yttria-stabilized zirconia cross-point memristive devices for neuromorphic applications.
Microelectron. Eng.
215:110988
10.1016/j.mee.2019
- {{cite key="B12" doi="10.1073/pnas.1604850113" pmid="27651489" text="B12"}}  (2016). Esser S. K., Merolla P. A., Arthur J. V., Cassidy A. S., Appuswamy R., Andreopoulos A., et al. (2016). Convolutional networks for fast, energy-efficient neuromorphic computing.
Proc. Natl. Acad. Sci. U.S.A.
113
11441–11446. 10.1073/pnas.160
- {{cite key="B13" doi="10.1038/s41598-017-15506-2" pmid="29142321" text="B13"}}  (2017). Gladkov A., Pigareva Y., Kutyina D., Kolpakov V., Bukatin A., Mukhina I., et al. (2017). Design of cultured neuron networks in vitro with predefined connectivity using asymmetric microfluidic channels.
Sci. Rep.
7:15625. 10.1038/s41598-017-
- {{cite key="B14" doi="10.1371/journal.pcbi.1000611" pmid="20019807" text="B14"}}  (2009). Gong P., van Leeuwen C. (2009). Distributed dynamical computation in neural circuits with propagating coherent activity patterns.
PLoS Comput. Biol.
5:e1000611. 10.1371/journal.pcbi.1000611
- {{cite key="B15" doi="10.1016/j.plrev.2018.09.005" pmid="30366739" text="B15"}}  (2019). Gorban A. N., Makarov V. A., Tyukin I. Y. (2019). The unreasonable effectiveness of small neural ensembles in high-dimensional brain.
Phys. Life Rev.
29
55–88. 10.1016/j.plrev.2018.09.005
- {{cite key="B16" text="B16"}}  (1949). Hebb D. O. (1949). The Organization of Behavior: A Neuropsychological Theory.
New York, NY: Wiley.
- {{cite key="B17" text="Hong et al., 2010"}} Hong S. (2010). Hong S., Ning L., Xiaoping L., Qian W. (2010). “A cooperative method for supervised learning in Spiking neural networks,” in Proceedings of the 14th International Conference on Computer Supported Cooperative Work in Design, Shanghai.
- {{cite key="B18" text="B18"}}  (1995). Houk J., Adams J., Barto A. (1995). A model of how the basal ganglia generate and use neural signals that predict reinforcement.
Model. Inf. Process. Basal Ganglia
13.
- {{cite key="B19" text="B19"}}  (1943). Hull C. L. (1943). Principles of Behavior: An Introduction to Behavior Theory.
New York, NY: Appleton-Century-Crofts.
- {{cite key="B20" doi="10.1016/S0303-2647(02)00067-9" pmid="12459288" text="B20"}}  (2002). Izhikevich E. M. (2002). Resonance and selective communication via bursts in neurons having subthreshold oscillations.
Biosystems
67
95–102. 10.1016/S0303-2647(02)00067-9
- {{cite key="B21" doi="10.1109/TNN.2003.820440" pmid="18244602" text="B21"}}  (2003). Izhikevich E. M. (2003). Simple model of spiking neurons.
IEEE Trans. Neural Netw.
14
1569–1572. 10.1109/TNN.2003.820440
- {{cite key="B22" doi="10.1109/TNN.2004.832719" pmid="15484883" text="B22"}}  (2004). Izhikevich E. M. (2004). Which model to use for cortical spiking neurons?
IEEE Trans. Neural Netw.
15
1063–1070. 10.1109/TNN.2004.832719
- {{cite key="B23" doi="10.1093/cercor/bhl152" pmid="17220510" text="B23"}}  (2007). Izhikevich E. M. (2007). Solving the distal reward problem through linkage of STDP and dopamine signaling.
Cereb. Cortex
17
2443–2452. 10.1093/cercor/bhl152
- {{cite key="B24" text="B24"}}  (2000). Kandel E. R., Schwartz J. H., Jessell T. M. (2000). Principles of Neural Science, 4th Edn, New York, NY: McGraw-Hill.
- {{cite key="B25" doi="10.1021/acs.nanolett.5b00697" pmid="25710872" text="B25"}}  (2015). Kim S., Du C., Sheridan P. J., Ma W., Choi S., Lu W. D. (2015). Experimental demonstration of a second-order memristor and its ability to biorealistically implement synaptic plasticity.
Nano Lett.
15
2203–2211. 10.1021/acs.nanolett.5b00697
- {{cite key="B26" doi="10.1007/bf00337288" text="B26"}}  (1982). Kohonen T. (1982). Self-organized formation of topologically correct feature maps.
Biol. Cybern.
43
59–69. 10.1007/bf00337288
- {{cite key="B27" doi="10.1088/0957-4484/24/38/382001" pmid="23999572" text="B27"}}  (2013). Kuzum D., Yu S., Philip Wong H.-S. (2013). Synaptic electronics: materials, devices and applications.
Nanotechnology
24:382001. 10.1088/0957-4484/24/38/382001
- {{cite key="B28" doi="10.1109/5.726791" text="B28"}}  (1998). Lecun Y., Bottou L., Bengio Y., Haffner P. (1998). Gradient-based learning applied to document recognition.
Proc. IEEE
86
2278–2324. 10.1109/5.726791
- {{cite key="B29" doi="10.3389/fnins.2011.00026" pmid="21442012" text="B29"}}  (2011). Linares-Barranco B., Serrano-Gotarredona T., Camuñas-Mesa L., Perez-Carrasco J., Zamarreño-Ramos C., Masquelier T. (2011). On spike-timing-dependent-plasticity, memristive devices, and building a self-learning visual cortex.
Front. Neurosci
- {{cite key="B30" doi="10.1109/TNNLS.2018.2854291" pmid="30072349" text="B30"}}  (2019). Liu J., Mcdaid L. J., Harkin J., Karim S., Johnson A. P., Millard A. G., et al. (2019). Exploring self-repair in a coupled spiking astrocyte neural network.
IEEE Trans. Neural Netw. Learn. Syst.
30
865–875. 10.1109/TNNLS.2018.2854291
- {{cite key="B31" doi="10.3390/s20020500" pmid="31963143" text="B31"}}  (2020). Lobov S. A., Chernyshov A. V., Krilova N. P., Shamshin M. O., Kazantsev V. B. (2020). Competitive learning in a spiking neural network: towards an intelligent pattern classifier.
Sensors
20:E500. 10.3390/s20020500
- {{cite key="B32" doi="10.1051/mmnp/201712409" text="B32"}}  (2017). Lobov S. A., Zhuravlev M. O., Makarov V. A., Kazantsev V. B. (2017). Noise enhanced signaling in STDP driven spiking-neuron network.
Math. Model. Nat. Phenom.
12
109–124. 10.1051/mmnp/201712409
- {{cite key="B33" text="B33"}} Lobov S. (). Lobov S., Balashova K., Makarov V. A., Kazantsev V. (2017b). “Competition of spike-conducting pathways in stdp driven neural networks,” in Proceedings of the 5th International Congress on Neurotechnology, Electronics and Informatics, Setúba
- {{cite key="B34" doi="10.1088/1742-6596/643/1/012025" text="B34"}}  (2015). Malishev E., Pimashkin A., Arseniy G., Pigareva Y., Bukatin A., Kazantsev V., et al. (2015). Microfluidic device for unidirectional axon growth.
J. Phys.
643:12025. 10.1088/1742-6596/643/1/012025
29142321
- {{cite key="B35" doi="10.1126/science.275.5297.213" pmid="8985014" text="B35"}}  (1997). Markram H., Lübke J., Frotscher M., Sakmann B. (1997). Regulation of synaptic efficacy by coincidence of postsynaptic APs and EPSPs.
Science
275
213–215. 10.1126/science.275.5297.213
- {{cite key="B36" text="B36"}}  (1991). Meyer J. A., Wilson S. W. (1991). From Animals to Animats: Proceedings of the First International Conference on Simulation of Adaptive Behavior.
Cambridge: MIT Press.
- {{cite key="B37" text="Milo et al., 2017"}} Milo V. (2017). Milo V., Ielmini D., Chicca E. (2017). “Attractor networks and associative memories with STDP learning in RRAM synapses,” in Proceedings of the 2017 IEEE International Electron Devices Meeting (IEDM), San Francisco, CA.
- {{cite key="B38" doi="10.1038/s41598-019-47263-9" pmid="31346245" text="B38"}}  (2019). Minnekhanov A. A., Emelyanov A. V., Lapkin D. A., Nikiruy K. E., Shvetsov B. S., Nesmelov A., et al. (2019). Parylene based memristive devices with multilevel resistive switching for neuromorphic applications.
Sci. Rep.
9:10800. 10.1038/s41
- {{cite key="B39" doi="10.1007/s00422-008-0233-1" pmid="18491160" text="B39"}}  (2008). Morrison A., Diesmann M., Gerstner W. (2008). Phenomenological models of synaptic plasticity based on spike timing.
Biol. Cybern.
98
459–478. 10.1007/s00422-008-0233-1
- {{cite key="B40" doi="10.3389/fncom.2014.00079" pmid="25120462" text="B40"}}  (2014). Palmer J. H. C., Gong P. (2014). Associative learning of classical conditioning as an emergent property of spatially extended spiking neural circuits with synaptic plasticity.
Front. Comput. Neurosci.
8:79. 10.3389/fncom.2014.00079
- {{cite key="B41" doi="10.1177/1535370214537738" pmid="24912505" text="B41"}}  (2014). Pamies D., Hartung T., Hogberg H. T. (2014). Biological and medical applications of a brain-on-a-chip.
Exp. Biol. Med.
239
1096–1107. 10.1177/1535370214537738
- {{cite key="B42" doi="10.5214/ans.0972-7531.1017309" pmid="25205891" text="B42"}}  (1927). Pavlov I. P. (1927). Conditioned Reflexes: An Investigation of the Physiological Activity of the Cerebral Cortex.
Oxford: Oxford University Press.
- {{cite key="B43" doi="10.1523/JNEUROSCI.1425-06.2006" pmid="16988038" text="B43"}}  (2006). Pfister J.-P., Gerstner W. (2006). Triplets of spikes in a model of spike timing-dependent plasticity.
J. Neurosci.
26
9673–9682. 10.1523/JNEUROSCI.1425-06.2006
- {{cite key="B44" doi="10.1007/s11571-016-9380-6" pmid="27468317" text="B44"}}  (2016). Pimashkin A., Gladkov A., Agrba E., Mukhina I., Kazantsev V. (2016). Selectivity of stimulus induced responses in cultured hippocampal networks on microelectrode arrays.
Cogn. Neurodyn.
10
287–299. 10.1007/s11571-016-9380-6
- {{cite key="B45" doi="10.3389/fncir.2013.00087" pmid="23745105" text="B45"}}  (2013). Pimashkin A., Gladkov A., Mukhina I., Kazantsev V. (2013). Adaptive enhancement of learning protocol in hippocampal cultured networks grown on multielectrode arrays.
Front. Neural Circuits
7:87. 10.3389/fncir.2013.00087
- {{cite key="B46" text="Potter et al., 1997"}} Potter S. M. (1997). Potter S. M., Fraser S. E., Pine J. (1997). “Animat in a petri dish: cultured neural networks for studying neural computation,” in Proceedings of the 4th Joint Symposium on Neural Computation, UCSD, San Diego, CA.
- {{cite key="B47" doi="10.1162/106454600300103656" pmid="11348584" text="B47"}}  (2000). Reger B. D., Fleming K. M., Sanguineti V., Alford S., Mussa-Ivaldi F. A. (2000). Connecting brains to robots: an artificial body for studying the computational properties of neural tissues.
Artif. Life
6
307–324. 10.1162/106454600300103656
- {{cite key="B48" doi="10.1038/323533a0" text="B48"}}  (1986). Rumelhart D. E., Hinton G. E., Williams R. J. (1986). Learning representations by back-propagating errors.
Nature
323
533–536. 10.1038/323533a0
- {{cite key="B49" doi="10.1371/journal.pcbi.1000228" pmid="19023409" text="B49"}}  (2008). Shahaf G., Eytan D., Gal A., Kermany E., Lyakhov V., Zrenner C., et al. (2008). Order-based representation in random networks of cortical neurons.
PLoS Comput. Biol.
4:e1000228. 10.1371/journal.pcbi.1000228
- {{cite key="B50" doi="10.1016/S0896-6273(01)00542-6" pmid="11754844" text="B50"}}  (2001). Sjöström P. J., Turrigiano G. G., Nelson S. B. (2001). Rate, timing, and cooperativity jointly determine cortical synaptic plasticity.
Neuron
32
1149–1164. 10.1016/S0896-6273(01)00542-6
- {{cite key="B51" doi="10.1038/78829" pmid="10966623" text="B51"}}  (2000). Song S., Miller K. D., Abbott L. F. (2000). Competitive Hebbian learning through spike-timing-dependent synaptic plasticity.
Nat. Neurosci.
3:919. 10.1038/78829
- {{cite key="B52" doi="10.1038/s41598-017-00849-7" pmid="28386075" text="B52"}}  (2017). Tan Z.-H., Yin X.-B., Yang R., Mi S.-B., Jia C.-L., Guo X. (2017). Pavlovian conditioning demonstrated with neuromorphic memristive devices.
Sci. Rep.
7:713. 10.1038/s41598-017-00849-7
- {{cite key="B53" doi="10.1016/j.neunet.2018.12.002" pmid="30682710" text="B53"}}  (2019). Tavanaei A., Ghodrati M., Kheradpisheh S. R., Masquelier T., Maida A. (2019). Deep learning in spiking neural networks.
Neural Netw.
111
47–63. 10.1016/j.neunet.2018.12.002
- {{cite key="B54" doi="10.1162/089976698300017502" pmid="9573407" text="B54"}}  (1998). Tsodyks M., Pawelzik K., Markram H. (1998). Neural networks with dynamic synapses.
Neural Comput.
10
821–835. 10.1162/089976698300017502
- {{cite key="B55" doi="10.1007/s11538-018-0415-5" pmid="29556797" text="B55"}}  (2019). Tyukin I., Gorban A. N., Calvo C., Makarova J., Makarov V. A. (2019). High-dimensional brain: a tool for encoding and rapid learning of memories by single neurons.
Bull. Math. Biol.
81
4856–4888. 10.1007/s11538-018-0415-5
- {{cite key="B56" text="Wade et al., 2008"}} Wade J. J. (2008). Wade J. J., McDaid L. J., Santos J. A., Sayers H. M. (2008). “SWAT: an unsupervised SNN training algorithm for classification problems,” in Proceedings of the 2008 IEEE International Joint Conference on Neural Networks (IEEE World Congress
- {{cite key="B57" doi="10.1063/1.5042281" text="B57"}}  (2019). Wang F. Z., Li L., Shi L., Wu H., Chua L. O. (2019). Φ memristor: real memristor found.
J. Appl. Phys.
125:54504
10.1063/1.5042281
- {{cite key="B58" doi="10.1126/sciadv.aat4752" pmid="30214936" text="B58"}}  (2018). Wang W., Pedretti G., Milo V., Carboni R., Calderoni A., Ramaswamy N., et al. (2018). Learning of spatiotemporal patterns in a spiking neural network with resistive switching synapses.
Sci. Adv.
4:eaat4752. 10.1126/sciadv.aat4752
- {{cite key="B59" doi="10.1038/s41928-018-0023-2" text="B59"}}  (2018). Wang Z., Joshi S., Savel’ev S., Song W., Midya R., Li Y., et al. (2018). Fully memristive neural networks for pattern classification with unsupervised learning.
Nat. Electron.
1
137–145. 10.1038/s41928-018-0023-2
- {{cite key="B60" doi="10.1016/j.neunet.2013.02.003" pmid="23500504" text="B60"}}  (2013). Xu Y., Zeng X., Han L., Yang J. (2013). A supervised multi-spike learning algorithm based on gradient descent for spiking neural networks.
Neural Netw.
43
99–113. 10.1016/j.neunet.2013.02.003
- {{cite key="B61" doi="10.1109/TED.2011.2147791" text="B61"}}  (2011). Yu S., Wu Y., Jeyasingh R., Kuzum D., Wong H. S. P. (2011). An electronic synapse device based on metal oxide resistive switching memory for neuromorphic computation.
IEEE Trans. Electron Devices
58
2729–2737. 10.1109/TED.2011.2147791
- {{cite key="B62" doi="10.1002/adfm.201200244" text="B62"}}  (2012). Ziegler M., Soni R., Patelczyk T., Ignatov M., Bartsch T., Meuffels P., et al. (2012). An electronic version of pavlov’s dog.
Adv. Funct. Mater.
22
2744–2749. 10.1002/adfm.201200244
