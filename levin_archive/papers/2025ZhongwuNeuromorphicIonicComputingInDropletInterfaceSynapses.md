# Neuromorphic ionic computing in droplet interface synapses

### Zhongwu Li

### Sydney K Myers

### Jingyi Xiao

### Yuhao Li

### Natasha Noy

### Anton Leuski

### Aleksandr Noy

- Author information

- Article notes

- Copyright and License information

Corresponding author. Email: noy1@llnl.gov

#### Roles

Received 2024 Dec 31; Accepted 2025 Jun 24; Collection date 2025 Jul 25.

This is an open-access article distributed under the terms of the Creative Commons Attribution-NonCommercial license , which permits use, distribution, and reproduction in any medium, so long as the resultant use is not for commercial advantage and provided the original work is properly cited.

## Abstract

Ionic devices with memory capabilities can emulate neural functionality, enabling neuromorphic computing and biomedical applications. In this study, we report an ionic spiking synapse based on aqueous droplet interface bilayer assembly. Under stepwise triangular voltages, the device displays coupled memcapacitive-memristive behavior, showing noncrossing pinched hysteretic I - V loops. This hysteretic ion dynamics can be regulated by modifying bilayer components, reconstituting protein channels, or adjusting droplet assembly configuration. Droplet interface synapses (DIS) exhibit fundamental neuromorphic behaviors such as paired-pulse facilitation/depression, spike rate–dependent plasticity, Hebbian learning, and short-term associative learning under classical conditioning. We also used reservoir computing with DIS to implement two learning algorithms: a classification algorithm that recognizes handwritten digits and a reinforcement learning algorithm that learns to play a board game of tic-tac-toe.

Droplet interface synapses emulate neuromorphic ionic learning and computing and enable pattern recognition and board game play.

## INTRODUCTION

Conventional computing platforms have been reaching their physical and operational limits despite remarkable advances in their speed and miniaturization, prompting researchers to explore alternative materials and architectures ( 1 ). The human brain, which consists of billions of neurons and synapses, is much slower in comparison ( 2 ), yet it can perform complex parallel tasks with remarkable efficiency using highly interconnected network of synaptic connections ( 3 ). Neuromorphic computing research ( 4 , 5 ) dates back 35 years ( 6 ), but notable advancements began 25 years ago with the demonstration of synaptomimetic functionality in a semiconductor memristor and other memory elements ( 7 – 9 ). Since then, substantial research efforts have focused on developing devices, architectures, chips, and algorithms that use these memory elements for neuromorphic computing ( 10 , 11 ).

Most existing memory devices are based on solid-state components and rely on electrons or holes as information carriers ( 12 , 13 ), which results in relatively high energy consumption ( 14 ). In contrast, brain signaling uses highly energy-efficient ion transport in an aqueous environment ( 3 ). The emerging field of ionic computing draws inspiration not only from the brain’s architecture but also from its reliance on ionic, rather than electronic, signaling. The introduction of the analytical framework ( 15 ) and subsequent experimental demonstration ( 16 ) by Robin et al. brought rapid progress to development of various memory devices using nanofluidic channels and exhibiting synaptic plasticity ( 17 – 22 ). However, most of these systems still incorporate at least some solid-state components, which limit their scalability, flexibility, and biocompatibility.

Researchers have used droplet assemblies to implement various biomimetic functionality ( 23 – 26 ). Synaptomimetic behavior in these assemblies was discovered by Sarles, Collier, and colleagues ( 27 – 30 ), who also showed memristive behavior and sensory adaptation in droplet assemblies doped with ion channels ( 27 , 31 , 32 ). However, the memristive functionality in those devices remained unstable due to the uncontrolled and inconsistent insertion of ion channels in the droplet interface bilayers ( 27 , 33 ). Najem and colleagues ( 28 , 34 ) also demonstrated synaptic functionality in purely memcapacitive droplet assemblies, where capacitive memory arose from reversible geometrical changes in lipid bilayers. They subsequently used these effects to implement reservoir computing applications such as digit recognition and high-dimensional mapping ( 35 , 36 ). These advances in droplet-based ionic devices have recently coalesced into an emerging field known as “dropletronics” ( 37 ) with potential applications in biointerfaces ( 38 ), biobatteries ( 39 ), and iontronic devices and circuits ( 37 ).

In this study, we explore neuromorphic ionic computing functionality in droplet assembly–based droplet interface synapses (DIS). They exhibit combined memristive and memcapacitive behavior with the ionic current signals, notably enhancing system stability and simplicity compared to previous designs. We systematically investigate the neuromorphic potential of DIS, demonstrating robust synaptic plasticity and associative learning beyond prior demonstrations. Moreover, we successfully implement reservoir computing algorithms using DIS, enabling tasks such as handwritten digit recognition and strategic gameplay against an ideal opponent and demonstrating a substantial expansion of the computational capabilities of droplet-based synapses.

## RESULTS

### Droplet interface synapses

The DIS platform relies on a small patch of lipid bilayer ( 40 ) formed at the interface between two aqueous droplets (~600 nl each) coated with synthetic 1,2-diphytanoyl-sn-glycero-3-phosphocholine (DPhPC) lipid and suspended in hexadecane oil ( Fig. 1A ; see also Materials and Methods and fig. S1 for details). When we applied a triangular voltage waveform to this droplet assembly, we observed a highly nonlinear I - V curve which displayed a pinched loop ( Fig. 1B and figs. S2 and S3) and a strong conductance hysteresis ( Fig. 1B , inset) at low sweep frequencies. While the maximum power consumed by the device ( P max ) showed a monotonic increase with the sweep frequency, the loop area of the ion current hysteresis ( P hys ) went through a maximum at ~0.1 Hz ( Fig. 1C , inset). Consequently, the normalized loop area ( P hys / P max ) also went through a maximum at ~0.04 Hz and then monotonically decreased at higher sweep frequencies ( Fig. 1C ).

#### Fig. 1. DIS I - V hysteresis.

( A ) Droplet interface bilayer schematics, showing a bilayer region formed between two lipid-coated aqueous droplets in oil. Two Ag/AgCl electrodes hold the droplets, apply the external voltage ( V s ), and record the ionic current ( I s ). Inset: Optical micrograph of the droplet assembly showing the bilayer at the droplets’ interface. ( B ) I - V characteristics of the DIS under a periodic triangular voltage sweep. Top inset: Triangular voltage sweep with 0.1-Hz frequency. Bottom inset: The corresponding conductance ( G )–voltage characteristics. The droplets were filled with 100 mM KCl at pH 7.5, and the sampling frequency was 1 kHz. ( C ) Normalized I - V loop area ( P hys / P max ) as a function of voltage sweep frequency. Inset: The I - V loop area ( P hys ) and the maximum power [ P max = 2 V A ( I max − I min ) ] as a function of sweep frequency. ( D ) I - V loops recorded for different triangular wave amplitudes ( V A ). The sweep frequency was 0.1 Hz. Inset: Normalized I - V loop area as a function of V A . ( E ) Charge ( Q M )–voltage characteristics of the DIS under different sampling frequencies (sweep frequency was kept at 0.1 Hz). Inset: The corresponding I - V characteristics under different sampling frequencies. ( F ) Relative DIS bilayer capacitance ( C M ) as a function of applied dc voltage. The red curve represents a quadratic fit to the data. Inset: Optical micrographs of the DIS under different dc voltages.

The observed pinched I - V hysteresis loop and the reduction in loop area with increasing sweep frequency align with two key fingerprints of a memristor, as defined by Chua’s theory ( 7 , 41 ). However, rather than collapsing into a single line as predicted by Ohm’s law at high voltage sweep frequencies (the third fingerprint of a memristor), the pinched hysteresis loop transitions into a nonpinched, hyperbolic-shaped loop (fig. S3), characteristic of memcapacitive behavior. This deviation from ideal memristive response reinforces our conclusion that DIS functions as a coupled memristor and memcapacitor ( 42 , 43 ), similar to behaviors previously observed in plant tissues ( 44 , 45 ).

Further analysis identified the DIS as a unipolar memory element, characterized by a nonself-crossing I - V curve at the origin ( Fig. 1B and fig. S3). This observation rules out asymmetry-induced ion adsorption and desorption as the underlying ion memory mechanism, which would have resulted in a diode-like self-crossing I - V loops ( 16 , 18 ). We also did not observe a clear threshold voltage for pronounced I - V hysteresis, and the normalized loop area remained unaffected by changes in voltage amplitude V A ( Fig. 1D ). This behavior suggests that I - V hysteresis is not triggered by exceeding a certain voltage threshold, ruling out ionic bandgap effects, such as the second Wien effect ( 15 , 18 ) or spatial resistance ( 46 ), as the underlying mechanisms of ion memory. In addition, no saturation in ion current was observed within the 250-mV amplitude range, which was insufficient to induce strong ion concentration polarization across the bilayer ( 47 ), ruling out this memory mechanism as well.

Following the Hodgkin-Huxley framework for lipid membranes ( 43 , 48 , 49 ), the DIS can be modeled as a parallel arrangement of a capacitor ( C M ) and a resistor ( R M ) (see text S1 for details). At the low sampling frequency used in our experiments, the applied triangular voltage effectively becomes a stepwise voltage (fig. S2; see also text S1), and the ion current reflects the combined effects of capacitive and resistive behaviors. Thus, low sampling frequencies accentuate the memristive behavior in the DIS, which shows a memristor-like nonpinched charge-voltage loop, whereas high sampling frequencies accentuate memcapacitive behavior, characterized by a pinched hysteresis loop in both the charge-voltage and capacitance-voltage plots ( Fig. 1E and fig. S4) ( 28 , 50 , 51 ).

Previous studies ( 27 , 28 , 49 , 52 ) have shown that applying a nonzero voltage leads to bilayer electrostriction, including an increase in the bilayer area due to electrowetting and a decrease in bilayer thickness due to electrocompression. We also observed an increase in total bilayer capacitance in the steady state as a result of these geometric changes ( Fig. 1F and fig. S5). The bilayer capacitance follows the empirical relationship C M / C 0 = 1 + β V s 2 , where C M represents the total capacitance of the bilayer, and C 0 is the capacitance at zero voltage. Our measurements yield a nonlinearity coefficient of β ~ 14.8 V −2 for DPhPC bilayers in hexadecane, which is in precise agreement with previously reported values ( 27 , 28 , 49 , 52 ). Instant mesoscale geometric changes in bilayer area and thickness ( Fig. 2A and movie S1) directly influence the I - V characteristics through the memcapacitive ion current.

#### Fig. 2. DIS ion memory mechanisms.

( A ) Schematic of the main DIS ion memory mechanisms. Triangular voltage actuation leads to electrostriction and electroporation, changing in the resistance ( R M ) and capacitance ( C M ) of the DIS. ( B ) I - V characteristics of DIS with different numbers ( N ) of α-HL channels (inset) in the bilayer, compared to the control without the channels. ( C ) Fluo-8H dye fluorescence intensity changes (top) near the bilayer (region a, inset) and deep within the droplet containing the dye (region b, inset) in response to triangular voltage (bottom), when the second droplet contained CaCl 2 solution. Small periodic fluctuations in fluorescence intensity are caused by bilayer electrostriction altering optical path. Inset: Fluorescence image of the droplets used for the experiment. ( D ) I - V characteristics of the DIS containing different KCl concentrations. ( E ) I - V characteristics of the DIS with different bilayer compositions: DPhPC lipids (control), 75% DPhPC + 25% cholesterol (Chol.), and 50% DPhPC + 25% cholesterol +25% sphingomyelin (SM). Inset: Schematics of bilayer structure and lipid domain formation in the presence of Chol. and SM. DPhPC and Chol. are distributed in both the leaflets, and SM is enriched in the outer leaflet. ( F ) I - V characteristics for three droplets connected in series under triangular voltage with amplitudes ( V A ) of 200 and 400 mV and a sweep frequency of 0.1 Hz. Inset: Optical microscope images of the DIS with three droplets in series. Control: DIS containing 100 mM KCl and pure DPhPC lipid, V A = 200 mV.

Reconstitution of α-hemolysin (α-HL) channels into the bilayer ( Fig. 2B , inset; see also fig. S6) provides more clues to the ionic memory mechanisms. α-HL channels add a parallel conductance element to the bilayer, which should increase the overall ion current and reduce the hysteresis loop due to strong suppression of transmembrane potential and electrostriction. Addition of α-HL channels to the DIS produced substantial increase in the device conductance and strongly suppressed the hysteresis ( Fig. 2B ). The normalized I - V loop area also decreased substantially as the number of α-HL channels in the bilayers increased (fig. S6). Additional experiments that monitored the fluorescence intensity of a membrane potential–sensitive dye incorporated into the bilayer at the droplet junction (fig. S7) reinforced these conclusions. As we cycled the voltage, the dye response registered corresponding swings of the membrane potential, indicating that the membrane is getting capacitively charged, with the dye response reducing significantly after addition of α-HL channels.

However, this capacitive response cannot account for the major features observed in the I - V curves, especially those at lower sampling frequencies that demonstrate a pronounced memristive component to the device response. Several additional mechanisms, such as (de)solvation, densification, reorientation of lipid head groups ( 43 ), and temporary electroporation of the bilayer ( Fig. 2A ) ( 53 ) at relatively high voltage values used in our study could contribute to this memristive behavior. To further probe the ion transport dynamics in DIS, we conducted a fluorescence assay using a Ca 2+ -sensitive dye commonly used to monitor ion channel activity ( 54 ). Under a triangular voltage waveform applied to the bilayer, we observed an increase in fluorescence near the bilayer region ( Fig. 2C ), consistent with transient pore formation.

Further insights into the ion memory mechanisms come from experiments where we altered the key parameters that can influence ion dynamics. While changes in ion concentration did not markedly affect the shape of the I - V curves ( Fig. 2D ), higher ion concentrations led to an increase in peak current and a slight enlargement of the hysteresis loop area (fig. S8). Introduction of cholesterol, which enhances the membrane rigidity and surface tension ( 55 ), produced larger I - V hysteresis loops ( Fig. 2E ) and an increased normalized loop area (fig. S9). Cholesterol also restricts lipid movement and facilitates a stable lateral structure during electrocompression ( 55 ), which should reduce the memcapacitive behavior. We observed that cholesterol addition amplified the I - V hysteresis in our experiments. Instead, we speculate that cholesterol may enhance the probability of transient pore formation under high voltages, given its greater negative curvature compared to DPhPC ( 49 ).

In a different set of experiments, we added both cholesterol and sphingomyelin (SM) ( 56 ). The addition of SM pulls the cholesterol molecules into ordered “lipid raft” domains ( Fig. 2E , inset) and decreases the bilayer’s in-plane elasticity ( 57 ), which should negatively affect both memristive and memcapacitive contributions to hysteresis. We did observe the gradual registration of the bilayer under a triangular voltage sweep, which likely diminished the electrostriction-induced memcapacitive behavior. We saw a substantial reduction in both the ion current amplitudes and, crucially, the values of the I - V hysteresis ( Fig. 2E ).

As replicating the full functionality of biological neural networks requires the cooperative interaction of multiple synapses, we explored the properties of two configurations of three-droplet assemblies ( Fig. 2F and figs. S10 and S11). As expected, connecting two bilayers in series reduced the overall ion current under a triangular voltage sweep with an amplitude of 200 mV ( Fig. 2F and fig. S10). The hysteretic response was restored when we increased the sweep amplitude to 400 mV. Expectedly, DIS junctions connected in parallel exhibited I - V hysteresis similar to that of a single DIS (fig. S11).

### Synaptic functionality and plasticity in DIS

Synaptic plasticity plays a crucial role in the formation of learning and memory in biological synapses, where it plays a key role in decoding, processing, and transmitting temporal information ( Fig. 3A ). As a unipolar memory device, a DIS should allow both SET and RESET operations at the same voltage polarity ( 58 ). To enable these operations, we held the DIS at a preset voltage value of +130 mV to allow it to equilibrate before applying different voltage spike patterns ( Fig. 3 ).

#### Fig. 3. DIS synaptic plasticity.

( A ) Schematic of the DIS device mimicking biological synapses. ( B ) PPF and PPD behaviors under paired-pulse voltages (0.1-s duration) at difefrent time intervals (Δ t ). The solid lines are biexponential fits to the PPF or PPD index ( I 2 / I 1 ): I 2 / I 1 = A 0 + A 1 e − Δ t / τ 1 + A 2 e − Δ t / τ 2 , where I 1 and I 2 are currents induced by first and second voltage spikes, and τ 1 and τ 2 are two time constants; A 0 is a constant, and A 1 and A 2 are weights. Inset: Example ionic currents for PPF (200 mV) and PPD (0 mV). ( C ) Relative ionic current ( I N / I 1 ) under successive 200 mV spikes for facilitation (Fac.) and 0 mV for depression (Dep.), each 0.1 s, at varying intervals. I 1 is the first-spike current; I N is the N th. ( D ) Relative ionic current ( I N / I 0 ) recorded over five consecutive cycles, where each cycle included 200 write spikes (200 mV, 0.1 s) and 200 erase spikes (0 mV, 0.1 s), with a read pulse between each spike. I 0 is the initial current; I N is the current after the N th spike. ( E ) Time traces of relative ionic current decay after a facilitation (200 mV, 10 s) and depression (0 mV, 10 s) voltage spikes. The current was measured before and after the spike with successive read pulses. I 0 is the ionic current reading before the spike, and I t is the current reading at subsequent time points. ( F ) STDP signals, implemented with Hebbian rules, showing ionic current changes (Δ I / I 0 ) as a function of relative activation timing (Δ t ). After the activation of two neurons, A and B, a series of erase (0 mV, 0.1 s) and write (200 mV, 0.1 s) spikes were applied, respectively. Δ I = I 1 − I 0 represents the change in ionic current read before ( I 0 ) and after ( I 1 ) activation. Inset: Example spike sequence with neuron A activating first (Δ t = 0.5 s). All experiments used 100 mM KCl droplets and a preset voltage of +130 mV. All read pulses were applied at Δ V s = +10 mV for 0.04 s.

To mimic short-term plasticity (STP) electric pulse patterns, we first applied paired voltage spikes to the device and recorded the resulting ion current spikes. Paired-pulse facilitation (PPF) and paired-pulse depression (PPD) refer to the phenomena where the response amplitude of the second stimulus spike ( I 2 ) is either higher (PPF) or lower (PPD) than that of the first spike ( I 1 ) ( 59 ). Two consecutive spikes of +200 or 0 mV applied to the DIS induced either an increase (PPF; Fig. 3B , top inset) or a decrease (PPD; Fig. 3B , bottom inset) in ion current (see also fig. S12 for the DIS response to voltage spikes). This behavior reflects the long ionic memory scale seen in the DIS I - V curves ( Fig. 1B ; see also text S2 and figs. S13 and S14 for additional analysis of the ion dynamics in the DIS).

The values of the PPF and PPD index ( I 2 / I I ) are approaching unity as the interval between the voltage spike interval (Δ t ) increases and the memory effects diminish ( Fig. 3B ). The ion current change is strongly correlated with the spike interval, following a biexponential relationship, characterized by two distinct time constants. For PPF, those fitted time constants τ 1 and τ 2 were 28 and 857 ms, respectively (τ 1 and τ 2 were 167 and 840 ms, respectively, for PPD). The different time constants for PPD and PPF suggest asymmetric changes in the DIS states around the preset voltage. These time constant values align with those observed in biological systems, where facilitation and depression of synaptic weights occur on a similar timescale, with τ 1 and τ 2 for PPF being ~40 and ~300 ms, respectively ( 59 ).

STP plays a crucial role in temporal filtering in the brain, where synaptic weights change in response to multiple spikes with varying rates—a phenomenon known as spike rate–dependent plasticity (SRDP). We have replicated this behavior in the DIS by applying 50 presynaptic voltage spikes with an intensity of +200 mV/0 mV, a duration of 0.1 s at varying intervals corresponding to frequencies ranging from 0.9 to 5 Hz ( Fig. 3C and fig. S12). In these experiments, the postsynaptic current decreased or increased as the pulses were close to each other while showing minimal changes when the pulses were far apart in the time domain. These differences in the dynamic response of the DIS also mirror the changes in synaptic weights that are characteristic for biological STP phenomena ( 59 ).

Synaptic behavior in the DIS is highly repeatable. Whereas a “write” voltage spike would increment the DIS ion current, which could then be reset to its original value with an “erase” spike, the stored value could also be accessed with a smaller “read” pulse. When we applied periodic writing spikes, we observed that the synaptic weight rapidly increased and then saturated with the number of writing pulses ( Fig. 3D ). Conversely, the synaptic weight decreased quickly when erase spikes were applied. This modification process was fully reversible, with the device maintaining its performance even after 2000 write-erase cycles ( Fig. 3D ). We also conducted dynamic monitoring of ion current changes following full facilitation/depression (write/erase) voltage spikes (10-s duration) ( Fig. 3E ). After a write (erase) spike, ion current jumped (dropped) and then gradually returned to the original value in the absence of further spikes, indicating a DIS memory retention timescale of ~20 s.

Reseaerchers demonstrated spike timing–dependent plasticity (STDP) as a Hebbian synaptic learning rule in various neural circuits in the brain, where the connection strength between pre- and postsynaptic neurons changed on the basis of the timing and order of incoming spikes (Δ t ) ( 60 , 61 ). To simulate this behavior, we applied a voltage time series ( 16 ) designed to emulate the behavior of two neurons to the DIS ( Fig. 3F and fig. S15). The activation of presynaptic neuron A was represented by a weak positive voltage pulse. Upon activation, we flipped the voltage, applying negative voltage spikes until the postsynaptic neuron B was activated, at which point positive voltage spikes were applied again. If neuron B activated first, then the sequence was reversed: Positive spikes were applied first, followed by negative spikes after neuron A was activated. We then compared the baseline ion current of the DIS to the current measured after five successive activation of neurons A and B, at different relative spike timing. When the presynaptic neuron spiked before the postsynaptic neuron, the ion current of the DIS increased, simulating the strengthening of synaptic connections between those neurons ( Fig. 3F ). Conversely, when the postsynaptic neuron spiked first, the ion current decreased, simulating the weakening of synaptic connections. In addition, longer interval between the spikes of the pre- and postsynaptic neurons produced smaller changes in ion current. This behavior is similar to that observed in nanofluidic memristors with graphite nanochannels ( 16 ) and closely resembles spatial perception tuning behavior in biological vision systems ( 62 ).

Measurements of the SRDP behavior across several droplet assemblies (fig. S16) indicate that normalized ionic current changes are preserved across a range of droplet volumes (~0.3 to 1.0 μl) and remain highly robust. This result suggests that the DIS could potentially be scaled down to enable further miniaturization ( 37 ). However, droplets that are too small may compromise system longevity due to droplet evaporation ( 63 ). In addition, we showed that synaptic weights can be efficiently modulated during facilitation and depression by adjusting the preset voltage value (fig. S17) where a lower preset voltage increased the facilitation behavior, and a higher preset voltage enhanced the depression behavior. Preset voltage values also regulated the asymmetry of Hebbian STDP rules, with a net bias toward facilitation at low preset voltages. We could also tune the synaptic plasticity of DIS by altering the lipid composition or droplet assembly configuration (fig. S18). This behavior is consistent with the ion dynamics modulation described in Fig. 2 and also mirrors biological synapses, where the lipid composition of neuronal cell membranes influences their function and, ultimately, the brain’s ability to reconfigure neuronal connectivity ( 64 ). Last, we note that, in contrast to previously reported solid-state or fluid-based synaptic devices that require high operating voltages ( 8 , 9 , 16 , 17 ), DIS devices operate at voltage much closer to that of the biological synapses (200 mV versus ~110 mV), demonstrating that our devices could potentially function as bioelectronic device components.

### Associative learning with DIS

Pavlovian conditioning, also known as classical conditioning or associative learning, is a form of implicit memory that operates unconsciously or procedurally ( 65 , 66 ), enabling biological species to learn and remember relationships between unrelated stimuli. Ivan Pavlov discovered this form of conditioning through his experiments with dogs ( 65 ). In Pavlov’s experiment ( Fig. 4A ), feeding food serves as the unconditioned stimulus (US), while the ringing bell and salivation are the neutral stimulus (NS) and unconditioned response (UR), respectively. Initially, the bell ringing does not induce salivation, whereas the presence of food (US) does. During training, the dog is repeatedly exposed to the sound of the bell (NS) followed by the presentation of food (US), creating an association between the two. Eventually, the bell alone [now termed the conditioned stimulus (CS)] triggers salivation, known as the conditioned response (CR). This process is called acquisition. However, if the CS is repeatedly presented without the US, then the association weakens, leading to extinction. Pavlovian conditioning is characterized by three key features (i) acquisition, where the CS and US are paired closely in time; (ii) extinction, where the CS is presented alone, leading to a decrease in the CR; and (iii) recovery, where retraining after extinction occurs more rapidly than the initial acquisition.

#### Fig. 4. Associative learning and reservoir computing in DIS.

( A ) Schematic of a Pavlov’s dog associative learning experiment. The bell and food correspond to low voltage spikes (100 mV, 0.1 s) and high voltage spikes (200 mV, 0.1 s), respectively. The preset voltage was 0 mV, and read pulses (Δ V s = +10 mV, 0.04 s) were used to measure the currents between spike intervals (0.3 s). See the main text for symbol explanation. ( B ) Pavlov’s dog experiment with DIS. The salivation threshold was set at I t /I 0 = 1.2. ( C ) The relative ionic currents ( I N / I 0 ) of DIS under 16 different 4-spike voltage inputs denoting different 4-bit strings. Here, a 0 and 1 correspond to erase (0 mV, 0.5 s) and write spikes (200 mV, 0.5 s), respectively. The preset voltage was +130 mV, and read pulses (Δ V s = +10 mV, 0.04 s) were used to measure the currents before and after each spike. Inset: An example of input voltage for “1001.” ( D ) Handwritten digit identification with DIS. An example digit (6) from the MNIST database downsampled to 20 × 22 pixels was sectioned into rows of four pixels, yielding 110 “4-bit” strings. These were sequentially applied to the single DIS, where the current responses formed the reservoir states. ( E ) Confusion matrix for the digit identification algorithm in (D). ( F ) Tic-tac-toe gameplay with DIS. Board state information X and O positions were encoded into binary strings with optional redundancy and applied to the single DIS. The corresponding current responses form the reservoir state vector for the gameplay. ( G ) Game performance of different agent architectures, represented as a percentage of the draws from the multiple games played against an ideal opponent.

To mimic Pavlovian conditioning behavior, we applied a voltage spike (100 mV) to the DIS to represent the “bell” (NS/CS), while a larger voltage spike (200 mV) represented the “food” (US) ( Fig. 4A ). Ion currents were recorded using a read pulse (10 mV, 0.04 s) where we defined a 20% ion current change as the threshold for the “salivation” response. We observed that the DIS exhibited associative learning and extinction behavior ( Fig. 4B ). Before training, applying the NS alone produced synaptic weight changes below the threshold, indicating that the DIS did not respond to the NS. In contrast, applying the US alone generated a synaptic weight above the threshold, triggering the UR. After pairing the bell (NS) and food (US) signals, the synaptic weight increased above the threshold, establishing an association between the NS and US. Following this training, the NS alone (now CS) would initially produce a synaptic weight above the threshold. After ~11 s, the synaptic weight gradually decayed below the threshold, leading to extinction of the associative behavior. As the association faded, the CS reverted to NS, and the synaptic weight returned to its original state. We also note that applying the NS (bell) immediately after an unpaired US (food) resulted in an ionic current above the threshold for ~6 s ( Fig. 4B and fig. S19). This time was shorter than the ~11-s memory time after paired training, supporting the formation of true associative memory between the CS and US.

### Reservoir computing with DIS

The short-term synaptic plasticity of DIS makes it an ideal candidate for reservoir computing: a brain-inspired algorithmic framework that leverages a fixed dynamic network, or “reservoir,” to transform complex temporal data into easily classifiable outputs ( 67 ). For a device to be suitable for reservoir computing, it must have two critical properties: short-term memory and nonlinear dynamics. As we demonstrated in previous sections, DIS exhibits both. In this work, we implemented a hybrid reservoir computing system, where a single DIS provided the reservoir functionality and the readout layer was implemented in software ( 20 , 68 – 72 ). The response of the DIS under different voltage pulses formed unique device states, which we then fed into the software-implemented readout layer to perform computing tasks. Unlike traditional neural networks, which require training the entire network, reservoir computing trains only a simple readout function to interpret the DIS’s output.

We began by processing 4-bit strings using a single DIS. We converted all 16 possible 4-bit combinations into voltage spikes, each lasting 0.5 s, with “0” and “1” represented by voltages of 0 and +200 mV, respectively ( Fig. 4C ). The spikes were spaced with 0.5-s intervals, during which a preset voltage of +130 mV was maintained. Because of the nonlinear PPF/PPD characteristics of synaptic plasticity, the DIS generated 16 distinct reservoir states reflected in ion current changes, with minimal variability across devices, as indicated by the SD from five separate runs ( Fig. 4C ). The final state of the reservoir was influenced not only by the last input but also by the memory of its previous state, suggesting the presence of lateral connections within the DIS reservoir. Different spike durations (0.1- or 1.0-s on/off times) were also used to process 4-bit strings, producing distinct ionic current states depending on the interplay between learning and forgetting behaviors (fig. S20). We estimate the energy consumption of a single DIS per spike to be 4 to 8 pJ, accounting for both capacitive energy storage and resistive dissipation (text S3). Although this value is higher than that of biological neural spikes (~0.1 to 10 fJ) ( 73 ), it is comparable to, or even lower than, most previously reported electron- and ion-based artificial synapses used in reservoir computing (table S1). Further reductions in energy consumption may be achieved by decreasing droplet size (which reduces bilayer capacitance) and minimizing spike duration.

With this DIS reservoir, we first implemented a benchmarking protocol ( 20 , 68 – 72 ) for classifying handwritten digits (0 to 9) from the Modified National Institute of Standards and Technology (MNIST) database ( 74 ). We encoded each 22 × 20 pixel MNIST image into 110 strings of four bits, which generated analog reservoir states from the response of a single DIS (see text S4 and also Fig. 4D and fig. S21, digit “6” as an example). We then implemented an in silico, single-layer fully connected neural network with a 110 × 10 architecture to map these reservoir states to digit labels (0 to 9). The network was trained on 40,000 handwritten digits from the MNIST training dataset. During each epoch, we adjusted the readout weights to improve classification accuracy on the training set, while we monitored the performance separately on the 4000-digit validation set. We then used a separate 4000-digit test set to evaluate the final accuracy. The system requires far less synaptic weight parameters due to a 4× decrease in the number of inputs after DIS-based reduction in data dimensions. During training, the DIS-based recognition system converged rapidly, achieving 86.2% accuracy on the test set after only 20 epochs and minimal computational time ( Fig. 4E and fig. S21). This accuracy is comparable to, and in many cases exceeds, previously reported results using similar protocols with single-layer neural networks in semiconducting memristor-based systems (83 to 91%) and solid-state nanochannel memristor-based systems (81%) (table S1). Most misclassifications occurred for digits “5,” “8,” and “3,” a challenge that human observers also faced at the 22 × 20 resolution. The system’s performance can be further modified by adjusting stimulation parameters such as spike amplitude, duration, and frequency. We explored the effects of different spike durations (0.1 and 1.0 s), achieving classification accuracies of 82.4 and 84.3%, respectively (fig. S21). We found that shorter training resulted in slower convergence rates but did not notably alter the accuracy, suggesting that DIS can facilitate fast and energy-efficient computing.

Handwritten digit recognition is relatively stable to pixel errors—if you flip a bit here or there, the digit’s overall shape does not change. We were interested to see whether we can use DIS reservoir–based encoding in a task where each individual bit value is critically important. Specifically, we looked at the game of tic-tac-toe ( Fig. 4G and fig. S22). We used a simulated network of DIS units to encode each board position and trained an agent to play the game using the outputs from the network to select the next move (see also text S5 for details). We modeled each unit in the network based on the measurements of single physical DIS unit. Each square of the board can have three states: “X,” “O,” and empty. We capture these states in a series of 18 bits: writing 0 for each X and 1 otherwise and once for Os.

Our first intuition was to encode each board square information once. However, DIS noise can produce different output current values for the same DIS configurations. To mitigate this issue, we added redundancy in the representation by repeating each row’s bits R times. We varied R from 1 and 4, which produced between 5 and 18 ( N ) 4-bit vectors and the corresponding DIS states to represent a single board configuration. For each 4-bit vector, we obtained our DIS response and built a single-layer fully connected neural network of size N × 10 to map the states to individual squares on the board. The agent then selected an empty square with the highest value from the neural network to make the next move. The 10th network output (omitted from the figure) is needed for training and produces the expected outcome of the game ( Fig. 4F and see also text S5).

We defined and trained the network in silico using the Proximal Policy Optimization (PPO) algorithm with invalid action masking (see text S5 for details) ( 75 , 76 ). This algorithm is a reinforcement-learning method, where the network learns to maximize the reward—in this case, winning the game. We trained the agent to play the game by playing it against an optimal tic-tac-toe agent (OA), which always selects the best move by doing a brute-force search to the end of the game. The PPO algorithm adjusts the network weights after each move. Because of the random noise in the DIS readouts, the same board position can result in different output values, which can affect the game. To mitigate the overall noise effect, we evaluated the trained agent performance in a 10,000 games match between the agent and the OA and measured the success by the percentage of games that ended in a draw (since forcing a draw against an OA is the best possible outcome). Each match takes ~6.5 s on a MacBook Pro. Agents with redundancy R set to 3 and 4 learned to play the game perfectly, matching the OA agent’s performance ( Fig. 4G and fig. S22B). In contrast, systems with R set to 1 and 2 did not fare as well, drawing only 89 and 93% of the games, respectively. To further examine the effect of the DIS noise on the network, we compared the performance of our network with a separate version of the agent where we did not add noise and did not repeat any bits. Unexpectedly, the system without the input noise performed the worst, drawing only 71% of the games, indicating that the noise of the DIS network was highly beneficial for the learning process.

## DISCUSSION

In this work, we have demonstrated that a simple ionic synapse based on a droplet interface bilayer, which shows coupled memristive and memcapacitive characteristics, can be configured to exhibit sophisticated neuromorphic behaviors. Nonequilibrium ion dynamics in these droplet interfaces, governed by the voltage-dependent capacitance and resistance of the bilayer, creates the ionic memory effects that enable neuromorphic functionality. Further experimental and modeling efforts should help to fully elucidate the ion transport pathways and complex dynamics at the droplet interface and better understand the origin of the observed I - V hysteresis and corresponding memory mechanism. These devices also demonstrate stable and reliable modulation of ion dynamics, which can achieve continuously adjustable multiple states and replicate various functions of biological synapses, such as PPF/PPD and SRDP. We also demonstrated that this system implements basic learning algorithms such as Hebb’s rule as well as more sophisticated learning behaviors such as “Pavlov’s dog” associative learning with the salient features of learning and forgetting. Furthermore, we showed that DIS can be used for reservoir computing where temporal signals encoded as voltage spike trains were processed by DIS and subsequently classified in silico using a simple readout function. Unexpectedly, we found that DIS-based reservoir performance was comparable to that of conventional solid-state platforms, and the noise inherent to this device actually produced enhanced performance. We performed these demonstrations using a single DIS (i.e., one droplet pair) as the analog computing element, generating reservoir states for computing tasks. Notably, the platform is inherently scalable to networks of droplets. Expanding to multiple DIS units (e.g., interconnected droplets or parallel arrays of DIS elements) could considerably increase computational complexity and parallelism, analogous to increasing the number of neurons and synapses in a biological neural network.

Further advancements are necessary to improve the performance, stability, scalability, and energy efficiency of DIS for neuromorphic ionic computing. One key challenge lies in synaptic plasticity retention and sensitivity: The current memory duration remains much too short for long-term plasticity, and the potentiation and depression responses are neither rapid nor pronounced enough to support high-speed computing. A promising strategy to address these limitations is the integration of engineered memristive ion channels into the bilayers to optimize ion conductance ( 27 , 46 ). However, stable and controlled incorporation of these channels is essential to preserve system robustness and reproducibility. Another limitation arises from the inherently liquid nature of the droplet assemblies in oil, which compromises long-term device durability. Potential solutions include the use of hydrogel scaffolds, polymer-stabilized bilayers, or encapsulated oil phases to enhance structural integrity and extend operational lifetimes ( 23 , 37 ). Scalability also presents a critical challenge. Current droplet-based systems require precise manual assembly and time-consuming deposition. Emulsion-based self-assembly ( 77 ) offers a promising route for fabricating dense, interconnected droplet networks. However, managing network complexity and ensuring reproducibility will be critical for reliable operation in such high-density architectures. Last, energy consumption remains a critical benchmark for artificial synapses and must be a central consideration during system optimization. Strategies such as miniaturizing droplet size to reduce membrane capacitance ( 37 ), incorporating efficient ion channels to enhance ionic conductance, and constructing parallel DIS arrays to distribute computational load can collectively enable operation at lower voltages with shorter pulse durations, thereby minimizing both charging energy and dissipative losses per synaptic event. Addressing these critical challenges will be essential for advancing DIS networks toward scalable, energy-efficient, and high-performance neuromorphic ionic computing platforms.

## MATERIALS AND METHODS

### Materials

The DPhPC lipids and SM were obtained from Avanti Polar Lipids Inc., USA. Potassium chloride (KCl), calcium chloride (CaCl 2 ), tris base (tris), EDTA, cholesterol, α-HL from Staphylococcus aureus , hexadecane, low-melt agarose gel, and silver wires were sourced from Sigma-Aldrich, USA. The Fluo-8 sodium salt dye was obtained from AAT Bioquest, USA. The Di-8-ANEPPS dye was obtained from Thermo Fisher Scientific, USA.

### Fabrication of DIS

Droplet interface bilayer was formed between two aqueous droplets immersed in hexadecane oil and lined with a lipid monolayer using the “lipid in” technique. First, to prepare the ~100-nm-diameter DPhPC large unilamellar vesicles (LUVs), 2 mg of DPhPC lipids dissolved in chloroform was placed into a glass vial. For different bilayer compositions, the total amount of DPhPC, cholesterol, and SM was kept at 2 mg while varying their mass ratios. The solvent was evaporated under an air stream and further dried overnight in a vacuum desiccator. Then, 1 ml of buffer was added to the desiccated lipid film to achieve a final lipid concentration of 2 mg/ml after a 30-s bath sonication. Unless otherwise noted, the buffer solutions in the droplets were 100 mM KCl, 10 mM tris, and 1 mM EDTA at pH 7.5. The mixtures were incubated at ambient temperature for 30 min. To form unilamellar vesicles, the samples underwent 7 freeze-thaw cycles, involving rapid freezing in liquid nitrogen and subsequent thawing at 50°C. The samples were then extruded through 100-nm pore-sized polycarbonate membranes 21 times using a mini-extruder (Avanti Polar Lipids).

Next, two 100-μm-diameter Ag/AgCl electrodes with ball-ended tips were made hydrophilic by coating with low-melt agarose in KCl buffer (3%, w/v). The electrodes were affixed to micromanipulators (NMN-21, Narishige) mounted onto an inverted optical microscope (Leica DMi1) and connected to a patch-clamp amplifier headstage input and ground. Approximately 600-nl droplets of LUV solution were carefully placed on the electrodes in the hexadecane oil bath using a micropipette. For reconstitution of α-HL in the bilayer, a diluted α-HL stock solution (0.5 mg/ml reduced to 1 μg/ml) was added to the LUV solution before droplet formation.

The droplets were incubated for at least 5 min to allow the formation of a self-assembled lipid monolayer. During this process, the droplets sagged slightly away from the electrode, becoming relatively free from strong electrode adhesion. Subsequently, the droplets were gently brought together to form a bilayer at the interface, which was confirmed by optical microscopy imaging and membrane capacitance measurements under an applied triangular voltage wave. The relative freedom of the droplets from the electrode ensures that the electrode-droplet interfaces do not interfere with the bilayer geometry or its structural response under the applied voltages (movie S1).

### Electrical measurements

All currents were recorded using an Axopatch 200B patch-clamp amplifier coupled with a 1550B data acquisition system (Molecular Devices), operating at a low band-pass filter frequency of 1 kHz. For all measurements, droplets and measurement probes were placed under a laboratory-made Faraday cage to minimize environmental noise.

To measure the steady-state bilayer capacitance, a low-amplitude triangular voltage wave (fig. S1) with a sampling frequency of 100 kHz was supplied. For each preset voltage, the triangular wave voltage was centered at the preset voltage, and measurements were performed after the bilayer had sufficiently stabilized.

To record the I - V characteristics, custom Axopatch protocols were used to apply periodic triangular voltage waves (e.g., fig. S2). The ion current was then obtained by averaging the ion current traces using a custom Igor Pro script. The sampling frequency during measurements was 1 kHz unless otherwise noted.

For the voltage spike studies, custom Axopatch protocols were used to apply different voltage spike patterns [e.g., potentiation and depression (fig. S12) and Hebbian rule (fig. S15)]. The sampling frequency during these measurements was 1 kHz unless otherwise noted, and the peak value of the generated ion current for each voltage spike was used for the synaptic plasticity analysis.

### Calcium dye assay

Two types of LUV solutions were prepared: one containing 1 M KCl, 10 mM tris, and 1 mM EDTA (pH 7.5), and the other containing 0.67 M CaCl 2 , 10 mM tris, and 1 mM EDTA (pH 7.5). Fluo-8 (40 μM) was added to the KCl-containing LUV solution before droplet deposition. After the DIS was formed, the left droplet contained 1 M KCl and 40 μM Fluo-8, while the right droplet contained 0.67 M CaCl 2 (to maintain osmotic balance between the two droplets). Fluorescence excitation was performed at 488 nm using a Nikon D-LEDI Fluorescence light-emitting diode system. Images were acquired using an inverted microscope (Nikon Eclipse Ti2-A, CFI60 Plan Fluor 20× objective) and a DS-10 camera. Exposure times ranged from 5 to 100 ms.

### 4-Bit string measurements

All 2 4 = 16 unique 4-bit voltage spike sequences were applied to the DIS, with a 30-s interval between each sequence. Each voltage train consisted of four spikes (0.5 s each), with 0.5 s between spikes. Logical 0 and 1 were represented by erase (0 mV, 0.5 s) and write (200 mV, 0.5 s) spikes, respectively. A preset voltage of +130 mV was used before spike application. To measure the ionic current response, five short read pulses (Δ V s = +10 mV, 0.04 s each) were applied before and after each spike. The average peak current from the five read pulses was taken as the ionic current response of the DIS. This procedure was repeated for five independent DIS devices. The total estimated time for the full measurement protocol was ~2800 s. The normalized ionic currents and corresponding SDs were used to construct the reservoir states that were input into the readout layer for downstream tasks. We also process the 4-bit strings at two additional timescales (fig. S20). In the short-time scenario, each voltage spike lasted 0.1 s with 0.1-s intervals; a single read pulse was used before and after each spike. In the long-time scenario, each spike lasted 1.0 s with 1.0-s intervals; 10 read pulses were used before and after each spike.

### Reservoir computing implementation

We implemented a hybrid reservoir computing framework using a single DIS device as the physical reservoir and a software-based readout layer. Terminology related to reservoir computing is summarized in table S2. We emulated multinode behavior by sequentially applying input-encoded voltage-spike patterns and then recording the resulting ionic current responses as reservoir states. The only training was the digital readout, enabling efficient nonlinear processing with flexible output design.

To evaluate classification performance, we used the MNIST dataset and trained a digit classifier. Specifically, we downsampled MNIST digit images (28 × 28 pixels) to 22 × 20 binary pixels and then flattened each image into a 440-bit sequence. We partitioned this sequence into 110 4-bit strings. Each 4-bit input was encoded as a voltage-spike pattern and applied to the DIS. We recorded the ionic current response after each application to generate 110 analog reservoir states per image. We passed these states to a fully connected, single-layer neural network (110 × 10) trained via supervised learning. The readout function used softmax regression and was optimized using cross-entropy loss. We trained for 20 epochs on 40,000 MNIST samples and then evaluated 4000 samples. The training required ~7.3 s on an Intel Core i7-13700F CPU.

For the reinforcement learning task, we encoded the board states from a 3 × 3 tic-tac-toe game into binary strings representing X and O positions. These strings were converted into 4-bit segments and sequentially applied to the single DIS. The corresponding current responses formed the reservoir state vector. This state vector was input into a policy network trained using the PPO algorithm with invalid action masking. The network produced move probabilities and was optimized using advantage-based policy gradients. Reinforcement learning over 1 million steps (about 140,000 games) took ~20 min on an M1 MacBook Pro.

## Acknowledgments

Funding: The work on DIS formation and memory mechanism was supported by the US Department of Energy, Office of Basic Energy Sciences, Division of Materials Science and Engineering under award SCW1607 at the Lawrence Livermore National Laboratory (LLNL). Reservoir computing work at LLNL was supported by the Interlab LDRD program under award 25ERD050. A.L.’s work was supported in part by the US Army; statements and opinions expressed do not necessarily reflect the position or the policy of the United States Government, and no official endorsement should be inferred. Work at the Molecular Foundry was supported by the Office of Science, Office of Basic Energy Sciences, of the US Department of Energy under contract DE-AC02-05CH11231. Work at the Lawrence Livermore National Laboratory was performed under the auspices of the US DOE under contract DE-AC52-07NA27344.

Author contributions: Z.L. and A.N. designed the experiments. Z.L., A.L., and A.N. wrote the manuscript draft. Z.L. and S.K.M. performed all the experiments and data analysis. Z.L., J.X., and Y.L. implemented the handwritten digit identification algorithm. A.L. and N.N. implemented the tic-tac-toe game algorithm. All authors commented on the results and participated in the editing of the manuscript.

Competing interests: The authors declare that they have no competing interests.

Data and materials availability: All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials. All data presented in this work and the Python code for reservoir computing also have been deposited to Figshare and are available at https://DOI.org/10.6084/m9.figshare.28901918 .

## Supplementary Materials

### The PDF file includes:

Supplementary Text

Figs. S1 to S22

Tables S1 and S2

Legend for movie S1

References

### Other Supplementary Material for this manuscript includes the following:

Movie S1

## REFERENCES AND NOTES

- 1. Markov I. L., 
Limits on fundamental limits to computation. Nature
512, 
147–154 (2014). [ DOI ] [ PubMed ] [ Google Scholar ]

- 2. Merolla P. A., Arthur J. V., Alvarez-Icaza R., Cassidy A. S., Sawada J., Akopyan F., Jackson B. L., Imam N., Guo C., Nakamura Y., Brezzo B., Vo I., Esser S. K., Appuswamy R., Taba B., Amir A., Flickner M. D., Risk W. P., Manohar R., Modha D. S., 
A million spiking-neuron integrated circuit with a scalable communication network and interface. Science
345, 
668–673 (2014). [ DOI ] [ PubMed ] [ Google Scholar ]

- 3. L. Squire, D. Berg, F. E. Bloom, S. Du Lac, A. Ghosh, N. C. Spitzer, Fundamental Neuroscience (Academic Press, 2012). [ Google Scholar ]

- 4. Schuman C. D., Kulkarni S. R., Parsa M., Mitchell J. P., Date P., Kay B., 
Opportunities for neuromorphic computing algorithms and applications. Nat. Comput. Sci.
2, 
10–19 (2022). [ DOI ] [ PubMed ] [ Google Scholar ]

- 5. He K., Wang C., He Y., Su J., Chen X., 
Artificial neuron devices. Chem. Rev.
123, 
13796–13865 (2023). [ DOI ] [ PubMed ] [ Google Scholar ]

- 6. Mead C., 
Neuromorphic electronic systems. Proc. IEEE
78, 
1629–1636 (1990). [ Google Scholar ]

- 7. Chua L., 
Memristor-the missing circuit element. IEEE Trans. Circuit Theory
18, 
507–519 (1971). [ Google Scholar ]

- 8. Jo S. H., Chang T., Ebong I., Bhadviya B. B., Mazumder P., Lu W., 
Nanoscale memristor device as synapse in neuromorphic systems. Nano Lett.
10, 
1297–1301 (2010). [ DOI ] [ PubMed ] [ Google Scholar ]

- 9. Strukov D. B., Snider G. S., Stewart D. R., Williams R. S., 
The missing memristor found. Nature
453, 
80–83 (2008). [ DOI ] [ PubMed ] [ Google Scholar ]

- 10. Kudithipudi D., Schuman C., Vineyard C. M., Pandit T., Merkel C., Kubendran R., Aimone J. B., Orchard G., Mayr C., Benosman R., Hays J., Young C., Bartolozzi C., Majumdar A., Cardwell S. G., Payvand M., Buckley S., Kulkarni S., Gonzalez H. A., Cauwenberghs G., Thakur C. S., Subramoney A., Furber S., 
Neuromorphic computing at scale. Nature
637, 
801–812 (2025). [ DOI ] [ PubMed ] [ Google Scholar ]

- 11. Lanza M., Pazos S., Aguirre F., Sebastian A., Le Gallo M., Alam S. M., Ikegawa S., Yang J. J., Vianello E., Chang M.-F., Molas G., Naveh I., Ielmini D., Liu M., Roldan J. B., 
The growing memristor industry. Nature
640, 
613–622 (2025). [ DOI ] [ PubMed ] [ Google Scholar ]

- 12. Marković D., Mizrahi A., Querlioz D., Grollier J., 
Physics for neuromorphic computing. Nat. Rev. Phys.
2, 
499–510 (2020). [ Google Scholar ]

- 13. Zhang W., Gao B., Tang J., Yao P., Yu S., Chang M.-F., Yoo H.-J., Qian H., Wu H., 
Neuro-inspired computing chips. Nat. Electron.
3, 
371–382 (2020). [ Google Scholar ]

- 14. Aguirre F., Sebastian A., Le Gallo M., Song W., Wang T., Yang J. J., Lu W., Chang M.-F., Ielmini D., Yang Y., Mehonic A., Kenyon A., Villena M. A., Roldán J. B., Wu Y., Hsu H.-H., Raghavan N., Suñé J., Miranda E., Eltawil A., Setti G., Smagulova K., Salama K. N., Krestinskaya O., Yan X., Ang K.-W., Jain S., Li S., Alharbi O., Pazos S., Lanza M., 
Hardware implementation of memristor-based artificial neural networks. Nat. Commun.
15, 
1974 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Robin P., Kavokine N., Bocquet L., 
Modeling of emergent memory and voltage spiking in ionic transport through angstrom-scale slits. Science
373, 
687–691 (2021). [ DOI ] [ PubMed ] [ Google Scholar ]

- 16. Robin P., Emmerich T., Ismail A., Niguès A., You Y., Nam G.-H., Keerthi A., Siria A., Geim A. K., Radha B., Bocquet L., 
Long-term memory and synapse-like dynamics in two-dimensional nanofluidic channels. Science
379, 
161–167 (2023). [ DOI ] [ PubMed ] [ Google Scholar ]

- 17. Xiong T., Li C., He X., Xie B., Zong J., Jiang Y., Ma W., Wu F., Fei J., Yu P., Mao L., 
Neuromorphic functions with a polyelectrolyte-confined fluidic memristor. Science
379, 
156–161 (2023). [ DOI ] [ PubMed ] [ Google Scholar ]

- 18. Noy A., Li Z., Darling S. B., 
Fluid learning: Mimicking brain computing with neuromorphic nanofluidic devices. Nano Today
53, 
102043 (2023). [ Google Scholar ]

- 19. Emmerich T., Teng Y., Ronceray N., Lopriore E., Chiesa R., Chernev A., Artemov V., Di Ventra M., Kis A., Radenovic A., 
Nanofluidic logic with mechano-ionic memristive switches. Nat. Electron.
7, 
271–278 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 20. Kamsma T. M., Kim J., Kim K., Boon W. Q., Spitoni C., Park J., van Roij R., 
Brain-inspired computing with fluidic iontronic nanochannels. Proc. Natl. Acad. Sci. U.S.A.
121, 
e2320242121 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 21. Yu L. J., Li X. P., Luo C. Y., Lei Z. K., Wang Y. L., Hou Y. Q., Wang M., Hou X., 
Bioinspired nanofluidic iontronics for brain-like computing. Nano Res.
17, 
503–514 (2024). [ Google Scholar ]

- 22. Xu G., Zhang M., Mei T., Liu W., Wang L., Xiao K., 
Nanofluidic ionic memristors. ACS Nano
18, 
19423–19442 (2024). [ DOI ] [ PubMed ] [ Google Scholar ]

- 23. Makhoul-Mansour M. M., Freeman E. C., 
Droplet-based membranous soft materials. Langmuir
37, 
3231–3247 (2021). [ DOI ] [ PubMed ] [ Google Scholar ]

- 24. Stephenson E. B., Korner J. L., Elvira K. S., 
Challenges and opportunities in achieving the full potential of droplet interface bilayers. Nat. Chem.
14, 
862–870 (2022). [ DOI ] [ PubMed ] [ Google Scholar ]

- 25. Makhoul-Mansour M. M., Maraj J. J., Sarles S. A., 
Bioderived materials for stimuli-responsive, adaptive, and neuromorphic systems: A perspective. J. Compos. Mater.
57, 
659–678 (2023). [ Google Scholar ]

- 26. Deng X., Qi C., Meng S., Dong H., Wang T., Liu Z., Kong T., 
All-aqueous embedded 3D printing for freeform fabrication of biomimetic 3D constructs. Adv. Mater.
36, 
e2406825 (2024). [ DOI ] [ PubMed ] [ Google Scholar ]

- 27. Najem J. S., Taylor G. J., Weiss R. J., Hasan M. S., Rose G., Schuman C. D., Belianinov A., Collier C. P., Sarles S. A., 
Memristive ion channel-doped biomembranes as synaptic mimics. ACS Nano
12, 
4702–4711 (2018). [ DOI ] [ PubMed ] [ Google Scholar ]

- 28. Najem J. S., Hasan M. S., Williams R. S., Weiss R. J., Rose G. S., Taylor G. J., Sarles S. A., Collier C. P., 
Dynamical nonlinear memory capacitance in biomimetic membranes. Nat. Commun.
10, 
3239 (2019). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 29. Bolmatov D., Katsaras J., Patrick Collier C., 
Heterosynaptic plasticity in memristive and memcapacitive lipid bilayers: A snapshot review. MRS Adv.
9, 
565–573 (2024). [ Google Scholar ]

- 30. Collier C. P., Bolmatov D., Lydic R., Katsaras J., 
Neuronal plasma membranes as supramolecular assemblies for biological memory. Langmuir
41, 
2973–2979 (2025). [ DOI ] [ PubMed ] [ Google Scholar ]

- 31. Koner S., Najem J. S., Hasan M. S., Sarles S. A., 
Memristive plasticity in artificial electrical synapses via geometrically reconfigurable, gramicidin-doped biomembranes. Nanoscale
11, 
18640–18652 (2019). [ DOI ] [ PubMed ] [ Google Scholar ]

- 32. Maraj J. J., Haughn K. P. T., Inman D. J., Sarles S. A., 
Sensory adaptation in biomolecular memristors improves reservoir computing performance. Adv. Intell. Syst.
5, 
2300049 (2023). [ Google Scholar ]

- 33. Makhoul Mansour M., Maraj J. J., Pyron R. J., Barrera F. N., Sarles S. A., 
Biomolecular neuristors from functionalized lipid membranes. Adv. Funct. Mater.
34, 
2409296 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Scott H. L., Bolmatov D., Podar P. T., Liu Z., Kinnun J. J., Doughty B., Lydic R., Sacci R. L., Collier C. P., Katsaras J., 
Evidence for long-term potentiation in phospholipid membranes. Proc. Natl. Acad. Sci. U.S.A.
119, 
e2212195119 (2022). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 35. Hossain M. R., Mohamed A. S., Armendarez N. X., Najem J. S., Hasan M. S., 
Biomembrane-based memcapacitive reservoir computing system for energy-efficient temporal data processing. Adv. Intell. Syst.
5, 
2300346 (2023). [ Google Scholar ]

- 36. Mohamed A. S., Dhungel A., Hasan M. S., Najem J. S., 
Intrinsic voltage offsets in memcapacitive biomembranes enable high-performance physical reservoir computing. ACS Appl. Eng. Mater.
2, 
2118–2130 (2024). [ Google Scholar ]

- 37. Zhang Y., Tan C. M. J., Toepfer C. N., Lu X., Bayley H., 
Microscale droplet assembly enables biocompatible multifunctional modular iontronics. Science
386, 
1024–1030 (2024). [ DOI ] [ PubMed ] [ Google Scholar ]

- 38. Zhang Y., Riexinger J., Yang X., Mikhailova E., Jin Y., Zhou L., Bayley H., 
A microscale soft ionic power source modulates neuronal network activity. Nature
620, 
1001–1006 (2023). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 39. Zhang Y., Sun T., Yang X., Zhou L., Tan C. M. J., Lei M., Bayley H., 
A microscale soft lithium-ion battery for tissue stimulation. Nat. Chem. Eng.
1, 
691–701 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 40. Leptihn S., Castell O. K., Cronin B., Lee E. H., Gross L. C., Marshall D. P., Thompson J. R., Holden M., Wallace M. I., 
Constructing droplet interface bilayers from the contact of aqueous droplets in oil. Nat. Protoc.
8, 
1048–1057 (2013). [ DOI ] [ PubMed ] [ Google Scholar ]

- 41. S. P. Adhikari, M. P. Sah, H. Kim, L. O. Chua, Three Fingerprints of Memristor (Springer International Publishing, 2019), pp. 165–196. [ Google Scholar ]

- 42. Sun B., Chen Y., Xiao M., Zhou G., Ranjan S., Hou W., Zhu X., Zhao Y., Redfern S. A. T., Zhou Y. N., 
A unified capacitive-coupled memristive model for the nonpinched current-voltage hysteresis loop. Nano Lett.
19, 
6461–6465 (2019). [ DOI ] [ PubMed ] [ Google Scholar ]

- 43. Sacci R. L., Scott H. L., Liu Z., Bolmatov D., Doughty B., Katsaras J., Collier C. P., 
Disentangling memristive and memcapacitive effects in droplet interface bilayers using dynamic impedance spectroscopy. Adv. Electron. Mater.
8, 
2200121 (2022). [ Google Scholar ]

- 44. Markin V. S., Volkov A. G., Chua L., 
An analytical model of memristors in plants. Plant Signal. Behav.
9, 
e972887 (2014). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 45. Volkov A. G., Tucket C., Reedus J., Volkova M. I., Markin V. S., Chua L., 
Memristors in plants. Plant Signaling Behav.
9, 
e28152 (2014). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 46. Paulo G., Sun K., Di Muccio G., Gubbiotti A., Rocca B. M., Geng J., Maglia G., Chinappi M., Giacomello A., 
Hydrophobically gated memristive nanopores for neuromorphic applications. Nat. Commun.
14, 
8390 (2023). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 47. Bu Y., Ahmed Z., Yobas L., 
A nanofluidic memristor based on ion concentration polarization. Analyst
144, 
7168–7172 (2019). [ DOI ] [ PubMed ] [ Google Scholar ]

- 48. Hodgkin A. L., Huxley A. F., Katz B., 
Measurement of current-voltage relations in the membrane of the giant axon of loligo. J. Physiol.
116, 
424–448 (1952). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 49. El-Beyrouthy J., Makhoul-Mansour M. M., Taylor G., Sarles S. A., Freeman E. C., 
A new approach for investigating the response of lipid membranes to electrocompression by coupling droplet mechanics and membrane biophysics. J. R. Soc. Interface
16, 
20190652 (2019). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 50. Di Ventra M., Pershin Y. V., Chua L. O., 
Circuit elements with memory: Memristors, memcapacitors, and meminductors. Proc. IEEE
97, 
1717–1724 (2009). [ Google Scholar ]

- 51. Yin Z., Tian H., Chen G., Chua L. O., 
What are memristor, memcapacitor, and meminductor?
IEEE Trans. Circuits Syst. II Express Briefs
62, 
402–406 (2015). [ Google Scholar ]

- 52. Taylor G. J., Venkatesan G. A., Collier C. P., Sarles S. A., 
Direct in situ measurement of specific capacitance, monolayer tension, and bilayer tension in a droplet interface bilayer. Soft Matter
11, 
7592–7605 (2015). [ DOI ] [ PubMed ] [ Google Scholar ]

- 53. Kotnik T., Rems L., Tarek M., Miklavčič D., 
Membrane electroporation and electropermeabilization: Mechanisms and models. Annu. Rev. Biophys.
48, 
63–91 (2019). [ DOI ] [ PubMed ] [ Google Scholar ]

- 54. Huang S., Romero-Ruiz M., Castell O. K., Bayley H., Wallace M. I., 
High-throughput optical sensing of nucleic acids in a nanopore array. Nat. Nanotechnol.
10, 
986–991 (2015). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 55. Ohvo-Rekilä H., Ramstedt B., Leppimäki P., Peter Slotte J., 
Cholesterol interactions with phospholipids in membranes. Prog. Lipid Res.
41, 
66–97 (2002). [ DOI ] [ PubMed ] [ Google Scholar ]

- 56. Lingwood D., Simons K., 
Lipid rafts as a membrane-organizing principle. Science
327, 
46–50 (2010). [ DOI ] [ PubMed ] [ Google Scholar ]

- 57. Allen J. A., Halverson-Tamboli R. A., Rasenick M. M., 
Lipid raft microdomains and neurotransmitter signalling. Nat. Rev. Neurosci.
8, 
128–140 (2007). [ DOI ] [ PubMed ] [ Google Scholar ]

- 58. N. Wald, E. Amrani, A. Drori, S. Kvatinsky, VLSI-SoC: System-on-Chip in the Nanoscale Era – Design , Verification and Reliability , T. Hollstein, J. Raik, S. Kostin, A. Tšertov, I. O’Connor, R. Reis, Eds. (Springer International Publishing, 2017), pp. 24–40.

- 59. Zucker R. S., Regehr W. G., 
Short-term synaptic plasticity. Annu. Rev. Physiol.
64, 
355–405 (2002). [ DOI ] [ PubMed ] [ Google Scholar ]

- 60. Feldman D. E., 
The spike-timing dependence of plasticity. Neuron
75, 
556–571 (2012). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 61. Caporale N., Dan Y., 
Spike timing-dependent plasticity: A hebbian learning rule. Annu. Rev. Neurosci.
31, 
25–46 (2008). [ DOI ] [ PubMed ] [ Google Scholar ]

- 62. Fu Y.-X., Djupsund K., Gao H., Hayden B., Shen K., Dan Y., 
Temporal specificity in the cortical plasticity of visual space representation. Science
296, 
1999–2003 (2002). [ DOI ] [ PubMed ] [ Google Scholar ]

- 63. Boreyko J. B., Mruetusatorn P., Sarles S. A., Retterer S. T., Collier C. P., 
Evaporation-induced buckling and fission of microscale droplet interface bilayers. J. Am. Chem. Soc.
135, 
5545–5548 (2013). [ DOI ] [ PubMed ] [ Google Scholar ]

- 64. Puchkov D., Haucke V., 
Greasing the synaptic vesicle cycle by membrane lipids. Trends Cell Biol.
23, 
493–503 (2013). [ DOI ] [ PubMed ] [ Google Scholar ]

- 65. I. P. Pavlov, Lectures on Conditioned Reflexes (International Publishers, 1928), vol. 1. [ Google Scholar ]

- 66. Kandel E. R., 
The molecular biology of memory storage: A dialogue between genes and synapses. Science
294, 
1030–1038 (2001). [ DOI ] [ PubMed ] [ Google Scholar ]

- 67. Liang X., Tang J., Zhong Y., Gao B., Qian H., Wu H., 
Physical reservoir computing with emerging electronics. Nat. Electron.
7, 
193–206 (2024). [ Google Scholar ]

- 68. Du C., Cai F., Zidan M. A., Ma W., Lee S. H., Lu W. D., 
Reservoir computing using dynamic memristors for temporal information processing. Nat. Commun.
8, 
2204 (2017). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 69. Midya R., Wang Z., Asapu S., Zhang X., Rao M., Song W., Zhuo Y., Upadhyay N., Xia Q., Yang J. J., 
Reservoir computing using diffusive memristors. Adv. Intell. Syst.
1, 
1900084 (2019). [ Google Scholar ]

- 70. Jang Y. H., Kim W., Kim J., Woo K. S., Lee H. J., Jeon J. W., Shim S. K., Han J., Hwang C. S., 
Time-varying data processing with nonvolatile memristor-based temporal kernel. Nat. Commun.
12, 
5727 (2021). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 71. Nishioka D., Tsuchiya T., Namiki W., Takayanagi M., Imura M., Koide Y., Higuchi T., Terabe K., 
Edge-of-chaos learning achieved by ion-electron-coupled dynamics in an ion-gating reservoir. Sci. Adv.
8, 
eade1156 (2022). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 72. Yamazaki Y., Kinoshita K., 
Photonic physical reservoir computing with tunable relaxation time constant. Adv. Sci.
11, 
2304804 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 73. Laughlin S. B., de Ruyter van Steveninck R. R., Anderson J. C., 
The metabolic cost of neural information. Nat. Neurosci.
1, 
36–41 (1998). [ DOI ] [ PubMed ] [ Google Scholar ]

- 74. LeCun Y., Bottou L., Bengio Y., Haffner P., 
Gradient-based learning applied to document recognition. Proc. IEEE
86, 
2278–2324 (1998). [ Google Scholar ]

- 75. Raffin A., Hill A., Gleave A., Kanervisto A., Ernestus M., Dormann N., 
Stable-baselines3: Reliable reinforcement learning implementations. J. Mach. Learn. Res.
22, 
1–8 (2021). [ Google Scholar ]

- 76. Huang S., Ontañón S., 
A closer look at invalid action masking in policy gradient algorithms. Proc. Int. Fla. Artif. Intell. Res. Soc. Conf.
35, 10.32473/flairs.v35i.130584 (2022). [ DOI ] [ Google Scholar ]

- 77. A. Fica, M. K. Torbett, S. West, M. Rao, R. Dhiman, J. Wang, Y. Gao, Y.-M. Tu, H. Behera, C. Roc, K. Grogan, B. Keitz, R. Hickey, A. Rosales, B. Dortdivanlioglu, S. Sarles, M. Kumar, 3D-printable bilayer-stabilized jammed emulsions as scalable biological tissue mimics. ChemRxiv 26434 [Preprint] (2025). 10.26434/chemrxiv-2025-xccxm. [ DOI ]

- 78. Gkoupidenis P., Schaefer N., Garlan B., Malliaras G. G., 
Neuromorphic functions in pedot:pss organic electrochemical transistors. Adv. Mater.
27, 
7176–7180 (2015). [ DOI ] [ PubMed ] [ Google Scholar ]

- 79. van de Burgt Y., Lubberman E., Fuller E. J., Keene S. T., Faria G. C., Agarwal S., Marinella M. J., Alec Talin A., Salleo A., 
A non-volatile organic electrochemical device as a low-voltage artificial synapse for neuromorphic computing. Nat. Mater.
16, 
414–418 (2017). [ DOI ] [ PubMed ] [ Google Scholar ]

- 80. Zhang Z., Zhao X., Zhang X., Hou X., Ma X., Tang S., Zhang Y., Xu G., Liu Q., Long S., 
In-sensor reservoir computing system for latent fingerprint recognition with deep ultraviolet photo-synapses and memristor array. Nat. Commun.
13, 
6590 (2022). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 81. John R. A., Liu F., Chien N. A., Kulkarni M. R., Zhu C., Fu Q., Basu A., Liu Z., Mathews N., 
Synergistic gating of electro-iono-photoactive 2D chalcogenide neuristors: Coexistence of hebbian and homeostatic synaptic metaplasticity. Adv. Mater.
30, 
e1800220 (2018). [ DOI ] [ PubMed ] [ Google Scholar ]

- 82. Pazos S., Zhu K., Villena M. A., Alharbi O., Zheng W., Shen Y., Yuan Y., Ping Y., Lanza M., 
Synaptic and neural behaviours in a standard silicon transistor. Nature
640, 
69–76 (2025). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 83. Moon J., Ma W., Shin J. H., Cai F., Du C., Lee S. H., Lu W. D., 
Temporal data classification and forecasting using a memristor-based reservoir computing system. Nat. Electron.
2, 
480–487 (2019). [ Google Scholar ]

- 84. Lee D., Park M., Baek Y., Bae B., Heo J., Lee K., 
In-sensor image memorization and encoding via optical neurons for bio-stimulus domain reduction toward visual cognitive processing. Nat. Commun.
13, 
5223 (2022). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 85. Milano G., Pedretti G., Montano K., Ricci S., Hashemkhani S., Boarino L., Ielmini D., Ricciardi C., 
In materia reservoir computing with a fully memristive architecture based on self-organizing nanowire networks. Nat. Mater.
21, 
195–202 (2022). [ DOI ] [ PubMed ] [ Google Scholar ]

- 86. Ghenzi N., Park T. W., Kim S. S., Kim H. J., Jang Y. H., Woo K. S., Hwang C. S., 
Heterogeneous reservoir computing in second-order Ta 2 O 5 /HfO 2 memristors. Nanoscale Horiz.
9, 
427–437 (2024). [ DOI ] [ PubMed ] [ Google Scholar ]

- 87. Mahata C., Kim G., So H., Ismail M., Hsu C., Kim S., Kim S., 
Metaplasticity and reservoir computing in bio-realistic artificial synapses with embedded localized au-nanoparticle-based memristors. Adv. Funct. Mater.
35, 
2416862 (2024). [ Google Scholar ]

- 88. Ohno T., Hasegawa T., Tsuruoka T., Terabe K., Gimzewski J. K., Aono M., 
Short-term plasticity and long-term potentiation mimicked in single inorganic synapses. Nat. Mater.
10, 
591–595 (2011). [ DOI ] [ PubMed ] [ Google Scholar ]

- 89. Wang Z., Joshi S., Savel’ev S. E., Jiang H., Midya R., Lin P., Hu M., Ge N., Strachan J. P., Li Z., Wu Q., Barnell M., Li G.-L., Xin H. L., Williams R. S., Xia Q., Yang J. J., 
Memristors with diffusive dynamics as synaptic emulators for neuromorphic computing. Nat. Mater.
16, 
101–108 (2017). [ DOI ] [ PubMed ] [ Google Scholar ]

- 90. Fu T., Liu X., Gao H., Ward J. E., Liu X., Yin B., Wang Z., Zhuo Y., Walker D. J. F., Joshua Yang J., Chen J., Lovley D. R., Yao J., 
Bioinspired bio-voltage memristors. Nat. Commun.
11, 
1861 (2020). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 91. Zhang P., Xia M., Zhuge F., Zhou Y., Wang Z., Dong B., Fu Y., Yang K., Li Y., He Y., Scheicher R. H., Miao X. S., 
Nanochannel-based transport in an interfacial memristor can emulate the analog weight modulation of synapses. Nano Lett.
19, 
4279–4286 (2019). [ DOI ] [ PubMed ] [ Google Scholar ]

- 92. Shi D., Wang W., Liang Y., Duan L., Du G., Xie Y., 
Ultralow energy consumption angstrom-fluidic memristor. Nano Lett.
23, 
11662–11668 (2023). [ DOI ] [ PubMed ] [ Google Scholar ]

- 93. Xu Y.-T., Yu S.-Y., Li Z., Kou B.-H., Pang J.-X., Zhao W.-W., Chen H.-Y., Xu J.-J., 
A nanofluidic spiking synapse. Proc. Natl. Acad. Sci. U.S.A.
121, 
e2403143121 (2024). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 94. Xiao Y., Sun W., Gao C., Jin J., Siraj M., Yan P., Sun F., Zhang X., Wang Q., Huang W., Sheng C., Yu Y. F., 
Neural functions enabled by a polarity-switchable nanofluidic memristor. Nano Lett.
24, 
12515–12521 (2024). [ DOI ] [ PubMed ] [ Google Scholar ]

- 95. Song R., Wang P., Zeng H., Zhang S., Wu N., Liu Y., Zhang P., Xue G., Tong J., Li B., Ye H., Liu K., Wang W., Wang L., 
Nanofluidic memristive transition and synaptic emulation in atomically thin pores. Nano Lett.
25, 
5646–5655 (2025). [ DOI ] [ PubMed ] [ Google Scholar ]

- 96. Xie B., Xiong T., Guo G., Pan C., Ma W., Yu P., 
Bioinspired ion-shuttling memristor with both neuromorphic functions and ion selectivity. Proc. Natl. Acad. Sci. U.S.A.
122, 
e2417040122 (2025). [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 97. Chen Y., Xia J., Qu Y., Zhang H., Mei T., Zhu X., Xu G., Li D., Wang L., Liu Q., Xiao K., 
Ephaptic coupling in ultralow-power ion-gel nanofiber artificial synapses for enhanced working memory. Adv. Mater.
37, 
e2419013 (2025). [ DOI ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials

Supplementary Text

Figs. S1 to S22

Tables S1 and S2

Legend for movie S1

References

Movie S1