# GWTC-4.0 : Methods for Identifying and Characterizing Gravitational-wave Transients Plots were prepared with Matplotlib ( Hunter 2007 ) , NumPy ( Harris et al. 2020 ) , and TikZ ( Tantau 2023 ) .

###### Abstract

The Gravitational-Wave Transient Catalog (GWTC) is a collection of candidate gravitational-wave transient signals identified and characterized by the LIGO–Virgo–KAGRA Collaboration.
Producing the contents of the GWTC from detector data requires complex analysis methods.
These comprise techniques to model the signal; identify the transients in the data; evaluate the quality of the data and mitigate possible instrumental issues; infer the parameters of each transient; compare the data with the waveform models for compact binary coalescences; and handle the large amount of results associated with all these different analyses.
In this paper, we describe the methods employed to produce the catalog’s fourth release, GWTC-4.0 , focusing on the analysis of the first part of the fourth observing run of Advanced LIGO, Advanced Virgo and KAGRA.

###### Keywords:

## I Introduction

Interferometric gravitational-wave ( GW ) detectors produce a calibrated discrete digital time
series h ⁡ ( t ) h(t) known as the strain (a dimensionless measure of the relative
difference in arm length of the interferometers).
The Advanced LIGO ( Aasi et al. 2015 , LIGO ;) and
Advanced Virgo ( Acernese et al. 2015 ) detectors are the most sensitive to date.
Alongside the developing KAGRA detector ( Akutsu et al. 2019 ) the LVK ( LVK ) has recently undertaken the O4 ( O4 ) observing run.
However, the data produced are dominated by detector noise, with only occasional
occurrences of detectable transient GW signals ( Abbott et al. 2020a ; Abbott et al. 2020b ) ; to date, all such observed signals likely arise from CBC involving BH and NS .
This paper describes the methodology used to analyze
the calibrated strain data up to the O4a ( O4a ) and produce version 4.0 of the
Gravitational Wave Transient Catalog ( GWTC ), hereafter referred to as GWTC-4.0 .
For a general introduction to GWTC-4.0 , see Abac et al. 2025a which
also contains a description of the observed source classes and data analysis
nomenclature which should be read as a background to this methodology paper.
The scientific results of GWTC-4.0 are presented in Abac et al. 2025b .
Data analysis methods not directly related to producing
catalog results, such as searches for continuous GW or subsolar-mass CBC , will be described elsewhere.

There are many interconnected elements to the data processing methodology described in this work.
To provide a visual guide and summary, Figure 1 shows a diagram of the data-processing workflow.
In Section II , we introduce the fundamental concepts behind
modeling GW waveforms from CBC sources and describe the
waveform approximants used in later analyses.
The data analysis process then starts with the calibrated strain data h ⁡ ( t ) h(t) and associated auxiliary data, which is produced by the LVK detectors and is the input to the analysis.
The strain data and auxiliary data are inputs to the process of searching for signals and compiling a list of candidates from the strain data
which we describe in Section III .
Section IV discusses how we
assess data quality around candidates and mitigate the impact of
potential instrumental issues.
The strain data, candidate lists, and data-quality information are then inputs into the methods used to infer the properties of the signals and their sources which we describe in Section V .
In Section VI we detail consistency tests performed on selected candidates to evaluate how well CBC waveform models match the data.
Section VII describes the technologies used to manage the flow of
information throughout the analysis process as shown in Figure 1 .
Finally, we conclude in Section VIII .

## II Modeling Compact Binary Coalescing Signals

In this section, we will describe the modeling of CBC waveform signals, including BBH ( BBH ), BNS ( BNS ), and NSBH ( NSBH ) systems.
This modeling is a crucial aspect for the detection and astrophysical interpretation of these systems and is used by modeled search algorithms (described in Section III ) and PE ( PE ; described in Section V ).
The focus of this section is on the waveform models used in GWTC-4.0 , although we include models employed in analyses of previous GWTC versions that have been superseded in newer versions, in particular the PE ( PE ) analyses performed for GWTC-1.0 and GWTC-2.0 .
For an introduction to waveform modeling in general, see Section 5 of Abac et al. 2025a .

Several different modeling approaches have been followed in the development of CBC waveform models for the complete IMR ( IMR ) stages of the signal.
Inspiral-only models have been developed based on PN ( PN ) theory ( Blanchet 2014 ) , using different PN -expansions of the balance equations for the two-body dynamics, under the Taylor family ( Buonanno et al. 2009 ) for non-spinning systems and the SpinTaylor family ( Sturani 2015 ; Isoyama et al. 2020 ) for spinning systems.
The IMRPhenom approach ( Ajith et al. 2007 ) focuses on the description of the GW signal, traditionally in Fourier domain for an efficient implementation in the data analysis pipelines, combining PN and NR ( NR ) information into closed-form expressions for describing the inspiral, merger and ringdown stages of the signal.
The EOB ( EOB ) approach ( Buonanno & Damour 1999 ; Buonanno & Damour 2000 ) focuses on accurately describing the dynamics and resulting waveform of the system in the time-domain, using a combination of resummed analytical information and calibration to NR .
Inside this approach, two main different development effort have been followed, the SEOBNR ( Buonanno et al. 2007 ) and TEOB ( Damour & Nagar 2014 ; Nagar & Shah 2016 ) approaches.
The NRSurrogate approach ( Blackman et al. 2017a ) focuses on producing efficient surrogate models of the NR data, with or without hybridization with analytical waveforms, to deliver highly accurate waveform in a validity region limited by the input numerical data, both in the number of cycles and in the coverage of parameter space.
These modeling approaches provide the waveform models described in this section.

The majority of waveform models that we describe in this section correspond to CBC systems on quasi-circular orbits (also called quasi-spherical orbits when spin precession is present),
therefore neglecting orbital eccentricity effects, since at the moment all models employed in the analysis of GWTC candidates have this restriction.
One of the main reasons for this limitation is that mature eccentric waveform models have only been developed recently, and reviewed versions were not yet ready at the time of starting the analyses described in this work.
This limitation can lead to biases in the mass parameters ( Martel & Poisson 1999 ; Lower et al. 2018 ; Lenon et al. 2020 ; O’Shea & Kumar 2023 ; Favata et al. 2022 ) , and also influence the inferred spins ( Lenon et al. 2020 ; Romero-Shaw et al. 2020a ; O’Shea & Kumar 2023 ; Favata et al. 2022 ; Morras et al. 2025a ; Morras et al. 2025b ) .
For high-mass systems, where few orbits are observed, neglecting eccentricity can also lead to incorrectly identifying spin-precessing effects due to possible degeneracies of both effects in this regime ( Ramos-Buades et al. 2020a ; Calderón Bustillo et al. 2021 ; Romero-Shaw et al. 2023 ) .
During a binary inspiral, the energy loss from GW emission rapidly circularizes an eccentric orbit, generally reducing expectation of significant eccentricity ( Peters 1964 ) by the time the signal enters the sensitive frequency band of the interferometers ( Tucker & Will 2021 ) .
Rate estimations ( Wen 2003 ; Samsing & Ramirez-Ruiz 2017 ; Gupte et al. 2024 ) constrain the fraction of events with observable eccentricity to a small percentage.
Nevertheless, recent independent analyses have shown evidence of nonzero eccentricity in a few previously detected signals ( Romero-Shaw et al. 2020a ; Gamba et al. 2023a ; Gayathri et al. 2022 ; Gupte et al. 2024 ; Planas et al. 2025b ; Morras et al. 2025b ; Planas et al. 2025a ) .
Therefore, we cannot exclude a priori that a few candidates in GWTC-4.0 may present nonzero eccentricity.

In the following subsections, we will describe chronologically the relevant waveform modeling efforts that lead to models employed in GWTC analyses.
For consulting the specific set of waveform models employed in each GWTC version, we refer the reader to Table 1 , while a summary of the physics of each model is displayed in Table 2 .
Their usage on specific pipelines will be described in the corresponding sections of this work.

### II.1 BBH Models

Within the IMRPhenom and SEOBNR families, the first complete IMR models calibrated to NR were produced for the dominant spin-weighted spherical harmonic multipole of nonspinning systems ( Ajith et al. 2007 ; Buonanno et al. 2007 ) , and then extended to aligned-spin systems ( Ajith et al. 2011 ; Santamaria et al. 2010 ; Taracchini et al. 2014b ) .
Improved versions were developed for GWTC analyses: IMRPhenomD ( Husa et al. 2016 ; Khan et al. 2016 ) and SEOBNRv4 ( Bohé et al. 2017 ) , increasing the amount of analytical information included in the models, the number and coverage of the calibration dataset, specific details of the model expressions and better accuracy with NR .
A highly optimized version of SEOBNRv4 was produced to reduce its computational cost in the time domain, SEOBNRv4_opt ( Devine et al. 2016 ) , and ROM ( ROM ) techniques were applied to obtain a fast Fourier-domain version of the original model, SEOBNRv4_ROM ( Bohé et al. 2017 ) .
Within the TEOB approach, a version of the model for the dominant multipole of BBH systems was developed, TEOBResumS ( Nagar et al. 2018 ) , including a post-adiabatic approximation for the dynamics that increases its computational efficiency ( Nagar & Rettegno 2019 ) .
Additionally, the inspiral-only models TaylorF2 ( Damour et al. 2001 ; Buonanno et al. 2009 ; Vines et al. 2011 ) , which is an analytical Fourier-domain model, and SpinTaylorT4 ( Sturani 2015 ; Isoyama et al. 2020 ) , a time-domain model, have also been employed for searching GW signals.

Modeling spin-precession effects is crucial for precise measurements of spins ( Vitale et al. 2014 ; Pratten et al. 2020b ; Johnson-McDaniel et al. 2022b ; Biscoveanu et al. 2021 ; Steinle & Kesden 2022 ) , providing key information about the formation channels of the observed systems ( Rodriguez et al. 2016 ; Stevenson et al. 2017 ; Talbot & Thrane 2017 ; Zhu et al. 2018 ) , and breaking degeneracies in parameter inference ( Vecchio 2004 ; Lang & Hughes 2006 ; Chatziioannou et al. 2015 ; Krishnendu & Ohme 2022 ) .
Spin-precession can significantly increase the complexity of the signal, and modeling efforts focused first on applying the twisting-up approach ( Buonanno et al. 2003 ; Schmidt et al. 2011 ; Boyle et al. 2011 ; O’Shaughnessy et al. 2012 ; Schmidt et al. 2012 ) to the dominant-multipole models, differing on the description of the spin dynamics of the system.
The IMRPhenom approach incorporated a closed-form solution of the next-to-next-to-leading order spin-precessing evolution equations for single-spin configurations ( Marsat et al. 2013 ; Bohe et al. 2013 ) , mapping then the expressions effectively to double-spin systems ( Schmidt et al. 2015 ) , and employing the twisting-up technique first to IMRPhenomC ( Santamaria et al. 2010 ) to obtain IMRPhenomP ( Hannam et al. 2014 ) , and then to the more accurate model IMRPhenomD to obtain IMRPhenomPv2 ( Hannam et al. 2014 ; Bohé et al. 2016 ) .
On the SEOBNR approach, spin-dynamics were incorporated via evolution of the EOB equations of motion for a quasi-circular spin-precessing Hamiltonian, constructing the spin-precessing polarizations from the quadrupolar multipoles in the co-precessing frame for producing SEOBNRv3 ( Pan et al. 2014 ) .

Subdominant harmonics in the signal were shown to be important for reducing several degeneracies in the analysis of signals ( Capano et al. 2014 ; Graff et al. 2015 ; Abbott et al. 2021a ; Abbott et al. 2024 ) , in particular in inclination–distance degeneracy and modeling efforts focused on their inclusion into current models. IMRPhenomHM ( London et al. 2018 ) incorporated a set of the most important subdominant harmonics to the IMRPhenomD model, although without additional calibration of these harmonics to numerical data. SEOBNRv4HM ( Cotesta et al. 2018 ) incorporated a similar list of harmonics to SEOBNRv4 , with explicit calibration of the waveform modes to NR and test-particle waveforms, and provided an efficient ROM version in Fourier-domain, SEOBNRv4HM_ROM ( Cotesta et al. 2020 ) .
Spin-precessing versions of these multipolar waveform models were developed in parallel, with some improvements in the spin-dynamics description in the IMRPhenom approach, resulting in IMRPhenomPv3HM ( Khan et al. 2020 ) and SEOBNRv4PHM ( Ossokine et al. 2020 ) .
Additionally, the NRSurrogate approach started producing the first surrogate models for multipolar spin-precessing signals, first with NRSur7dq2 ( Blackman et al. 2017b ) and then extending the parameter space coverage with NRSur7dq4 ( Varma et al. 2019a ) .

Inside the IMRPhenom approach, a new generation of waveform models was developed improving substantially the accuracy of the previous generation, providing a new model for the dominant harmonic of aligned-spin signal, IMRPhenomXAS ( Pratten et al. 2020a ) , a model for subdominant harmonics explicitly calibrated to NR simulations, IMRPhenomXHM ( García-Quirós et al. 2020 ) and its extension to spin-precessing signals through the twisting-up technique and the employment of the multiscale expression for the spin dynamics ( Klein et al. 2013 ; Chatziioannou et al. 2013 ; Klein et al. 2014 ) , IMRPhenomXPHM ( Pratten et al. 2021 ) .
This generation also reduced substantially the computational cost of waveform generation via an implementation of the multibanding method ( Vinciguerra et al. 2017 ; García-Quirós et al. 2021 ) .
On a parallel effort, a new phenomenological family of models was developed in the time domain, IMRPhenomTPHM ( Estellés et al. 2021 ; Estellés et al. 2022b ; Estellés et al. 2022a ) , with the aim of overcoming the limitations of the SPA ( SPA ) in the modeling of precessing signals, and including for the first time in a phenomenological model accurate numerical solutions of the spin-precession equations.

Further improvements for spin-precessing signals were recently introduced in the IMRPhenomXPHM model, introducing for the first time explicit calibration with spin-precessing NR simulations in IMRPhenomXO4a ( Hamilton et al. 2021 ; Thompson et al. 2024 ) as well as the inclusion of the dominant multipole equatorial asymmetry ( Ghosh et al. 2024 ) , a key effect for accurately describing systems with large remnant recoil ( Varma et al. 2020 ; Borchers et al. 2024 ) and improving accuracy of spin-precessing models ( Ramos-Buades et al. 2020b ) .
This effect has been shown in several recent studies to be relevant for the correct inference of spin-precessing signals ( Kolitsidou et al. 2024 ; Estellés et al. 2025 ) .
Additionally, improvements in the description of the spin dynamics during the inspiral were incorporated in IMRPhenomXPHM_SpinTaylor ( Colleoni et al. 2025b ) , performing numerically the integration of the PN spin dynamic equations and enhancing the accuracy for the inspiral stage of the signal.

The SEOBNR approach has recently been developed with a new and more accurate generation of BBH waveform models, SEOBNRv5HM ( Pompili et al. 2023 ) for aligned-spin systems and SEOBNRv5PHM ( Ramos-Buades et al. 2023 ) for spin-precessing systems.
Improvements include more analytical PN information ( Henry 2023 ; Khalil et al. 2023 ) and recent developments from second-order gravitational self-force for the flux and gravitational modes ( Warburton et al. 2021 ; van de Meent et al. 2023 ) , increasing the coverage of parameter space employed in the calibration with NR and test-mass limit simulations ( Barausse et al. 2012 ; Taracchini et al. 2014a ) .
These are also substantial improvements to the computational efficiency of the models via the implementation of the post-adiabatic technique ( Nagar & Rettegno 2019 ; Mihaylov et al. 2021 ) and the release of the modular and highly optimized Python package pySEOBNR ( Mihaylov et al. 2023 ) .
The dominant and multipolar spin-aligned models SEOBNRv5 and SEOBNRv5HM also provide efficient ROM versions in the Fourier domain, SEOBNRv5_ROM and SEOBNRv5HM_ROM ( Pompili et al. 2023 ) .

### II.2 BNS Models

When modeling BNS mergers, the inclusion of tidal interactions is critical for accurately describing the two-body dynamics and the corresponding GW emission.
These interactions are characterized by the dimensionless tidal deformability parameter Λ \Lambda , which encodes the response of a NS to the gravitational field of its companion and is directly related to the EOS ( EOS ) of dense nuclear matter ( Flanagan & Hinderer 2008 ; Hinderer 2008 ) .
Measurements of the tidal deformability through GW observations can constrain the EOS of dense nuclear matter ( Chatziioannou 2020 ) .
Tidal interactions in BNS systems are first captured at 5 PN order ( Flanagan & Hinderer 2008 ; Vines et al. 2011 ) in the velocity expansion and have been extended up to 7.5 PN order ( Damour et al. 2012 ; Henry et al. 2020 ) .
Tidal corrections have been added to the GW phase of the PN inspiral Taylor Fourier-domain model TaylorF2 ( Vines et al. 2011 ) .

Besides being tidally deformed by their companions, rapidly-spinning NS acquire an intrinsic oblateness where the NS mass-quadrupole moment depends on the dimensionless spin and encodes information about the EOS .
The interaction between this quadrupole and the monopole of the companion generates an additional conservative potential, usually termed quadrupole–monopole coupling, entering the two-body dynamics at the same 2 PN order as the spin–spin term and contributing corrections to both the binding energy and the GW flux ( Poisson 1998 ) .
Neglecting the quadrupole-monopole term can bias tidal-deformability and spin measurements once spins approach millisecond-pulsar values ( Agathos et al. 2015 ; Samajdar & Dietrich 2018 ) .

In addition to PN -based tidal corrections and quadrupole-monopole interaction, NR simulations play an essential role in accurately modeling the merger and post-merger phases of BNS coalescence, where nonlinear effects become significant, and several catalogs of BNS simulations have been produced ( Dietrich et al. 2018 ; Gonzalez et al. 2023b ; Kiuchi et al. 2017 ) .
The NRTidal approach ( Dietrich et al. 2017 ) has been developed to incorporate tidal effects into the frequency-domain BBH waveform models, maintaining the computational efficiency of the BBH model baseline.
The tidal phase in frequency domain is modeled by employing the PN -expanded phase and calibrating it to NR BNS simulations.
The original NRTidal model included PN -phase corrections augmented with calibration in the time domain using a non-spinning set of equal-mass BNS NR simulations, and then transformed to frequency-domain using the SPA .
It was incorporated ( Dietrich et al. 2019b ) in the construction of the BNS models IMRPhenomD_NRTidal and SEOBNRv4_ROM_NRTidal , for aligned-spin systems, IMRPhenomPv2_NRTidal , for precessing systems, which was employed in the analysis of GW170817 ( Abbott et al. 2017a ) together with SEOBNRv4_ROM_NRTidal .

NRTidalvtwo ( Dietrich et al. 2019a ) improved upon the previous model by the employment of improved NR data, the incorporation of spin effects, and the addition of amplitude corrections to the GW signal.
It was incorporated to several BBH baselines models, including IMRPhenomPv2_NRTidalv2 ( Dietrich et al. 2019a ) and more recently IMRPhenomXP_NRTidalv2 ( Colleoni et al. 2025a ) , for precessing systems, and SEOBNRv4_ROM_NRTidalv2 for aligned-spin systems.

Within the EOB framework, the SEOBNRv4T ( Hinderer et al. 2016 ; Steinhoff et al. 2016 ) and TEOBResumS ( Bernuzzi et al. 2015 ; Nagar et al. 2018 ; Akcay et al. 2019 ) models aim to provide a more accurate description of the inspiral phase, particularly in regimes where tidal interactions become significant. SEOBNRv4T includes tidally-induced multipole moments (up to ℓ = 3 \ell=3 ), the effect of dynamical tides from f-mode resonances ( Hinderer et al. 2016 ; Steinhoff et al. 2016 ) , and the spin-induced quadrupole moment ( Poisson 1998 ; Harry & Hinderer 2018 ) .
An efficient surrogate version of the model in the frequency domain, based on Gaussian process regression, was developed to reduce the cost of its employment in data-analysis applications ( Lackey et al. 2019 ) .

Similarly, TEOBResumS incorporates tidally-induced quadrupole moments using a different resummation and new information from gravitational self-force, with the lack of f-mode resonances but the addition of calibration to NR BNS simulations in a more recent version of the model ( Gamba et al. 2023b ) .
In order to improve its efficiency in data-analysis applications, a combination of the post-adiabatic technique and the SPA is employed to produce fast frequency-domain inspiral templates ( Nagar & Rettegno 2019 ; Gamba et al. 2021 ) .

### II.3 NSBH Models

Modeling NSBH mergers presents distinct challenges compared to BNS systems, primarily because the NS may be fully disrupted and accreted by the BH without producing a post-merger remnant.
As in BNS systems, the tidal response of the NS affects the phase evolution of the inspiral, requiring the inclusion of tidal corrections in the waveform phase ( Pannarale et al. 2011 ) .
Additionally, in an EOS -dependent region of parameter space, typically involving unequal masses or highly-spinning BH , the NS can be tidally disrupted before reaching the innermost stable circular orbit.
In such cases, the signal amplitude is strongly suppressed at high frequencies ( Kyutoku et al. 2011 ; Foucart et al. 2014 ; Kawaguchi et al. 2015 ) .
While tidal disruption and post-merger remnants can also occur in BNS mergers, disrupted NSBH systems may lack a distinct merger signature altogether if the NS is fully disrupted before crossing the BH ’s horizon.

Current NSBH models employed to analyse the NSBH candidate signals from GWTC-2.0 onwards are the SEOBNRv4_ROM_NRTidalv2_NSBH ( Matas et al. 2020 ) model and IMRPhenomNSBH ( Thompson et al. 2020 ) model.
Both models incorporate tidal information into the phase of the respective Fourier-domain BBH baseline model using the NRTidalvtwo phase model described in Section II.2 .
Disruptive and non-disruptive mergers are handled by adding tidal correction to the GW amplitude, as well as establishing a parameter-space dependent cut-off frequency for suppressing the GW amplitude in the case of disruptive events.
In particular, IMRPhenomNSBH employs an NR -calibrated amplitude model ( Pannarale et al. 2013 ; Pannarale et al. 2015 ) , while SEOBNRv4_ROM_NRTidalv2_NSBH implements NR -calibrated correction factors to the underlying BNS NRTidal model.
Both the amplitude model of SEOBNRv4_ROM_NRTidalv2_NSBH and the correction factors in SEOBNRv4_ROM_NRTidalv2_NSBH incorporate disruptive events by establishing a cut-off frequency and tapering the waveform at frequencies above this cut-off.

One of the main limitations of current NSBH models is that they are restricted to the dominant multipole and assume spin-aligned configurations.
Including only the dominant mode can lead to degeneracies in distance and inclination, as well as to a non-negligible loss in SNR ( SNR ) for unequal-mass NSBH systems, since higher-order multipoles can contain a significant fraction of the signal power for asymmetric binaries.
Therefore, future models will need to address this limitation, and there is active development towards this ( Gonzalez et al. 2023a ) .

### II.4 Luminosity and Remnant Properties

Besides modeling the GW waveform, accurate predictions of the mass and spin of the final remnant BH , as well as estimations of the peak luminosity, are also crucial for population studies and tests of GR ( GR ).
Several analytical fits have been developed using the remnant properties from NR BBH simulations ( Hofmann et al. 2016 ; Keitel et al. 2017 ; Healy & Lousto 2017 ; Jiménez-Forteza et al. 2017 ) , and recently accurate Gaussian process regression surrogate models have been developed ( Varma et al. 2019b ; Islam et al. 2023 ) .
For NSBH systems, dependency on the tidal deformability of the NS have been included ( Zappa et al. 2019 ) .
These fitting formulae generally depend on the component masses and spins, typically specified at some reference frequency in the inspiral stage of the signal.
For estimating these quantities from the inferred source properties (see Section V.9 ), the input spin values are evolved forward until a fiducial orbital frequency near merger is achieved, and then results from different fitting formulae are averaged to provide the final estimates.
For precessing systems, these formulae are often augmented with in-plane spin contribution before the average procedure is applied ( Johnson-McDaniel et al. 2016 ) .

## III Signal Identification

The GW strain time series produced by advanced-era interferometric detectors can be treated as a linear superposition of continuous non-astrophysical noise and occasional transient astrophysical signals .
On timescales of tens of seconds, the noise is generally well approximated by colored stationary Gaussian processes, allowing for relatively stable modeling and analysis.
However, on longer timescales, the noise becomes non-stationary, exhibiting time-dependent statistical properties.
It is frequently contaminated by transient non-Gaussian artifacts, known as glitches ( Nuttall 2018 ; Glanzer et al. 2023 ; Soni et al. 2025 ) , and is also affected by slowly time-varying broadband disturbances ( Abbott et al. 2020b ) .
On the other hand, the signals in the data are presently relatively rare, occurring at a rate of just a few per week. GW searches are thus required to perform statistical data reduction, taking in the kilohertz-sampled strain data and producing a list of astrophysical candidates.
This marks the beginning of the data-analysis workflow illustrated in Figure 1 .

The search for GW transient candidates is carried out through two distinct phases.
Initially, online analyses enable prompt follow-up observations by the global astronomical community ( Abbott et al. 2019b ; Abbott et al. 2023a ; LIGO Scientific Collaboration et al. 2025 ) .
Later, offline analyses are conducted to produce a more accurate list of candidates by re-evaluating the significance of the initial online candidates and identifying new ones.
Some of the factors responsible for the differences in the online and offline analyses are the use of the final strain data, improved data quality, enhanced algorithms, and a better understanding of the noise background in the data.

Two broad families of detection algorithms are used: search pipelines for minimally-modeled transient sources that do not rely on specific waveform predictions and search pipelines that, conversely, aim to maximize sensitivity to CBC by using sets of template waveforms (a subset of the models described in Section II ).
For the GWTC , we use multiple pipelines concurrently and combine their results.
This approach minimizes the risk of missing astrophysical signals and allows us to cover a wider range of the CBC parameter space.

Template-based pipelines target specific regions of the CBC parameter space, usually defined by the redshifted (detector-frame) masses ( Krolak & Schutz 1987 ) and spins of the two compact objects, which are arranged into template banks .
Template waveforms are currently calculated neglecting several physical effects, specifically non-dominant multipole emission, orbital precession, eccentricity and tidal deformability.
The templates thus only model the dominant multipole emission from quasi-circular BBH coalescences with spins parallel to the orbital angular momentum.
This simplification reduces the dimensionality of the parameter space to be covered, and therefore the number of templates.
Several studies have shown that this has a limited impact on the detection rate while offering a significant reduction in computational cost ( Dal Canton et al. 2015 ; Calderón Bustillo et al. 2016 ; Harry et al. 2016 ; Calderón Bustillo et al. 2017 ; Dietrich et al. 2019b ; Ramos-Buades et al. 2020c ; Phukon et al. 2025 ; Chia et al. 2024 ; Mehta et al. 2025 ) .

In modeled searches, we search the data from each detector by matched filtering each template u ⁡ ( f | 𝜽 int ) u(f|\boldsymbol{\theta}_{\rm int}) (where 𝜽 int \boldsymbol{\theta}_{\rm int} is a vector over a subset of intrinsic CBC parameters), to produce a SNR time series defined as ( Maggiore 2007 ; Allen et al. 2012 )

where h h represents the strain data, and S n S_{n} is the PSD ( PSD ) of the detector noise ( Abac et al. 2025a , see Appendix B of) .
The lower integration limit frequency f low f_{\mathrm{low}} is determined by considerations of computational cost, data quality, and calibration reliability.
The upper limit f high f_{\mathrm{high}} is predominantly based on considerations of computational cost.
Both limits may vary with search implementations and templates.

Modeled search pipelines produce triggers by looking for peaks exceeding a given threshold in the SNR time series.
This same procedure is applied to the calibrated data provided by all available detectors.
All search pipelines attempt to pair candidates from one detector with coincident candidates from others.
In such cases, under the assumption of independent detector noise, the network SNR is computed as the root-sum-square of the individual detector SNR ( Maggiore 2007 ) .
Some pipelines also consider signals detected by a single interferometer.
Each pipeline has its own approach for combining the SNR values it measures with its own signal consistency tests to rank its candidates.
Based on their ranking, search pipelines assign each candidate a FAR ( FAR ) value, which quantifies the expected rate of non-astrophysical candidates produced with a rank at least as high as the candidate under consideration.

In addition to the measure of detection significance provided by the FAR of a candidate, we have also provided the probability p astro p_{\mathrm{astro}} that a candidate is of astrophysical rather than terrestrial (noise) origin.
The calculation of p astro p_{\mathrm{astro}} accounts for both the rate of noise events corresponding to the FAR and an estimated rate of astrophysical signals under some prior model of the CBC population ( Farr et al. 2015 ; Kapadia et al. 2020 ) .
It is formally defined as ( Abbott et al. 2016a )

where ℛ astro \mathcal{R}_{\mathrm{astro}} is the total rate of astrophysical candidates in a given pipeline, ℛ noise \mathcal{R}_{\mathrm{noise}} is the total rate of candidates due to noise, and f ⁡ ( x ) f(x) and b ⁡ ( x ) b(x) are the PDF ( PDF ) of signal and noise events, respectively, at the candidate ranking value x x .
Each pipeline estimates these rates and calculates a p astro p_{\mathrm{astro}} value for the candidates it identifies using its own method.
Since O4a , most pipelines use a common signal model based on a distribution of simulated signals ( injections ) over source masses, spins and distance (see Essick et al. 2025 , and Section III.7 ) to calculate the signal PDF f ⁡ ( x ) f(x) ;
a slightly different model used by one analysis is described in Section III.2 .

The total astrophysical probability p astro p_{\mathrm{astro}} is then distributed between three mutually-exclusive source categories: a BNS class corresponding to both component (source-frame) masses ranging between 1 M ⊙ 1\text{\,}\mathit{M_{\odot}} and 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} ; a NSBH class for one mass between 1 M ⊙ 1\text{\,}\mathit{M_{\odot}} and 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} and the other above; and a BBH class corresponding to both masses above 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} .
The associated probabilities for each category thus sum to p astro p_{\mathrm{astro}} :

The complementary probability that the candidate is of terrestrial origin, i.e. caused by noise rather than a CBC , is notated as p terr = 1 − p astro p_{\mathrm{terr}}=1-p_{\mathrm{astro}} .

Transient search methods used to compile our catalog for data from the O1 ( O1 ) and O2 ( O2 ) are described in Section 3 of Abbott et al. 2019a , and for data from O3 ( O3 ), in Section 4 of Abbott et al. 2021a , Section 3 of Abbott et al. 2024 and Section 4 of Abbott et al. 2023a .
We describe here the methods used for data from O4a , in the context of this cumulative catalog.
In the coming subsections, we present details of the different pipelines used to identify transient GW candidates, including coherent WaveBurst ( cWB ) for minimally-modeled sources ( Klimenko et al. 2016 ; Mishra et al. 2022 ; Mishra et al. 2025 ) , and GStreamer LIGO Algorithm Library ( Cannon et al. 2012a ; Messick et al. 2017 ; Sachdev et al. 2019 ; Hanna et al. 2020 ; Cannon et al. 2020 ; Sakon et al. 2024 ; Ray et al. 2023 ; Tsukada et al. 2023 ; Ewing et al. 2024 ; Joshi et al. 2025a ; Joshi et al. 2025b , GstLAL ;) , Multi-Band Template Analysis ( Alléné et al. 2025 , MBTA ;) , PyCBC ( Dal Canton et al. 2021 ) , and Summed Parallel Infinite Impulse Response ( Chu et al. 2022 , SPIIR ;) for model-based search analyses.
Each pipeline analyzed strain data from the available detectors, using the data summarized in Table 3 .

For offline analyses, a set of Category 1 (CAT1) flags are determined, which flag periods of severe data-quality or technical issues affecting the interferometers during the observation time.
During CAT1 periods ( Soni et al. 2025 , detailed in Section 4.1 of) , the data are considered too contaminated by noise to be analyzable within realistic computational or human resources.

During the O1 to O3 observing runs, short-duration Category 2 (CAT2) flags were also provided for transient searches ( Abbott et al. 2020b ) .
CAT2 flags are based on statistical correlations found between excess noise transients in auxiliary channels and in the strain data.
As of O4 , these CAT2 flags are no longer used in CBC searches, though they continue to be used for minimally-modeled transient searches ( Soni et al. 2025 ) .

As an extra input for CBC searches, a timeseries is generated by the iDQ pipeline ( Essick et al. 2020 ) .
This timeseries contains statistical data-quality information based on the activity of auxiliary channels deemed safe (i.e., channels that should not be influenced by GW ).
Observation times marked with iDQ flags are likely to be contaminated by glitches.
Unlike CAT1 flags, which are mandatory vetoes prior to any analysis, iDQ flags are optional and may be used either as vetoes, or as input in the ranking statistic of the candidates.
CAT1 vetoes and the iDQ timeseries are created from the strain data and auxiliary channels as a pre-processing step and ingested by the offline searches (see Figure 1 ).

### III.1 cWB

The cWB algorithm is designed to detect transient GW signals using networks of GW detectors without requiring a specific waveform model.
It identifies coincident excess power events by analyzing multi-resolution time–frequency (TF) representations of detector strain data ( Klimenko et al. 2008 ; Klimenko et al. 2016 ) .
Once potential GW signals or noise events are identified, cWB reconstructs the source sky location and the signal waveforms recorded by the detectors using the constrained maximum-likelihood method ( Klimenko et al. 2005 ; Klimenko et al. 2016 ) .
This analysis is performed on detector strain data, accommodating signal frequencies up to a few kilohertz and durations up to a few seconds.

The cWB detection statistic relies on coherent energy E c E_{\mathrm{c}} , which is derived from cross-correlating the reconstructed signal waveforms in the detectors and normalizing them by the spectral amplitude of the detector noise.
The square root of E c E_{\mathrm{c}} provides a lower bound on the signal network SNR and is used for the initial selection of candidates identified by cWB .
As the production rate of cWB candidates is primarily driven by glitches, additional post-production vetoes are applied to further reduce the background rates.

One primary signal-independent veto statistics is the network correlation coefficient, defined as c c = E c / ( E c + E n ) c_{\mathrm{c}}=E_{\mathrm{c}}/(E_{\mathrm{c}}+E_{\mathrm{n}}) , where E n E_{\mathrm{n}} represents the normalized residual noise energy after the reconstructed signal has been subtracted from the data.
Typically, for glitches c c ≪ 1 c_{\mathrm{c}}\ll 1 .
Consequently, candidates with c c < 0.6 c_{\mathrm{c}}<0.6 are rejected as potential glitches.
For authentic GW signals, the residual energy E n E_{\mathrm{n}} is expected to follow the χ 2 \chi^{2} distribution with the number of degrees of freedom N DoF N_{\mathrm{DoF}} proportional to the number of TF data samples comprising the signal.
The reduced χ ~ 2 = χ 2 / N DoF \tilde{\chi}^{2}=\chi^{2}/N_{\mathrm{DoF}} statistic serves as a powerful signal-independent veto, effectively identifying and removing glitches where χ ~ 2 \tilde{\chi}^{2} is significantly greater than 1.
To enhance the search for CBC signals, cWB performs analysis in the frequency band below 512 Hz 512\text{\,}\mathrm{Hz} and also employs weak signal-dependent vetoes.
These vetoes are based on the central frequency f c f_{\mathrm{c}} and the detector-frame chirp mass ( 1 + z ) ​ ℳ (1+z)\mathcal{M} , both of which are estimated from the TF evolution of the signal power ( Tiwari et al. 2016 ) .

All candidates identified by cWB are ranked by the reduced coherent network SNR

To estimate the statistical significance of the GW candidates, they are ranked against background events generated by the detector noise.
A comprehensive background data sample, equivalent to approximately 1000 years of observation time, is obtained by repeating the cWB analysis on time-shifted data.
To ensure that astrophysical signals are excluded from the background data, the time shifts are selected to be much larger than the expected signal time delay between the detectors.
The statistical significance of each cWB candidate is quantified by its FAR .
The FAR is defined as the rate of background events that exhibit a larger ρ cWB \rho_{\mathrm{cWB}} value than the GW candidate in question.
To account for potential long-term variations in detector noise, the candidate significance is estimated using nearby data intervals, typically one to two weeks in length.

Since the publication of GWTC-3.0 , the cWB algorithm used in the previous observing runs ( Klimenko et al. 2016 ; Drago et al. 2020 ) , i.e., cWB-2G , has undergone significant improvements, and a new version, cWB -BBH, has been adopted for CBC searches: it incorporates two major changes compared to cWB-2G .

The first change involves replacing the WDM ( WDM ) wavelet transform ( Necula et al. 2012 ) with the multi-resolution WaveScan transform, which is based on the Gabor wavelets ( Klimenko 2022 ) .
This update effectively reduces temporal and spectral leakage in the TF data, potentially leading to more accurate signal representation.

Secondly, in addition to the traditional excess-power statistic, the algorithm now incorporates the cross-power statistic ( Klimenko 2022 ) for identifying transient signals.
The excess-power represents the total power of a TF data sample (or WaveScan pixel) integrated over the detector network.
The cross-power represents the correlation of power in the detectors.
Both statistics are maximized over possible time-of-flight delays of a GW signal across the detector network.
The excess-power and the cross-power amplitudes, a e a_{\mathrm{e}} and a × a_{\times} , respectively, follow a predictable half-normal distribution with unity variance assuming quasi-stationary detector noise ( Klimenko 2022 ) .
For analysis, TF pixels with the excess-power amplitude exceeding 2.3 standard deviations are selected.
Spatially and temporally adjacent TF pixels are then clustered to form the initial cWB -BBH candidates (clusters).

The clustered excess-power ∑ i = 1 I a e 2 ​ [ i ] \sum_{i=1}^{I}{a^{2}_{\mathrm{e}}[i]} and the cross-power ∑ i = 1 I a × 2 ​ [ i ] \sum_{i=1}^{I}{a^{2}_{\times}[i]} are used to calculate the upper bounds on the signal network SNR ρ p \rho_{\mathrm{p}} and the coherent network SNR ρ × \rho_{\times} respectively ( Mishra et al. 2025 ) , where I I is the number of the TF pixels comprising the cluster.
The ρ e \rho_{\mathrm{e}} is optimized for identification of clusters due to fluctuations of the quasi-stationary detector noise dominating the initial cWB -BBH rate on the order of 100 Hz 100\text{\,}\mathrm{Hz} .
All clusters with ρ p > 4 \rho_{\mathrm{p}}>4 are accepted for further analysis.
The accepted cWB -BBH clusters are mostly produced by glitches with a typical rate of 0.1 Hz 0.1\text{\,}\mathrm{Hz} .
After selection, the initial TF clusters are aggregated if they fall within the time and frequency intervals of 0.23 s 0.23\text{\,}\mathrm{s} and 64 Hz 64\text{\,}\mathrm{Hz} respectively.
It improves the energy collection for transient candidates that can be fragmented into clusters by the TF transform.
The glitch rate is further reduced by requiring ρ × > 7 \rho_{\times}>7 , where the upper bound of the coherent network SNR is calculated for the defragmented candidates.

The above conditions on the ρ e \rho_{\mathrm{e}} and ρ × \rho_{\times} require that the GW signal clusters with SNR > 4 >4 and defragmented GW candidates with SNR > 7 >7 are accepted for the analysis.
The resulting reduced candidates rate, on the order of 1 mHz 1\text{\,}\mathrm{mHz} , makes the subsequent likelihood analysis and reconstruction of the remaining candidates computationally feasible.
At this stage, the sky location of each candidate is determined and the signal waveforms are reconstructed with the inverse WaveScan transform ( Klimenko 2022 ) .
The cWB -BBH candidates with ρ cWB > 7 \rho_{\mathrm{cWB}}>7 are stored for the post-production analysis.

Moreover, the post-production veto analysis has been replaced by the XGBoost machine-learning algorithm ( Mishra et al. 2021 ; Mishra et al. 2022 ; Mishra et al. 2025 ) , based on an ensemble of decision trees.
It performs a classification of cWB -BBH candidates by using a subset of 25 summary statistics including ρ cWB , c c , χ ~ , ρ e , ρ × , f c \rho_{\mathrm{cWB}},c_{\mathrm{c}},\tilde{\chi},\rho_{\mathrm{e}},\rho_{\times},f_{\mathrm{c}} , and ( 1 + z ) ​ ℳ (1+z)\mathcal{M} .
To improve the distinction between astrophysical GW signals and glitches, the cWB -BBH detection statistic is modified as

where W XGB W_{\mathrm{XGB}} is the XGBoost classification factor ( Mishra et al. 2021 ) ranging from 0 (indicating a glitch) to 1 (indicating a signal).
The XGBoost response is trained using a subset of background candidates and a representative set of simulated BBH signals, which are injected into the detector data and recovered with cWB -BBH.
Due to a weak dependence of the cWB -BBH summary statistics on the CBC population and signal models, the algorithm is robust to a variety of CBC features, including higher multipoles, unequal component masses, misaligned spins, eccentric orbits, and possible deviations from GR ( Mishra et al. 2022 ; Bhaumik et al. 2025 ) .

### III.2 GstLAL

GstLAL is a stream-based time-domain matched-filtering search pipeline ( Cannon et al. 2012a ; Messick et al. 2017 ; Sachdev et al. 2019 ; Hanna et al. 2020 ; Cannon et al. 2020 ; Sakon et al. 2024 ; Ray et al. 2023 ; Tsukada et al. 2023 ; Ewing et al. 2024 ; Joshi et al. 2025a ; Joshi et al. 2025b ) .
All previous GWTC versions included results produced by GstLAL ( Abbott et al. 2019a ; Abbott et al. 2021a ; Abbott et al. 2024 ; Abbott et al. 2023a ) .
For this analysis, multiple GstLAL configurations were used: an online configuration whose results were re-evaluated using the full background, an offline configuration that processed data dropped by the online configuration, and another offline configuration that targeted IMBH ( IMBH ) mergers ( Joshi et al. 2025a ) .
The primary configuration was an online search, which identified CBC signals in near real-time, enabling rapid alerts and follow-up.
The online search dropped ∼ \sim 3% of the observing run data due to, e.g., computer downtime.
The dropped data were processed in an offline configuration, methodologically identical to the online configuration, but executed post O4a .
The online configuration did not cover the high-mass region of the parameter space, so an additional offline configuration was run to target the IMBH region, shown in grey in Figure 2 .
All configurations (online, dropped-data and IMBH ) were used to evaluate search sensitivity by injecting simulated signals into the detector strain data and analyzing the effectiveness of signal recovery.
Final candidate ranking and significance estimation incorporated the collective results from all configurations.
An additional early-warning configuration, designed to identify BNS mergers prior to coalescence, was also deployed during O4a .
However, results from the early-warning configuration are not part of GWTC-4.0 .

The analysis begins by constructing a template bank to cover the targeted astrophysical parameter space.
Strain data are then pre-processed to prepare for matched-filtering, which correlates the pre-processed strain with templates from the bank.
Peaks in the matched-filter output are identified as triggers and subsequently ranked using a LR ( LR ) statistic that incorporates signal consistency and detector network properties ( Tsukada et al. 2023 ) .
The background LR distribution from noise triggers is used to estimate the FAR and the significance of each GW candidate.
In the following paragraphs, we describe each component of the analysis in detail, beginning with the template bank.

For O4a, the template bank targeted CBC with detector-frame total masses between 1.95 M ⊙ 1.95\text{\,}\mathit{M_{\odot}} and 610 M ⊙ 610\text{\,}\mathit{M_{\odot}} , and mass ratios from 0.05 to 1 ( Sakon et al. 2024 ; Joshi et al. 2025a ) .
It was divided into two disjoint regions: stellar-mass (component masses up to 200 M ⊙ 200\text{\,}\mathit{M_{\odot}} ) and IMBH (primary component mass between 200 M ⊙ 200\text{\,}\mathit{M_{\odot}} and 552 M ⊙ 552\text{\,}\mathit{M_{\odot}} and secondary component mass below 268 M ⊙ 268\text{\,}\mathit{M_{\odot}} ).
While no BBH with total mass above 400 M ⊙ 400\text{\,}\mathit{M_{\odot}} have been observed so far, cosmological redshifting of source-frame masses can shift distant stellar-mass binaries into the IMBH region in the detector frame, motivating an extended search ( Abbott et al. 2023a ) .
Templates in both regions were spin aligned, i.e. spin components in the orbital plane are zero.
Aligned spin values were allowed in [ − 0.99 , + 0.99 ] [-0.99,+0.99] for stellar-mass templates, with additional restriction to [ − 0.05 , + 0.05 ] [-0.05,+0.05] for component-masses below 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} , consistent with observations for BNS ( Stovall et al. 2018 ) .
In the IMBH region, spins were restricted to [ − 0.70 , + 0.99 ] [-0.70,+0.99] to mitigate triggers from noise transients with similar time–frequency structure as high-mass waveforms with large anti-aligned spins ( Hanna et al. 2022 ) .
The search space is illustrated in Figure 2 .

During template bank creation, templates were placed using a metric based on the IMRPhenomD approximant ( Husa et al. 2016 ; Khan et al. 2016 ) , with a lower frequency cutoff of 10 Hz 10\text{\,}\mathrm{Hz} and a maximum duration of 128 s 128\text{\,}\mathrm{s} , ensuring coverage of the detector’s sensitive band while limiting computational cost.
The duration constraint led to a template-dependent low-frequency cutoff for low-mass systems.
For example, a 1.4 M ⊙ 1.4\text{\,}\mathit{M_{\odot}} – 1.4 M ⊙ 1.4\text{\,}\mathit{M_{\odot}} binary would have a waveform duration of over 1000 s 1000\text{\,}\mathrm{s} starting from 10 Hz 10\text{\,}\mathrm{Hz} .
To stay within the 128 s 128\text{\,}\mathrm{s} constraint, its corresponding lower frequency cutoff must be raised to ∼ \sim 22 Hz 22\text{\,}\mathrm{Hz} ( Peters & Mathews 1963 ) .

Template placement was performed using manifold ( Hanna et al. 2023 ) , an algorithm based on a geometric binary tree that tiles the parameter space dictated by the minimal match constraints.
A minimal match of 97% was applied in the stellar-mass region, corresponding to a  10% expected loss in detection rate ( Owen 1996 ) , while the IMBH region used 99%, resulting in a total of ∼ 1.8 × 10 6 \sim 1.8\times 10^{6} templates.

To improve fault tolerance of the online configuration, the stellar-mass bank was interleaved into two complementary halves, each independently covering the stellar-mass region and analyzed independently at separate data centers ( Godwin 2020 ; Sakon et al. 2024 ) .
Each half was subdivided into template bins and each bin was decomposed into filters using SVD ( Cannon et al. 2012b ; Sakon et al. 2024 , SVD ;) .

After template bank construction, the detector strain data were preprocessed to ensure compatibility with the templates and to reduce noise contamination.
Data were resampled to 2048 Hz 2048\text{\,}\mathrm{Hz} and whitened.
To suppress short-duration high-amplitude noise transients that can mimic astrophysical signals, especially at high masses where template waveforms are short, amplitude-based gating was applied to the whitened data.
The gating threshold was a linear function of the chirp-mass, with values computed per template bin and expressed in units of the standard deviation of the whitened strain data.
This adaptive approach balances glitch suppression with sensitivity to real signals across the mass range ( Sachdev et al. 2019 ; Ewing et al. 2024 ) .

In parallel with gating, accurate whitening of strain data and template waveforms required careful PSD estimation to characterize frequency-dependent noise.
In the online configuration, PSD were estimated using a 4 s 4\text{\,}\mathrm{s} FFT ( FFT ) computed continuously on incoming data and used to whiten the strain in real time.

To account for longer-term noise variations that could impact the SVD ( SVD ), template waveforms were re-whitened weekly using updated PSD derived from recent data.
For template whitening, the analysis period was divided into continuous segments of up to 8 h 8\text{\,}\mathrm{h} , with each segment producing a PSD using a 8 s 8\text{\,}\mathrm{s} FFT .
The final PSD was constructed by taking the median power in each frequency bin across segments ( Messick et al. 2017 ) .
The SVD basis for each template bin were then recomputed weekly using the same PSD .
Weekly cadence balanced the need to track gradual detector noise evolution with the high computational cost of recomputing SVD ( Ewing et al. 2024 ) .

After whitening the strain data using the PSD , matched-filtering was performed in the time domain, using the SVD basis, starting at 15 Hz 15\text{\,}\mathrm{Hz} for the stellar-mass region ( 10 Hz 10\text{\,}\mathrm{Hz} for the IMBH region).
The output, an SNR time series, was scanned for peaks exceeding a threshold of 4, which were defined as triggers.
A signal-consistency statistic, ξ 2 \xi^{2} , was computed for each trigger to quantify the deviation between observed and expected SNR values across a fixed number of points centered on the peak.
Only the highest SNR trigger in each 1 s 1\text{\,}\mathrm{s} window per template bin was kept.
Templates with chirp masses up to 1.73 M ⊙ 1.73\text{\,}\mathit{M_{\odot}} used the TaylorF2 approximant and 701 samples to compute ξ 2 \xi^{2} .
Higher-mass templates used the SEOBNRv4_ROM approximant and 351 samples to compute ξ 2 \xi^{2} ( Messick et al. 2017 ) .
The resulting triggers were used to form candidates for further processing.

Candidates were classified as either single-detector or coincident.
Coincident candidates are defined as triggers from the same template in two or more detectors and occurring within the light-travel time between detectors, plus a 5 ms 5\text{\,}\mathrm{ms} window to account for timing uncertainties.
Single-detector candidates had no corresponding trigger in another detector within the window ( Sachdev et al. 2019 ) .
Candidates from the IMBH region were excluded if they were a single-detector candidate.
Each candidate was ranked using a LR quantifying the probability of astrophysical versus noise origin.
The LR incorporated per-detector SNR , the signal-consistency statistic ξ 2 \xi^{2} , local trigger rates, detector sensitivities, and prior assumptions about the CBC population.
For coincident candidates, the relative arrival times and phases at the different detectors were included, with probabilities computed assuming isotropically-distributed sources.
In contrast, single-detector candidates were down-weighted using a singles-penalty , empirically tuned via signal simulation campaigns, in order to suppress false positives while retaining sensitivity ( Sachdev et al. 2019 ) .

The LR was computed independently for each template bin to account for variations in how templates interact with detector noise.
Background distributions for each template bin were built from single-detector triggers occurring during coincident observing time.
Candidates were clustered in an 8 s 8\text{\,}\mathrm{s} window, and the candidate with the highest LR across all template bins was selected for further processing.
Further details on the LR calculation can be found in Cannon et al. 2015 ; Messick et al. 2017 ; Tsukada et al. 2023 .

Candidate significance was quantified using FAR , defined as the rate at which detector noise could produce a candidate with equal or higher LR than the candidate under consideration. FAR was estimated by populating the background LR distribution via Monte Carlo sampling of SNR and ξ 2 \xi^{2} values drawn from the empirical background, smoothed via KDE ( KDE ).
Samples were assigned coalescence times, phases, and templates from uniform distributions ( Cannon et al. 2013 ; Joshi et al. 2025a ) .
To reduce contamination of the background by astrophysical signals, a 10 s 10\text{\,}\mathrm{s} window around each GW candidate is vetted and excluded from the background, but only for candidates identified online by the online configuration ( Joshi et al. 2023 ) .

Dropped data from the online configuration was processed in an offline configuration, yielding additional candidates.
Results from both configurations were merged, and FAR recomputed using the full background collected by the online configuration ( Joshi et al. 2025b ) .
The combined set of candidates and background defined the stellar-mass search analysis.
To produce the final GWTC-4.0 results, candidates and background from the stellar-mass and IMBH search-analysis regions were combined into a unified analysis.
Each region was assigned a weight, determined from injection campaigns ( Essick et al. 2025 ) , reflecting its relative sensitivity and the expected number of detectable astrophysical signals.
The stellar-mass and IMBH search analyses were assigned weights of 0.94 0.94 and 0.06 0.06 , respectively.
The weights account for the fact that different analyses contribute unequally to the final set of candidates under the assumption of a given prior source population. FAR were rescaled by the inverse of these weights, and LR were recomputed to provide a unified, unbiased ranking ( Joshi et al. 2025a ) .

In addition to FAR , the total probability of astrophysical origin p astro p_{\mathrm{astro}} , and the classification probability for the mutually-exclusive BNS , NSBH , or BBH source classes, were calculated for each candidate.
Unlike other pipelines, GstLAL adopts a signal model that assumes the Salpeter primary mass function ( Salpeter 1955 ) for each source class, with uniform distributions in mass ratio and spin.
The source-specific probabilities were computed using a Bayesian framework that models the posterior probability distribution of the rates associated with each class.
The framework treats GW triggers as realizations of independent Poisson processes, with rate estimates derived from previous observing runs and the population properties of each source class ( Ray et al. 2023 ) .

O3 differed from O4a in search configuration, template bank design, and candidate ranking.
While GWTC-4.0 results were produced by using online results supplemented with offline analyses to avoid redundant processing, the GWTC-3.0 results were produced entirely from a post-run offline analysis ( Abbott et al. 2023a ) .
The O3 template bank extended to detector-frame total masses of 758 M ⊙ 758\text{\,}\mathit{M_{\odot}} , with aligned-spin parameters in [ − 0.999 , 0.999 ] [-0.999,0.999] for components more massive than 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} , and was constructed using a stochastic placement algorithm ( Abbott et al. 2021a ) .
No duration constraint was imposed during matched filtering with the O3 template bank.
Ranking of candidates identified by matched-filtering used an LR similar to O4a, but also incorporated the iDQ glitch likelihood ( Godwin et al. 2020 ; Abbott et al. 2021a ) .
The iDQ glitch likelihood was used only for single-detector candidates prior to GWTC-2.1 , and the singles-penalty parameter, used to down-weight such triggers, was tuned differently than in O4a.
Additionally, the LR term modeling the distribution of ξ 2 \xi^{2} used an empirically-tuned analytical function in O3, rather than being directly informed by the statistical properties of ξ 2 \xi^{2} as done in O4a.
Furthermore, data near vetted GW candidates were not excluded from background estimation before O4a.

The GstLAL pipeline used during O2 differed from O3 primarily in the template bank construction and candidate ranking methodology.
The O2 template bank covered detector-frame total masses up to 400 M ⊙ 400\text{\,}\mathit{M_{\odot}} and mass ratios from 1/98 to 1, with aligned-spin parameters in [ − 0.999 , 0.999 ] [-0.999,0.999] for components above 2 M ⊙ 2\text{\,}\mathit{M_{\odot}} ( Abbott et al. 2019a ; Mukherjee et al. 2021 ) .
The LR in O2 assumed uniform signal recovery across the template bank, ignoring the non-uniform template density and any astrophysical prior on the source population ( Abbott et al. 2021a ; Fong 2018 ) .

The O2 GstLAL pipeline differed from O1 in its template bank construction, candidate ranking methodology and data conditioning.
The O1 template bank covered detector-frame total masses from 2 M ⊙ 2\text{\,}\mathit{M_{\odot}} to 100 M ⊙ 100\text{\,}\mathit{M_{\odot}} ( Mukherjee et al. 2021 ) .
In O1, the LR was computed only for coincident candidates and excluded time and phase differences between detectors ( Hanna et al. 2020 ) .
The LR included the joint probability of observed SNR but assumed equal horizon distances across detectors: an approximation that neglected how detector-specific noise characteristics impact the horizon distance.
It was improved in O2 by pre-computing joint SNR distributions for a discrete set of horizon-distance ratios.
Additionally, the O1 pipeline also lacked a template-mass-dependent glitch excision threshold ( Sachdev et al. 2019 ) .

### III.3 MBTA

MBTA ( Abadie et al. 2012a ; Adams et al. 2016 ; Aubin et al. 2021 ; Alléné et al. 2025 ) has performed online searches for CBC since the initial-detector era science runs ( Abadie et al. 2012b ) . MBTA analyzes each detector independently using matched-filtering, before searching for candidates seen in coincidence.
To reduce the computational cost, the pipeline splits the matched-filtering process over several frequency bands (typically two).
Since O3 , MBTA runs offline search analyses as well, with the aim of more accurately assessing the significance of candidates and contributing to the GWTC ( Abbott et al. 2024 ; Abbott et al. 2023a ) .

The parameter space explored by MBTA ’s template bank is entirely defined by the detector-frame masses and spins (assumed parallel to the orbital angular momentum) of the binary components.
The O4a analysis covers individual masses greater than 1 M ⊙ 1\text{\,}\mathit{M_{\odot}} , total masses up to 500 M ⊙ 500\text{\,}\mathit{M_{\odot}} , and mass ratios ranging from 1 / 50 1/50 to 1 1 .
In line with astrophysical expectations for NS ( Stovall et al. 2018 ) , spin magnitudes are restricted to 0.05 0.05 for objects with masses below 2 M ⊙ 2\text{\,}\mathit{M_{\odot}} , while more massive objects are allowed to have spin magnitudes of up to 0.998 0.998 .
Very short templates, which tend to generate a background excess, are removed by introducing a cut-off of 200 ms 200\text{\,}\mathrm{ms} on the template duration, calculated starting from 18 Hz 18\text{\,}\mathrm{Hz} .
A visual representation of the parameter space covered by the O4a MBTA stellar-mass bank is given in the upper-right part of Figure 2 .

The template banks used for O4a are generated with different algorithms.
The stellar-mass search space is first divided into two regions, corresponding to BNS and symmetrical BBH (no more than a factor 3 3 between the two component masses).
Templates in the BNS region are geometrically placed according to a local metric estimate ( Brown et al. 2013 ) , aiming for SNR recovery of at least 98 % 98\% .
Symmetrical BBH template placement uses a hybrid algorithm ( Roy et al. 2017 ; Roy et al. 2019 ) , with a similar expected SNR recovery.
The rest of the bank is then completed using the same algorithm, with the objective of limiting the maximum SNR loss to 3.5 % 3.5\% .
As MBTA filters data in two disjoint frequency bands, a bank has been created for each of them, as well as one for the whole frequency range.
Each template from the latter bank is associated with a template from other banks, maximizing their overlap in their common frequency band. MBTA uses a total of almost 825000 825000 different templates, which are almost entirely described by approximately 55000 55000 low-frequency-band templates and 20000 20000 high-frequency-band templates.
Templates use the SpinTaylorT4 approximant ( Klein et al. 2014 ) for total masses below 4 M ⊙ 4\text{\,}\mathit{M_{\odot}} and SEOBNRv4_opt ( Bohé et al. 2017 ) above.

Before matched filtering, MBTA applies multiple pre-processing steps to the calibrated strain data delivered by the detectors.
Data are first resampled to 4096 Hz 4096\text{\,}\mathrm{Hz} .
Next, a gating procedure is applied, designed to remove short and high-amplitude glitches.
The gating used for O4 is similar to the version deployed for O3 and is triggered by drops in the detector sensitivity ( Aubin et al. 2021 ) .
It is also applied to periods of poor quality data identified by data-quality vetoes ( Abbott et al. 2020b ) .
Less than 0.1 % 0.1\% of the data provided by each detector was removed by MBTA gating during O4a ( Alléné et al. 2025 ) .
An ungated search analysis is also performed for part of the parameter space, with the aim of finding the massive, intense CBC that are likely to trigger the gating ( Aubin et al. 2021 ) .

MBTA regularly re-estimates the noise PSD of each detector by taking the median over thousands of seconds of data from several FFT , whose lengths range from seconds to hundreds of seconds, depending on the targeted region of the parameter space ( Aubin et al. 2025 ) .

For most templates, the matched-filter calculation is carried out in two disjoint frequency bands, starting at 24 Hz 24\text{\,}\mathrm{Hz} and separated at 80 Hz 80\text{\,}\mathrm{Hz} .
When a sufficiently high SNR is detected, bands are then coherently recombined to produce a unified single-detector trigger from the two bands.
The shortest templates, however, are processed using a single band starting at 20 Hz 20\text{\,}\mathrm{Hz} due to their intrinsically narrower frequency band.

Triggers retrieved with an SNR above 4.4 4.4 ( 9 9 for the ungated analysis) are recorded. MBTA then applies several tools to reject triggers produced by transient noise.
A basic χ 2 \chi^{2} test rejects any trigger whose SNR is not distributed as expected between the filtered bands ( Adams et al. 2016 ) .
Since O3, a χ 2 \chi^{2} statistic is used to measure the discrepancy between the measured SNR time series and the template autocorrelation.
The test is used to reweight the SNR , defining a single-detector ranking statistic ( Aubin et al. 2021 ) .

Since O3, MBTA has been downgrading the ranking statistics of triggers occurring during periods when detectors show signs of poor data quality.
In the O4a offline analysis, this task is performed by a new technique called SNR-Excess .
It builds a χ 2 \chi^{2} statistic from the differences between the timeseries of the maximum SNR observed around each trigger, and models based on a large population of simulated signals ( Alléné et al. 2025 ) .
This new procedure was motivated by the desire to automate and standardize a data-quality test that was performed manually online at the beginning of O4 in case of detection.
Candidates such as S230622ba, which triggered an automatic alert and was manually retracted after human verification ( LIGO Scientific Collaboration et al. 2023 ) , can now be vetoed before being released from the pipeline.

MBTA looks for coincident triggers between detectors sharing the same templates, within a limited time window.
A combined ranking statistic is computed as the quadrature sum of single detector ranking statistics.
Since O3, this statistic also includes a term measuring the consistency of arrival times, phases and amplitudes across the detectors ( Aubin et al. 2021 ) .
In addition to the search for coincident triggers between the two LIGO detectors, since the start of O4 , MBTA now also produces single-detector candidates.
In order to limit the risk of false alarms, while maximizing the chances of detecting electromagnetically-bright sources, the MBTA search for single-detector candidates is restricted to chirp masses below 7 M ⊙ 7\text{\,}\mathit{M_{\odot}} .

The significance of the candidates obtained by the stellar-mass search analysis is evaluated based on their probable origin, quantified by p astro p_{\mathrm{astro}} .
These probabilities are obtained using a method similar to the O3 method ( Andres et al. 2022 ) .
For a given astrophysical source, the ratio of expected number of foreground triggers to the total number of triggers (foreground + background) is calculated.
The foreground is estimated using population models similar to those used to estimate search sensitivity (see Section III.7 ) and by fitting the rate observed by MBTA .
The background is obtained by fitting the distribution of the ranking statistic measured by MBTA , after eliminating confidently-detected astrophysical signals.
In the case of coincidences, the statistic is increased by considering fake coincidences between noise triggers, regardless of the time of arrival.
These operations are performed over several bins in the mass and spin parameter space covered by the search.

The pipeline associates a FAR to candidates using a method similar to the p astro p_{\mathrm{astro}} background estimation.
In order to make the values of p astro p_{\mathrm{astro}} and FAR consistent with each other, and to include an astrophysical prior in the FAR definition, p astro p_{\mathrm{astro}} is used since O4a as a new ranking statistic.

MBTA performed several online search analyses during O4a using a pipeline version similar to the offline analysis described above, with a few differences documented in Alléné et al. 2025 .
All coincident candidates, as well as single-detector candidates with chirp mass below 7 M ⊙ 7\text{\,}\mathit{M_{\odot}} , from the full-bandwidth analysis with a FAR below 2 h 2\text{\,}\mathrm{h} were submitted to GraceDB with a median latency of 21 s 21\text{\,}\mathrm{s} .
In the absence of prior realistic O4 data, the online p astro p_{\mathrm{astro}} calculation performed by the pipeline during O4a used the same model as for the offline O3b ( O3b ) analysis ( Abbott et al. 2023a ) , adjusting the signal rates to account for the increased sensitivity. MBTA was also conducting early-warning searches for CBC with component masses between 1 M ⊙ 1\text{\,}\mathit{M_{\odot}} and 2.5 M ⊙ 2.5\text{\,}\mathit{M_{\odot}} and aligned spins below 0.05 0.05 , with the aim of rapidly identifying high- SNR signals.

MBTA also conducted offline search analyses during the O3 period, and thus participated in the production of the previous catalog versions GWTC-2.1 ( Abbott et al. 2024 ) and GWTC-3.0 ( Abbott et al. 2023a ) .
At that time, the pipeline processing was slightly different.
The O3 stellar-mass search template bank was created using a purely stochastic method ( Privitera et al. 2014 ) , guaranteeing a SNR loss below 3 % 3\% , compared with 2 % 2\% for parts of the O4 bank.
During O3 , the pipeline only searched for CBC with (detector-frame) total mass below 200 M ⊙ 200\text{\,}\mathit{M_{\odot}} , but no constraints on waveform duration were applied.
Prior to the introduction of the SNR-Excess method, re-ranking of triggers occurring during periods of poor data quality was handled by comparing the trigger rate before and after the application of various other rejection criteria.
Before O4 , MBTA only calculated significance for candidates seen in at least two detectors.
The FAR values were based on a ranking that assumed all templates were equiprobable, which was responsible for some inconsistencies with the associated p astro p_{\mathrm{astro}} values.
Trials factors were used to account for the various coincidence types and parameter space regions ( Aubin et al. 2021 ) .

### III.4 PyCBC

The PyCBC search pipeline ( Dal Canton et al. 2014 ; Usman et al. 2016 ; Nitz et al. 2017 ) is a descendant of the IHOPE pipeline ( Allen et al. 2012 ; Babak et al. 2013 ) , which was used to search LIGO–Virgo data during the initial detector era up to 2010 2010 ( Abadie et al. 2012b ; Aasi et al. 2013 ) .
The input to PyCBC is the calibrated strain data from the detectors, which undergo a series of conditioning steps to prepare for analysis.
After removing invalid or contaminated strain data flagged by CAT1 vetoes, we then apply high-pass filtering to suppress low-frequency noise (below 15 Hz 15\text{\,}\mathrm{Hz} ), downsampling from 16 kHz 16\text{\,}\mathrm{kHz} to 2 kHz 2\text{\,}\mathrm{kHz} to reduce data volume, and gating (windowing out) to remove loud glitches ( Usman et al. 2016 ) .
The pipeline is also limited to analyze data segments with a minimum length of 500 s 500\text{\,}\mathrm{s} , to ensure a sufficiently precise PSD estimate.

After data selection and input conditioning, data from each detector are filtered using a fixed template bank.
The templates are placed in a four-dimensional parameter space of component detector-frame masses and orbit-aligned spins.
For O4, the template bank is generated with a hybrid geometric-random placement algorithm ( Roy et al. 2017 ) , imposing a minimum template waveform duration of 70 ms 70\text{\,}\mathrm{m}\mathrm{s} which allows coverage of systems with IMBH , and applying a dynamic minimal match criterion to ensure smooth template density across the mass range ( Roy et al. 2017 ; Roy et al. 2019 ) .
The match is calculated assuming the projected LIGO O4 sensitivity that predicts a 160 Mpc 160\text{\,}\mathrm{M}\mathrm{p}\mathrm{c} BNS range ( LIGO Scientific Collaboration et al. 2022 ) .
The waveform model used is SEOBNRv5_ROM ( Pompili et al. 2023 ) for total mass above 4 M ⊙ 4\text{\,}\mathit{M_{\odot}} , and TaylorF2 ( Vines et al. 2011 ) below.
A fixed lower cutoff frequency of 15 Hz 15\text{\,}\mathrm{Hz} is applied for systems with total mass above 100 M ⊙ 100\text{\,}\mathit{M_{\odot}} .
The bank covers a total mass range of 2 M ⊙ 2\text{\,}\mathit{M_{\odot}} to 500 M ⊙ 500\text{\,}\mathit{M_{\odot}} , with mass ratios from 1 / 97.989 1/97.989 to 1 1 , and aligned spin ranges from − 0.997 -0.997 to 0.997 0.997 for BH components and from − 0.05 -0.05 to 0.05 0.05 for NS components, as shown in Figure 2 .

Data from each detector are independently matched filtered against the template bank, producing an SNR time series for each template: triggers, corresponding to potential signals, are then identified as local SNR maxima above a given threshold within predefined time windows.
A χ 2 \chi^{2} test is applied to assess whether the time–frequency distribution of power in the data matches the expected distribution from the template waveform ( Allen 2005 ) .
The pipeline re-weights the matched-filter SNR using the reduced χ 2 \chi^{2} normalized such that the expected value in Gaussian noise for a signal matching the template is unity ( Abadie et al. 2012b ; Usman et al. 2016 ) .
Triggers with re-weighted SNR below a threshold of 4 4 are discarded as they are likely to correspond to noise transients.
Since short-duration blip glitches ( Cabero et al. 2019 ) may pass the time–frequency χ 2 \chi^{2} test for some templates, a high-frequency sine-Gaussian χ 2 \chi^{2} test is used to further identify such glitches ( Nitz 2018 ) .
A single-detector ranking statistic ρ ^ \hat{\rho} is then calculated, incorporating the time–frequency and sine-Gaussian χ 2 \chi^{2} tests, as well as a correction to the SNR due to short-term PSD variability ( Mozzon et al. 2020 ) .

The next step of the pipeline is to identify candidates consistent with potential GW signals by comparing the coalescence times and template parameters of triggers from multiple detectors.
Coincident candidates are found if triggers from two or more detectors, associated with the same template, occur within a time window that accounts for the light travel time between detectors and a small margin for timing errors.
If data from more than two detectors are analyzed, coincident candidates may be formed across multiple combinations of two and three detectors via the same process.
Starting in O4, candidates consisting of triggers in only a single detector are also included ( Davies & Harry 2022 ) .

Following this, the pipeline calculates the statistical significance of candidates by estimating their FAR .
A ranking statistic is assigned to each candidate, reflecting its likelihood of being a true GW signal versus background noise.
The FAR is computed for a coincident candidate by comparing its ranking statistic to a set of artificially generated background candidates created by time-shifting triggers in one detector relative to another.
In O4a, where only LHO ( LHO ) and LLO ( LLO ) data are available, background candidates are generated by repeatedly shifting triggers in one detector with respect to the other by a fixed interval.
To ensure these candidates are statistically independent, clustering is performed on both coincident (un-shifted) and time-shifted analyses: only the candidate with the highest detection value within a set time window is kept.
To reduce background contamination due to loud signals, any candidate detected with FAR below a threshold of 1 1 per 100 yr 100\text{\,}\mathrm{yr} is removed from the background estimation for less significant candidates ( Abbott et al. 2016b ; Nitz et al. 2019 ) .

For single-detector candidates in O4, since their FAR cannot be estimated from time-shifted analysis, the ranking statistic distribution is fitted with a falling exponential, and extrapolated with a maximum possible IFAR ( IFAR ) assignment of 1000 yr 1000\text{\,}\mathrm{yr} ( Davies & Harry 2022 ) .
In times when multiple detectors are active, FAR estimates from all candidate types at the ranking statistic value of the candidate are added to give the final FAR estimate.

The ranking statistic assigned to both coincident and single-detector candidates is designed to optimize the detection rate by reflecting the relative densities of signal vs. noise over the binary source parameter space.
To account for noise variations across different templates, the single-detector background distributions are fitted, with the fit parameters allowed to vary over the template parameter space ( Nitz et al. 2017 ) .
We define an intermediate expression R 3 R_{3} , which is the basis for both the multi-detector and single-detector statistic:

Here p ⁡ ( 𝛀 | S ) p(\boldsymbol{\Omega}|\mathrm{S}) and p ⁡ ( 𝛀 | N ) p(\boldsymbol{\Omega}|\mathrm{N}) are the probabilities of a signal or noise candidate, respectively, to have extrinsic parameters 𝛀 \boldsymbol{\Omega} , comprising relative phases, arrival times and amplitudes between detectors ( Nitz et al. 2017 ) .
We consider the noise distribution p ⁡ ( 𝛀 | N ) p(\boldsymbol{\Omega}|\mathrm{N}) as uniform for a given combination of detectors, absorbing this constant factor into the normalization of p ⁡ ( 𝛀 | S ) p(\boldsymbol{\Omega}|\mathrm{S}) .
The rate of noise events is predicted from the allowed time window A N ​ { d } A_{\mathrm{N}\{d\}} for coincident events involving detectors { d } \{d\} and the expected rate of noise triggers r d , i ​ ( ρ ^ d ) r_{d,i}(\hat{\rho}_{d}) in template i i at re-weighted SNR ρ ^ d \hat{\rho}_{d} .
The last term accounts for the time-dependent rate of signals, which is proportional to the network sensitive volume for a given template, and scales with the cube of the minimum sensitive distance σ min , i \sigma_{\mathrm{min},i} over triggering detectors, normalized to an average LIGO sensitive distance σ ¯ HL , i \bar{\sigma}_{\mathrm{HL},i} .

The ranking statistic used in O4 includes two additional terms beyond Equation ( 6 ).
First, an explicit model of the signal distribution over binary masses and spins is incorporated, intended to optimize the detection rate of the known CBC population while remaining sensitive to so far unpopulated parameter regions ( Kumar & Dent 2024 ) .
Second, the noise event rate model is updated to account for variations in the rate of noise artifacts, correlated with auxiliary channels that monitor the detector state or environmental disturbances, as measured by iDQ ( Essick et al. 2020 ) .
We then have:

where d S ​ ( 𝜽 int ) d_{\mathrm{S}}(\boldsymbol{\theta}_{\rm int}) and d N ​ ( 𝜽 int ) d_{\mathrm{N}}(\boldsymbol{\theta}_{\rm int}) represent a KDE -based model distribution of signals over template parameter space 𝜽 int \boldsymbol{\theta}_{\rm int} , and the distribution of template points, respectively.
The time-dependent excess rate of non-Gaussian triggers is notated as δ d ​ ( Δ d ​ ( t ) , B d ​ ( 𝜽 int ) ) ≥ 1 \delta_{d}(\Delta_{d}(t),B_{d}(\boldsymbol{\theta}_{\rm int}))\geq 1 for a detector d d .
Our estimate of δ d \delta_{d} depends on a discrete detector state variable Δ d ​ ( t ) \Delta_{d}(t) and on an index B d ​ ( 𝜽 int ) B_{d}(\boldsymbol{\theta}_{\rm int}) labelling template bins.
We consider three possible detector states, corresponding to (i) auxiliary channels indicating significant likelihood of noise artefacts; (ii) presence of loud gated glitches nearby in time, or (iii) neither.
In the case of single-detector candidates, the ranking statistic omits terms that depend on multi-detector coincidence quantities ( Davies & Harry 2022 ) ; specifically, the terms A N ​ { d } A_{\mathrm{N}\{d\}} , p ⁡ ( 𝛀 | S ) p(\boldsymbol{\Omega}|\mathrm{S}) , and p ⁡ ( 𝛀 | N ) p(\boldsymbol{\Omega}|\mathrm{N}) present in Equation ( 6 ) are omitted.

The probability of astrophysical origin p astro p_{\mathrm{astro}} is estimated by a Poisson mixture inference ( Abbott et al. 2016a ; Abbott et al. 2016c ) , for which the distribution of signal events over the ranking statistic is estimated via histograms from a set of simulated signals and distributions of noise events are estimated via histograms of time-shifted background for coincident candidates, or via exponential fits for single-detector candidates ( Davies & Harry 2022 ) .
Such histograms are generated separately for each type of (single-detector or coincident) candidate in single-detector or multi-detector observing time to allow for differences in event rates and distributions ( Dent 2025 ) .
Marginalization over the unknown rate of astrophysical signals is performed by generalized Gauss–Laguerre quadrature ( Creighton 2019 ) .
The resulting candidate p astro p_{\mathrm{astro}} values are apportioned between different astrophysical categories using an estimate of the source chirp mass based on search outputs ( Dal Canton et al. 2021 ; Villa-Ortega et al. 2022 ) .

Several features of the PyCBC online search analysis ( Dal Canton et al. 2021 ; Nitz et al. 2018 ) differ from the offline search analysis described above.
The main differences in O4a, and their consequences for online results, are:

- • To reduce latency, multiple overlapping matched-filter analysis segments with a stride of 8 s 8\text{\,}\mathrm{s} are used, in contrast to
a typical stride of hundreds of seconds for offline search.

To reduce latency, multiple overlapping matched-filter analysis segments with a stride of 8 s 8\text{\,}\mathrm{s} are used, in contrast to
a typical stride of hundreds of seconds for offline search.

- • The bank construction is comparable to the offline search except that templates with duration below 0.15 s 0.15\text{\,}\mathrm{s} are not included, increasing robustness to loud, short-duration noise transients. The SEOBNRv4_ROM model is used instead of the more recent SEOBNRv5_ROM .

The bank construction is comparable to the offline search except that templates with duration below 0.15 s 0.15\text{\,}\mathrm{s} are not included, increasing robustness to loud, short-duration noise transients. The SEOBNRv4_ROM model is used instead of the more recent SEOBNRv5_ROM .

- • The ranking statistic for multi-detector candidates is simpler than for the offline search ( Nitz et al. 2017 , Equation 2) :
in addition to the quadrature sum of re-weighted SNR s over detectors, it includes only the network consistency term ln ⁡ ( p ⁡ ( 𝛀 | S ) / p ⁡ ( 𝛀 | N ) ) \ln(p(\boldsymbol{\Omega}|\mathrm{S})/p(\boldsymbol{\Omega}|\mathrm{N})) .

The ranking statistic for multi-detector candidates is simpler than for the offline search ( Nitz et al. 2017 , Equation 2) :
in addition to the quadrature sum of re-weighted SNR s over detectors, it includes only the network consistency term ln ⁡ ( p ⁡ ( 𝛀 | S ) / p ⁡ ( 𝛀 | N ) ) \ln(p(\boldsymbol{\Omega}|\mathrm{S})/p(\boldsymbol{\Omega}|\mathrm{N})) .

- • The significance of multi-detector candidates is initially calculated using only the two most sensitive detectors, with other detectors (if available) incorporated via a follow-up procedure.

The significance of multi-detector candidates is initially calculated using only the two most sensitive detectors, with other detectors (if available) incorporated via a follow-up procedure.

- • To account for possible short-term changes in detector behaviour, the background for multi-detector candidates is estimated from the
preceding ∼ 5 \sim\!5 hours of data in each of the two most sensitive detectors. The FAR estimate is limited in precision by this restricted
data extent, to a minimum of 1 1 per 100 yr 100\text{\,}\mathrm{yr} in the two-detector case.

To account for possible short-term changes in detector behaviour, the background for multi-detector candidates is estimated from the
preceding ∼ 5 \sim\!5 hours of data in each of the two most sensitive detectors. The FAR estimate is limited in precision by this restricted
data extent, to a minimum of 1 1 per 100 yr 100\text{\,}\mathrm{yr} in the two-detector case.

- • Single-detector candidates are generated only for templates with duration above 7 s 7\text{\,}\mathrm{s} , as these correspond to systems with potential electromagnetic emission ( Foucart et al. 2018 ) .

Single-detector candidates are generated only for templates with duration above 7 s 7\text{\,}\mathrm{s} , as these correspond to systems with potential electromagnetic emission ( Foucart et al. 2018 ) .

- • The probability of astrophysical origin is estimated via simple approximations to the densities of signal and background events ( Dent 2023 ) , in contrast to the detailed histogram estimates used by the offline calculation.

The probability of astrophysical origin is estimated via simple approximations to the densities of signal and background events ( Dent 2023 ) , in contrast to the detailed histogram estimates used by the offline calculation.

- • After the initial candidate upload to GraceDB , a follow-up analysis is performed to maximize the network SNR over template masses and aligned spin components using all available detector data, and thus to optimize the resulting spatial localization, within minutes.

After the initial candidate upload to GraceDB , a follow-up analysis is performed to maximize the network SNR over template masses and aligned spin components using all available detector data, and thus to optimize the resulting spatial localization, within minutes.

- • An early-warning search algorithm is also operated, targeting nearby mergers only, with component masses between 1 M ⊙ 1\text{\,}\mathit{M_{\odot}} and 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} and zero spins ( Nitz et al. 2020a ) .

An early-warning search algorithm is also operated, targeting nearby mergers only, with component masses between 1 M ⊙ 1\text{\,}\mathit{M_{\odot}} and 3 M ⊙ 3\text{\,}\mathit{M_{\odot}} and zero spins ( Nitz et al. 2020a ) .

The above descriptions concern PyCBC -based analyses in the first part of O4.
Here, for completeness, we summarize significant changes in search methods used for archival catalog (offline) results since the GWTC-1.0 release.
The O3 template bank was constructed using the same hybrid geometric-random method as in O4 to ensure efficient coverage of the parameter space ( Roy et al. 2017 ) .
Three different independent search analyses (PyCBC-BBH, PyCBC-Broad, and PyCBC-IMBH) were used, with each covering distinct regions of the parameter space ( Abbott et al. 2023a ; Chandra et al. 2021 ) .
The waveform model SEOBNRv4_ROM was used for systems above 4 M ⊙ 4\text{\,}\mathit{M_{\odot}} , and TaylorF2 for lower-mass systems ( Roy et al. 2019 ) .
Templates with durations below 0.15 s 0.15\text{\,}\mathrm{s} were excluded to reduce false alarms from short glitches, thereby also placing an upper limit on the mass of the systems, unlike in O4, where shorter-duration templates are included to improve coverage of high-mass systems.
The template bank used in the earlier O2 and O1 analyses ( Dal Canton & Harry 2017 ) spanned total masses from 2 M ⊙ 2\text{\,}\mathit{M_{\odot}} to 500 M ⊙ 500\text{\,}\mathit{M_{\odot}} , with mass ratios from 1 / 98 1/98 to 1 1 , and spin limits based on component mass: 0.05 0.05 for masses below 2 M ⊙ 2\text{\,}\mathit{M_{\odot}} and up to 0.998 0.998 for higher masses ( Abbott et al. 2019a ) .
For O3, the background estimation was extended to a three-detector network by using fixed relative time shifts between detectors ( Davies et al. 2020 ) , whereas in earlier runs, a two-detector method (also used in O4a) was employed.
Unlike in O4, single-detector candidates were not included in O3 or previous runs.
The O3 broad search statistic is given by Equation ( 6 ), i.e., the O4 statistic without the additional KDE and data-quality terms.
For the O3-BBH search, an alternate ranking statistic was adopted, incorporating an additional term in the broad search statistic dependent on the template chirp mass to enhance sensitivity to the observed BBH population ( Nitz et al. 2020b ) .
In earlier runs, only one type of event ( LHO – LLO ) was considered, and sensitivity variations across the parameter space, such as those described by σ i \sigma_{i} , were neglected.
As a result, many terms in the O3 statistic in Equation ( 6 ) either disappeared or became constants and were omitted ( Nitz et al. 2017 ) .

### III.5 SPIIR

SPIIR is a coherent search pipeline developed primarily for the online detection of GW signals from CBC ( Hooper et al. 2012 ; Luan et al. 2012 ; Chu et al. 2022 ) .
It became operational during O3, during which it registered 38 38 out of the 56 56 non-retracted public alerts ( Abbott et al. 2021a ; Abbott et al. 2024 ; Chu et al. 2022 ) .
The design of SPIIR focuses on efficiency and rapid processing, enabling it to provide detections with latencies around 11 s 11\text{\,}\mathrm{s} .
This capability makes SPIIR particularly useful for issuing early warning alerts for electromagnetic follow-ups of GW candidates ( Kovalam et al. 2022 ) .
While an offline version of SPIIR is under development, it has not yet participated in any of the offline searches through the end of O4a.

The SPIIR pipeline employs infinite impulse-response (IIR) filters as template banks to perform matched filtering directly in the time domain ( Hooper et al. 2012 ) .
Unlike traditional methods, which can be time-consuming, the IIR filtering approach allows SPIIR to execute matched filtering rapidly.
The primary advantage of IIR filters is their ability to approximate matched-filtering SNR in a way that can be efficiently parallelized and executed on graphics processing units (GPUs), which significantly accelerate high-performance computing tasks ( Liu et al. 2012 ; Guo et al. 2018 ) .
The SPIIR template-bank generation is a two-step process.
The first step is to generate the template points in the CBC parameter space using the stochastic placement algorithm ( Privitera et al. 2014 ; Harry et al. 2009 ) with a minimum match of 0.97 0.97 .
The approximant SpinTaylorT4 ( Klein et al. 2014 ) is used for chirp mass below 1.73 M ⊙ 1.73\text{\,}\mathit{M_{\odot}} and SEOBNRv4_ROM for larger masses.
In the second step, each corresponding waveform is decomposed into approximately 350 IIR filters ( Hooper et al. 2012 ; Liu et al. 2012 ; Guo et al. 2018 ) .
These IIR filters are then utilized for matched filtering using GPU parallelization.

The real-time data analysis process begins by retrieving strain data from a shared directory at the Caltech computing cluster for all detectors in observing mode.
The data are then conditioned, applying data-quality vetoes, down-sampling from 16 384 Hz 16\,384\text{\,}\mathrm{Hz} to 2048 Hz 2048\text{\,}\mathrm{Hz} , and whitening, which requires real-time PSD calculation.
The PSD calculation takes place using the Welch method with tens of 4 s 4\text{\,}\mathrm{s} overlapping data blocks.
This method prevents sporadic transient signals from biasing the PSD estimate.
The data are also subjected to gating to mitigate the effects of loud transient noises.
Once conditioned, the whitened data from each detector is passed through a set of IIR filters that span the parameter space of CBC templates, generating corresponding SNR time series for each template.

A key distinguishing feature of the SPIIR pipeline is its coherent search algorithm ( Bose et al. 2011 ; Harry & Fairhurst 2011 ) .
The coherent search algorithm looks for time and phase consistency across all detectors. SPIIR calculates a maximum network likelihood ratio statistic to evaluate the likelihood of a coherent GW signal being present in the data.
This approach enhances the pipeline’s sensitivity, particularly to weaker signals, and improves localization accuracy by combining data from multiple detectors.

The coherent analysis can be computationally demanding.
To address this challenge, SPIIR uses SVD ( Wen 2008 ) , which allows for efficient calculation of the coherent statistic by focusing on the most significant signal components.
This optimization reduces the complexity of the search and enables rapid scanning across different sky positions to localize the source.

After determining the coherent SNR , SPIIR applies a ξ 2 \xi^{2} signal-consistency test ( Messick et al. 2017 ) to asses the morphological consistency between data and template and combines it with the coherent SNR into a multidimensional ranking statistic. FAR are assigned by comparing candidates with background distributions generated from time-shifted analyses.
To ensure robust estimation, the pipeline collects at least one million background candidates, typically accumulated over several hours.
A minimum of one week of background data are used to assign FAR , which is extrapolated using a k k -nearest-neighbor (KNN) KDE method with k = 11 k=11 , smoothing the probability density using neighboring bins.
This approach allows accurate FAR estimation even for rare, high-significance candidates.
To account for non-stationary noise, SPIIR additionally maintains shorter-term background sets over 2 h 2\text{\,}\mathrm{h} and 1 d 1\text{\,}\mathrm{d} .
Furthermore, it stores individual single-detector SNR and ξ 2 \xi^{2} values and applies the same KNN-based extrapolation method to estimate single-detector FAR used in veto stages before making the final decision about the trigger’s validity.

In preparation for O4, SPIIR has undergone several upgrades, with some already implemented and others still in testing and review.
These improvements include: automated signal trigger removal from the background estimation, preventing astrophysical triggers from affecting the background calculation;
fine tuning of the signal consistency test ξ 2 \xi^{2} , aiming to improve sensitivity to BNS and NSBH ; and a dynamic approach to background collection.
Furthermore, SPIIR has implemented the necessary infrastructure to process KAGRA data.

### III.6 Criteria for Inclusion in the Catalog

Search pipelines can in principle produce a rate of candidates as high as one every few seconds, depending on their configuration choices.
With the sensitivity of current detectors, however, the vast majority of such candidates would have low significance and would be unlikely to have an astrophysical origin.
For practical consideration, we therefore select a smaller number of candidates to report in the GWTC.

The criterion for selecting which candidates to include has evolved with the observing runs and GWTC versions.
In GWTC-1.0 ( Abbott et al. 2019a ) , we published all candidates from O1 and O2 for which at least one matched-filtering pipeline ( PyCBC or GstLAL at the time) estimated a FAR below 1 1 per 30 d 30\text{\,}\mathrm{d} . GWTC-2.1 ( Abbott et al. 2024 ) and GWTC-3.0 ( Abbott et al. 2023a ) respectively added candidates from O3a ( O3a ) and O3b with a FAR below 1 1 per 2 d 2\text{\,}\mathrm{d} in any pipeline.
Following this logic, we now add candidates from O4a whose FAR is less than 1 1 per 2 d 2\text{\,}\mathrm{d} in any of the pipelines described in Section III , with the exception of SPIIR .

Stricter candidate selection criteria are typically applied when performing downstream analyses and for the purpose of displaying lists and properties of the candidates.
Stricter criteria might, for example, be motivated by computational or person-power considerations.
Furthermore, downstream analyses might not necessarily have the same requirements; for instance, a sufficiently large SNR might be necessary, as opposed to a sufficiently low FAR .
Such considerations, and consequently the corresponding selection criteria, might in turn evolve as data-analysis methods become more efficient.
Stricter criteria will therefore be described wherever necessary.

### III.7 Search sensitivity

Apart from the candidates themselves, an important product of search pipelines is a measurement of their sensitivity, which is necessary to diagnose the behavior of the pipelines and to infer the rate density of the astrophysical sources.
We quantify the sensitivity of the search pipelines described above by their estimated time–volume product or hypervolume ⟨ V ​ T ⟩ \langle VT\rangle ( Abbott et al. 2023a ) .
The hypervolume represents the sensitivity of a given search to a set of sources assumed uniformly distributed in both comoving volume and source-frame time.
An estimate of the total number of signals N ^ \hat{N} that a pipeline is likely to detect during a period of observation is given by

with ℛ \mathcal{R} the rate of CBC per unit comoving volume and source-frame time ( Abbott et al. 2016a ) .
In practice, hypervolumes are obtained through weighted Monte Carlo simulations,
which use simulated GW signals referred to as injections .

At this time, the population of injected signals focuses on CBC only, as no transient GW signal so far detected is inconsistent with a CBC source at high confidence.
The parameter ranges and distribution models were chosen to represent CBC signals the detectors were possibly sensitive to, based on previous releases of GWTC ( Abbott et al. 2023b ) .
The rate of injections was chosen to be much higher than the astrophysical rate in order to reach a sufficient precision in ⟨ V ​ T ⟩ \langle VT\rangle .
As the production of injections required detector PSD to be measured over each month of observation, injection analysis was performed offline.
To ensure consistency in the ⟨ V ​ T ⟩ \langle VT\rangle measurements, all pipelines contributing GWTC candidates ( GstLAL , MBTA , PyCBC , and cWB -BBH) analyzed the same sets of injections.
The pipelines processed data with injections using methods equivalent to those used to produce candidates from injection-free data, described earlier in this section.
All pipelines used background data collected by their injection-free analyses to assign significances to the recovered injections.
The choice of population priors and the injection generation process are detailed in Essick et al. 2025 , while results from the injection analysis are described in Abac et al. 2025b .

The sensitive ⟨ V ​ T ⟩ \langle VT\rangle differs between pipelines, reflecting their abilities to detect CBC within a given range of parameters as well as their different effective live times.
Furthermore, as cWB -BBH is designed to search for BBH signals as described in Section III.1 , we calculate ⟨ V ​ T ⟩ \langle VT\rangle for the corresponding masses for this pipeline.

There are differences in how pipelines process injections compared to injection-free data, which arise from computational efficiency or technical considerations and do not affect the sensitivity estimation.
The cWB -BBH pipeline performed injection generation in a 5 s 5\text{\,}\mathrm{s} time window around the time of the injections.
The GstLAL and PyCBC pipelines processed data with injection using subsets of their template banks based on the known chirp mass of the injections, in order to limit the computational cost.
In addition, GstLAL had two other major differences for its injection processing compared to its injection-free data processing.
First, injection processing was done entirely in an offline configuration, as opposed to reassigning significances to triggers obtained in online analysis, due to injection data not being available at the time of the online analysis.
Meanwhile, other pipelines processed both injection-free and injection data in their offline configurations to produce the GWTC-4.0 results and ⟨ V ​ T ⟩ \langle VT\rangle estimations.
Second, the SNR time series were only computed for a short time window around the time of the injections to limit the computational cost, as opposed to computing the SNR time series for all available data in O4a .

## IV Data Quality and Candidate Vetting

A subset of the candidates produced by the search algorithms described in
Section III undergo studies to understand the quality of the
interferometric data surrounding the candidates with a goal to characterise and, if
required, mitigate against any departures from stationary Gaussian noise such as glitches.
This is vital to ensure that downstream analyses, particularly PE (see Figure 1 and Section V ), which typically assume stationary Gaussian noise, produce unbiased results ( Pankow et al. 2018 ; Powell 2018 ; Ghonge et al. 2024 )

Event validation is the process of identifying and examining potential data-quality issues in the vicinity of a GW candidate.
We apply the process to all candidates reported by online search pipelines and labeled as significant, with an internationally-coordinated team who can provide rapid vetting and aided by an automated data-quality report framework ( Soni et al. 2025 ) .

In contrast to O3 , where LIGO and Virgo conducted separate validation processes ( Davis et al. 2022 ; Acernese et al. 2023 ) , O4 employs a unified infrastructure
across all active detectors.
This uniformity in validation improves efficiency, streamlines information flow between different analysis groups, and reduces the demand on human resources.
Once the initial online vetting is completed, all significant candidates undergo further scrutiny to determine a final assessment of the data quality status.

If data-quality issues such as glitches are identified around a candidate and these issues are not severe enough to warrant a retraction, we quantify if further action is required by comparing the PSD variance in the relevant region with expected Gaussian noise and computing a p p -value ( Mozzon et al. 2020 ) . Until November 2023, a conservative threshold of 0.1 was adopted. This threshold was then relaxed to 0.05. For p p -values greater than this threshold, we conclude the data are consistent with Gaussian noise, and the candidates are ready for downstream analyses. On the other hand, if p ≤ 0.05 p\leq 0.05 , we attempt to subtract the noise using either a modeled Bayesian inference approach implemented in BayesWave ( Pankow et al. 2018 ; Cornish et al. 2021 ; Chatziioannou et al. 2021 ; Hourihane et al. 2022 ) , or a linear noise subtraction based on auxiliary witness channels ( Davis et al. 2022 ) .
For all candidates in O4a, BayesWave was used and applied to the GDS-CALIB_STRAIN_CLEAN_AR channel as described in Abac et al. 2025c .
For past observing runs, BayesWave has predominantly been applied, except in cases where a witness channel was available ( Abbott et al. 2023a ) .
However, if the noise is extended in time or frequency, as is often the case for certain glitch classes ( Soni et al. 2020 ; Soni et al. 2024 , e.g.,) ,
making subtraction difficult, or if the data remains insufficiently stationary
after subtraction, we instead restrict the time and frequency analysis window
to avoid the afflicted region.
For badly afflicted candidates, preliminary parameter-estimation studies are routinely performed to validate the mitigation technique and understand the impact on parameter estimates.
Once a satisfactory mitigation approach has been identified, the candidates are ready for downstream analyses.

## V Parameter Estimation for CBC

For a selection of candidates identified by the search algorithms (see Section III ) and either having passed validation or with appropriate mitigation (see Section IV ), we use Bayesian inference to estimate the source parameters 𝜽 \boldsymbol{\theta} of the GW signal (see Figure 1 ), which includes both
the intrinsic parameters of the CBC source and the extrinsic parameters that localize and orient the source in spacetime ( Abac et al. 2025a ) .
These inferences come in the form of posterior distributions p ⁡ ( 𝜽 | d ) p({\boldsymbol{\theta}}|{d}) over the source parameters.
The posteriors represent our best understanding of the properties of the source and its location, including all correlations and degeneracies in the measured parameters.
The posteriors for the selected GW candidates from O4a are reported for the first time in ( Abac et al. 2025b ) .
We have not updated our inferences for candidates identified in previous observing runs.
Thus, our preferred parameter inferences for candidates identified before O4a remain the same as previously reported in Abbott et al. 2024 ; Abbott et al. 2023a , with the exception of the BNS candidate GW170817 whose preferred parameter inferences are reported in Abbott et al. 2019a .

In Sections V.2 to V.8 , we describe the broad elements of GW PE and discuss the particular choices made in each version of the catalog
in Section V.9 , noting that configuration files to reproduce the analysis of individual candidates are provided with the data release.

### V.1 Bayesian Formalism

To carry out Bayesian PE , we assume the data d d contains colored Gaussian noise
and an astrophysical GW signal which is well-approximated by a quasi-circular CBC waveform model (see Section II ), consistent with GR and absent of environmental effects.
These assumptions determine the form of our likelihood p ⁡ ( d | 𝜽 ) p({d}|{\boldsymbol{\theta}}) , which for a single detector is Gaussian in the residuals between data and waveform ( Finn 1992 ; Cutler & Flanagan 1994 ; Abac et al. 2025a ) .
We use the standard formulation for this likelihood and the associated frequency-domain
noise-weighted inner product ( Veitch et al. 2015b ; Thrane & Talbot 2019 , e.g.,) .
Given the likelihood and a prior distribution π ⁡ ( 𝜽 ) \pi({\boldsymbol{\theta}}) , we
compute the posterior distribution from Bayes’ theorem

where p ⁡ ( d ) p({d}) is the normalizing evidence:

The evidence is not required in most approaches to PE , but can be used for model comparison.

In our baseline analyses the joint likelihood also includes additional parameters to account for the calibration state of the detector and the uncertainty in this calibration (Section V.4 ).
The full likelihood is evaluated coherently across the detector network by multiplying the individual interferometer likelihoods, under the assumption that the noise is independent in each.

### V.2 Preliminary PE

After initial identification of a candidate by a search algorithm (Section III ), we carry out preliminary PE in order to understand the properties of the source and guide our analysis settings.
We choose our initial settings and waveform model using the output of the search pipelines, e.g., the point estimates of the source masses.
As needed, we carry out further analyses with modified priors or configuration settings, in some cases utilizing multiple waveform models to understand systematic modeling errors.
If there are data-quality issues, this preliminary estimation is iterated alongside glitch-mitigation studies, as described in Section IV .

Preliminary PE also guides our choice of waveform models for inference (Section II ).
Specifically, since 3 3 M ⊙ \mathit{M_{\odot}} provides a stringent upper limit on the maximum mass of a NS ( Rhoades & Ruffini 1974 ; Kalogera & Baym 1996 ) , candidates where both source masses are > 3 >3 M ⊙ \mathit{M_{\odot}} are classified as unambiguous BBH candidates.
Otherwise the source potentially contains a NS , and may be a NSBH or BNS .
For sources which may include a NS we carry out PE with waveforms that include the imprint of matter onto the GW signal in order to constrain such effects.

### V.3 Likelihood Calculation: Elements of the Inner Product

The integration of the inner product that defines the likelihood is carried out in the frequency
domain ( Abac et al. 2025a ; Veitch et al. 2015b ; Thrane & Talbot 2019 ) .
Following our standard conventions ( Abac et al. 2025a ) ,
given a discrete raw time-series data d ⁡ ( t ) {d}(t) with a duration T T and
sampling frequency f s f_{\mathrm{s}} , we first apply a FFT and divide
by the sampling frequency to produce the discrete frequency series d ~ \tilde{d} .
Similarly, time-domain waveforms are transformed into frequency series, while frequency-domain models
can be evaluated directly for use in the inner product.

The amount of data analyzed for each candidate depends on the estimated mass of the system
as determined by preliminary PE analyses,
with lower mass signals in the sensitive band for longer periods of time.
The segment of data used in PE is selected with the estimated time of coalescence set 2 s 2\text{\,}\mathrm{s} before
the end of the segment, with the total duration set to powers of 2 2 ranging from 4 s 4\text{\,}\mathrm{s} up to 128 s 128\text{\,}\mathrm{s} such that the evolution of the signal starting from f low f_{\mathrm{low}} is included.
This choice sets the discrete frequency spacing Δ ​ f = 1 / T \Delta f=1/T in the inner product.
Before transforming time-domain data to the frequency domain to evaluate the likelihood, we apply a symmetric Tukey window function ( Harris 1978 ) with a roll-on time that balances how much data in the segment is affected by the windowing and the impact of spectral leakage of the noise, especially at the lowest frequencies analyzed where the noise is steeply varying.

We compute the required integral from a lower frequency f low f_{\mathrm{low}} to f high f_{\mathrm{high}} and discard the data outside this range.
Generally, f low f_{\mathrm{low}} is set to 20 Hz 20\text{\,}\mathrm{Hz} , below which the detector noise steeply increases.
The upper frequency f high f_{\mathrm{high}} is chosen to be the Nyquist frequency, half the discrete sampling rate f s f_{\mathrm{s}} of the data, with further modifications to account for power lost due to applying a low-pass Butterworth filter
when downsampling the data to the desired sampling rate ( Veitch et al. 2015a ; Romero-Shaw et al. 2020b ) .
The result is f high = α roll ​ - ​ off ​ f s / 2 f_{\mathrm{high}}=\alpha^{\mathrm{roll\text{-}off}}f_{\mathrm{s}}/2 , with the particular choice of α roll ​ - ​ off = 0.875 \alpha^{\mathrm{roll\text{-}off}}=0.875 selected to
limit power loss to 1% ( Abbott et al. 2023a ) .
The data are downsampled to limit the computational cost of the likelihood evaluation, and f s f_{\mathrm{s}} is chosen for
each candidate to ensure that selected higher multipolar modes are resolved for candidates which coalesce in
the sensitive frequency band of the detectors, or else set to a high enough value where noise
dominates the signal power for low-mass candidates that coalesce out of the sensitive band.
This upper limit is generally f s = 4096 f_{\mathrm{s}}=4096 Hz or f s = 8192 f_{\mathrm{s}}=8192 Hz.

A key ingredient in the likelihood evaluation is an estimate of the noise PSD for the analyzed data.
In order to mitigate the effects of the nonstationary nature of the instrumental noise,
for PE results presented in the GWTC , we use an on-source estimate for the PSD generated with the BayesWave algorithm ( Cornish & Littenberg 2015 ; Littenberg & Cornish 2015 ; Cornish et al. 2021 ) .
This approach uses Bayesian inference to construct a posterior distribution over PSD realizations, and
we take the median PSD value at each frequency ( Chatziioannou et al. 2019 ) for the point-estimate used in the inner product.

### V.4 Calibration Marginalization

In order to account for the uncertain calibration of the strain data,
we allow for independent frequency-dependent shifts of the
amplitude and phase of the waveform in each interferometer ( Farr et al. 2014 ) .
The frequency-dependent shifts are modeled using additional free parameters in our waveform model,
which we call calibration parameters.
We marginalize over the calibration parameters when reporting PE results ( Abbott et al. 2016d ) .

The strain data are produced in near-real time using an initial calibration model,
which may be subsequently updated in order to recalibrate the data ( Abac et al. 2025c ) .
For the LIGO detectors the methods used to calibrate the strain data provide
a measured distribution of frequency-dependent correction factors η ~ R ​ ( f ) {\tilde{\eta}_{R}}(f) ( Cahillane et al. 2017 ; Sun et al. 2020 ; Sun et al. 2021 ; Dartez et al. 2025 ) .
These factors correct the calibrated strain data d d in each detector to the strain that would be measured with perfect calibration d ⋆ d_{\star} ,

For the Virgo detector the methods used for calibration give an estimate of the inverse of the
correction factor 1 / η ~ R 1/{\tilde{\eta}_{R}} (which has been unity through O3 ) and the corresponding
frequency-dependent uncertainties ( Accadia et al. 2014 ; Acernese et al. 2018 ; Acernese et al. 2022 ) .

The likelihood used in PE relies on knowledge of the noise properties of the imperfectly calibrated data d d through the estimated PSD .
The likelihood p ⁡ ( d | 𝜽 ) p({d}|{\boldsymbol{\theta}}) is evaluated in the frequency domain using d ~ \tilde{d} ,

where n ~ ⋆ \tilde{n}_{\star} is the true noise in the detector, assumed to be Gaussian, and n ~ = n ~ ⋆ / η ~ R \tilde{n}=\tilde{n}_{\star}/{\tilde{\eta}_{R}} is the noise in the calibrated strain, also assumed to be Gaussian.
The PSD describes the properties of n ~ \tilde{n} , so the correction factors η ~ R {\tilde{\eta}_{R}} must be applied to correct the GW model h ~ \tilde{h} to account for imperfect calibration.
The corrections 1 / η ~ R 1/{\tilde{\eta}_{R}} are approximated by small frequency-dependent amplitude and phase corrections, which are modeled using splines ( Farr et al. 2014 ) .
The values of these splines at fixed frequency nodes are the calibration parameters, and for PE we use Gaussian priors
on these additional parameters.
For LIGO data we use the median and standard deviation of the measured distribution of η ~ R {\tilde{\eta}_{R}} ( Cahillane et al. 2017 ; Sun et al. 2020 ; Sun et al. 2021 ; Dartez et al. 2025 ) to set the mean and
standard deviation of the priors over the calibration parameters describing 1 / η ~ R 1/{\tilde{\eta}_{R}} .
For Virgo data, the priors on the calibration parameters through O3 are zero-mean Gaussians with standard deviations corresponding to the directly measured uncertainties in 1 / η ~ R 1/{\tilde{\eta}_{R}} .

Up to O3 , the data from LHO and LLO were recalibrated prior to final analysis in order to approximately remove the systematic miscalibration arising from the initial model.
For PE of these candidates, we used final calibrated data as described in Table 4 of Abac et al. 2025c .
Because of this recalibration, the errors and uncertainty on the calibration parameters are small, such that the priors for the calibration parameters are nearly centered at zero (corresponding to no calibration correction).
However, in O4a the data in LHO and LLO are no longer recalibrated ( Abac et al. 2025c ) .
Nevertheless, recalibration during PE can be effectively carried out using calibration priors centered away from zero.
For this reason the priors associated with the new GW candidates presented in GWTC-4.0 may lie more than a standard
deviation away from zero for GWTC-4.0 at various frequency points.

### V.5 Priors

To estimate the posterior distribution, Equation ( 9 ), we must select an appropriate prior distribution over the binary parameters 𝜽 \boldsymbol{\theta} .
Since our inferences are made over a catalog of CBC systems with a wide range of properties and using a variety of waveform models, our prior ranges are selected to be appropriate for each candidate.
The priors chosen are agnostic and wide enough to cover the region of parameter space where the posteriors have support, while ensuring a reasonable amount of analysis time and accounting for the parameter ranges over which our waveform models are calibrated.
Prior ranges (e.g., on the component masses) are selected during preliminary PE analysis and adjusted afterward as needed, for example to ensure that
an arbitrary prior boundary does not affect the posterior.

For all candidates we use priors that are uniform over the (redshifted) detector-frame component masses ( 1 + z ) ​ m i (1+z)m_{i} , with boundaries in detector-frame total mass, detector-frame chirp mass, and mass ratio appropriate for each candidate and applied model (see Section II ).
The priors are uniform on the spin magnitudes and isotropic in spin orientations.
We use isotropic priors on the binary orientation, and priors that are uniform in comoving volume and comoving time so that the priors on the sky location are isotropic.
For this we carry out sampling in a reference cosmology ( Abac et al. 2025a ) and reweight our final samples to priors appropriate for the cosmological model of Ade et al. 2016 , which is a flat- Λ \Lambda CDM model with H 0 = 67.9 km s H_{0}={{$67.9\text{\,}\mathrm{km}\text{\,}\mathrm{s}$}} and Ω m = 0.3065 \Omega_{\mathrm{m}}={{$0.3065$}} , following our approach in past versions of the GWTC .

### V.6 Sampling from the Posterior

Due to the high dimensionality of the source parameters 𝜽 \boldsymbol{\theta} , brute-force evaluation of the posteriors is intractable.
Instead we represent the posteriors for each candidate with discrete samples 𝜽 i \boldsymbol{\theta}_{i} which represent fair draws from
the posterior distribution. The challenge then reduces to the problem of stochastically sampling from the posterior distribution p ⁡ ( 𝜽 | d ) p({\boldsymbol{\theta}}|{d}) .

A number of algorithms exist to tackle this sampling challenge.
These include nested sampling ( Skilling 2006 ) , a Monte Carlo technique to estimate the evidence and which produces samples as a byproduct,
and MCMC ( Hastings 1970 , MCMC ;) , which samples through random walks and forms the core of many sampling algorithms.
The evidence can be computed with MCMC ( MCMC ) methods by e.g., thermodynamic integration ( Goggans & Chi 2004 ; Littenberg & Cornish 2009 ) via parallel tempering ( Earl & Deem 2005 ; van der Sluys et al. 2008 ; Veitch et al. 2015b ) .
For the new candidates presented in GWTC-4.0 , we use the Dynesty ( Speagle 2020 ) nested-sampling algorithm, and accessed through the Bilby package ( Ashton et al. 2019 ; Romero-Shaw et al. 2020b ) which includes a custom stepping method optimized for use on parallelized computing resources, specifically large-core-count CPUs.

For PE results presented with previous catalog releases, we have made use of additional, highly parallelized sampling techniques to tackle computationally expensive analyses.
These include ParallelBilby ( Smith et al. 2020 ) and the RIFT algorithm ( Pankow et al. 2015 ; Lange et al. 2017 ; Wysocki et al. 2019 ) . ParallelBilby is optimized to use distributed computing to perform nested sampling. RIFT is a highly parallel, iterative sampling algorithm that uses adaptive, grid-based explorations of the likelihood while marginalizing over the extrinsic parameters, followed by a final stage of Monte Carlo sampling of the intrinsic and extrinsic parameters.
For a small number of candidates, parameter inference was carried out using LALInference ( Veitch et al. 2015b ) , which provides an implementation of MCMC and nested sampling, as well as tailored methods for proposing new sample points.

To improve sampling performance, certain parameters in the waveform model can be marginalized out of the posterior during sampling.
Depending on the waveform model employed and the GW candidate, any of the coalescence phase ( Veitch et al. 2015b ; Farr 2014 ) , coalescence time ( Farr 2014 ; Romero-Shaw et al. 2020b ) , or luminosity distance ( Singer & Price 2016 ) have been marginalized over, as discussed in Section V.9 .
This can be done analytically or numerically depending on the parameter and the details of the waveform model.
When marginalization is carried out, the full posterior distributions are reconstructed in postprocessing ( Thrane & Talbot 2019 ) .

The method of marginalizing over calibration uncertainties varies depending on the sampling method used.
For inferences carried out using RIFT , the marginalization over the calibration model parameters is carried out in post-processing, by reweighting the likelihood of samples produced first without utilizing the spline calibration model ( Payne et al. 2020 ; Abbott et al. 2023a ) .
Meanwhile, for PE using Bilby , ParallelBilby , and LALInference , the parameters of the calibration model are inferred alongside the intrinsic and extrinsic binary parameters during sampling.

A large number of PE analyses and steps within each analysis is required to produce the inferences included in GWTC-4.0 .
These analyses were managed using the Asimov software library ( Williams et al. 2023 ) .
Postprocessing of the samples is carried out with the PESummary software library ( Hoy & Raymond 2021 ) .
This includes the computation of derived parameters such as the remnant properties following BBH merger and the evolution of the spin components to large binary separations as described in Section II.4 .
These are implemented with routines in LALSuite ( LIGO Scientific Collaboration et al. 2018 ; Wette 2020 ) and used by PESummary .
For reweighting of samples, e.g., to our preferred cosmological model or to incorporate calibration marginalization with RIFT , either routines in PESummary or simple custom routines (as in the case for new candidates in GWTC-4.0 ) are used and provided with our data release.

### V.7 Posterior Samples

Following sampling, our measurements of the binary parameters 𝜽 \boldsymbol{\theta} for each candidate are represented by a discrete set of parameter values 𝜽 i \boldsymbol{\theta}_{i} sampled from the posterior distribution.
These samples can be used to compute expectation values over quantities of interest, e.g., through Monte Carlo integration.
Marginalization is achieved by only considering the dependence of the samples on the quantities that are not marginalized out.
Each sample includes the fifteen intrinsic and extrinsic parameters required to describe the GW strain from quasi-circular BBH s (systems which include NS require an additional tidal parameter per NS ) as well as the parameters required to describe the inferred calibration state.
In addition to these a number of quantities can be derived from the intrinsic parameters of the binary using the methods described in Section II.4 .
These include the final mass M f M_{\mathrm{f}} and final dimensionless spin χ f \chi_{\mathrm{f}} of the remnant compact object following coalescence, the peak luminosity ℓ peak \ell_{\text{peak}} and total energy radiated E rad E_{\mathrm{rad}} , as well as the final kick velocity of the remnant v k v_{\rm k} when the relevant waveform model supports such estimates.

Some intrinsic properties of the binaries vary over the course of the binary coalescence, i.e., the orientations of the dimensionless spins 𝝌 1 \boldsymbol{\chi}_{1} and 𝝌 2 \boldsymbol{\chi}_{2} in precessing systems.
Our initial inferences report these quantities at a reference frequency f ref f_{\rm ref} , taken to be 20 Hz 20\text{\,}\mathrm{Hz} , corresponding to a variable reference time before coalescence.
The spin tilt angles with respect to the orbital angular momentum, θ 1 \theta_{1} and θ 2 \theta_{2} , in particular carry valuable information about the formation mechanism of the binary.
These angles approach well-defined limits at infinite binary separation ( Gerosa et al. 2015 ) , where they can be used in population inferences ( Mould & Gerosa 2022 , e.g.,) , and so we report the spin tilts and derived quantities such as χ eff \chi_{\mathrm{eff}} and χ p \chi_{\mathrm{p}} in this limit.
The spins are evolved from their reference values ( Johnson-McDaniel et al. 2022b ) using PN expressions for the precession-averaged dynamics ( Gerosa et al. 2015 ; Chatziioannou et al. 2017 ) to formally infinite separations ( Gerosa et al. 2023 , cf.) .
Wherever possible, the more accurate hybrid evolution using a combination of orbit-averaged precession followed by precession-average evolution is employed, but for a small number candidates only the computationally faster precession-averaging approach is used.
We report these evolved spin quantities in our final samples for BBH candidates, and for NSBH candidates when analyzing
them with waveform models that neglect the imprint of matter onto the GW signal.

In reporting and plotting the inferred parameters for each candidate, we marginalize out all but one or two parameters at a time, and report the median value and CI of the marginalized posteriors for those parameters.
Unless otherwise noted, we report the median and 90% CI of each binary parameter, marginalizing over the others.
Generally we use symmetric CI for single parameters, so that 5% of the posterior density lies below the lower bound of the 90% CI and 5% of the density lies above the upper bound.
In some instances where the posteriors have support near a physical prior boundary, the symmetric CI gives the appearance of excluding the boundary value even if there is high probability there.
In such cases we may report the 90% HPD ( HPD ), the smallest interval containing 90% of the posterior density.
When plotting marginalized densities we make use of one- and two-dimensional KDE to produce continuous densities from samples.
Our two-dimensional credible regions are constructed using the HPD method.

Our inferences on the location of GW candidates are available in two formats.
The samples themselves represent our full posterior over the source parameters, including the sky location and distance of the detected GW sources.
In addition, we provide three-dimensional localizations in the same format as the localizations included in our public GW alerts,
by applying KDE to the samples.
These localizations are created using ligo.skymap ( Singer & Price 2016 ; Singer et al. 2016a ; Singer et al. 2016b ) , which includes the BAYESTAR package used to localize GW candidates from modeled online and offline searches.

### V.8 Approximate Spatial Localization

We do not carry out full PE for all candidates which meet the criteria for inclusion in GWTC-4.0 (Section III.6 ).
Similar to the criteria for inclusion in our past catalog releases, the criteria for full PE analysis has evolved with GWTC versions (Section V.9 ).
However, we provide approximate spatial localization for all candidates in GWTC-4.0 to enable multimessenger analyses of large samples of weak GW candidates using the same methods as for our public GW alerts.
Such methods are computationally much cheaper than full PE , and already integrated into the candidate management system.
In particular, for candidates produced by modeled CBC searches, the
approximate localization is carried out with BAYESTAR ( Singer & Price 2016 ; Singer et al. 2016a ; Singer et al. 2016b ) .
For candidates produced by cWB -BBH, the localization method is directly part of cWB and described in Section III.1 .

### V.9 Analysis Settings and Details

Here we describe the particular analysis settings which vary across the inferences carried out for each candidate in GWTC-4.0 .

#### V.9.1 New Candidates Found in O4a

We perform full Bayesian PE on a high-purity subset of the candidates (Section III.6 ), namely those with FAR < 1 ​ yr − 1 <1~\mathrm{yr}^{-1} and p astro > 0.9 p_{\mathrm{astro}}>0.9 , which is the least strict threshold we set for use in further downstream analyses.
For this subset, the analysis settings depend on the nature of the binary as inferred using preliminary PE and confirmed in our final analysis.
As described in Abac et al. 2025b these candidates include a large number of BBH as well as new NSBH , but no significant BNS candidates.

Based on preliminary PE and any input from data validation (cf. Section IV ), we categorize the signals and determine an appropriate prior, waveform model, and data segment to analyze (in all cases, the data product is based on the GDS-CALIB_STRAIN_CLEAN_AR channel, as described in Abac et al. 2025c ).
For nearly all cases, the durations are selected so that the ℓ = 3 \ell=3 , | m | = 3 |m|=3 higher harmonic is fully captured within the frequency range integrated over in our likelihood.
In each case it is possible that at the starting frequency of the waveform, even higher harmonics begin in band, which may cause aliasing in the case of time-domain waveform models.
Due to the small amplitude of such higher harmonics relative to the lower-frequency multipole moments, the effect is expected to be negligible.
Further, we adopt the additional prior during sampling such that the ℓ = 3 \ell=3 mode is resolved in band, given the chosen sampling rate.
This only modifies the prior for a small number of candidates, and we have checked that in these cases, the prior makes no discernible difference in the final posterior samples.

For all candidates the Tukey window applied before transforming time-domain data to the frequency domain has a roll-on of 1 s 1\text{\,}\mathrm{s} .
This is longer than the 0.4 s 0.4\text{\,}\mathrm{s} roll-on used in prior PE analyses.
The longer window is chosen to reduce spectral leakage, because for the first time the instrumental noise near f low f_{\mathrm{low}} is sufficiently low that the small amount of leakage from even lower frequencies into frequency range integrated over in our likelihood made noticeable impact on our analyses.

The analysis of the initial PE results to determine our final settings is carried out using the peconfigurator software package.
The resulting information is also used to determine the appropriate waveform models to use to capture systematic uncertainties across waveform models.

For BBH candidates, we use both the phenomenological IMRPhenomXPHM_SpinTaylor ( García-Quirós et al. 2020 ; Pratten et al. 2020a ; Colleoni et al. 2025b ) model and the effective one body model SEOBNRv5PHM ( Khalil et al. 2023 ; Pompili et al. 2023 ; Ramos-Buades et al. 2023 ) for all candidates.
In addition, we use NRSur7dq4 ( Varma et al. 2019a ) for those candidates whose parameters lie within the range of total mass and mass ratio values supported by the model, as determined by preliminary PE .
In the case of NRSur7dq4 we use a fixed duration of 10000 ​ ( G / c 3 ) ​ M ​ ( 1 + z ) 10000(G/c^{3})M(1+z) for the waveform model when evaluating the likelihood, with M ⁡ ( 1 + z ) M(1+z) the total detector-frame mass of the source.
For a subset of the candidates that are inferred to have unequal masses or orbital precession, we additionally use IMRPhenomXO4a ( Hamilton et al. 2021 ; Thompson et al. 2024 ) , since these are cases where systematic differences between waveform models are largest.
In the case of the exceptional BBH candidate GW231123_135430 ( Abac et al. 2025d ) , we additionally employed the time-domain phenomenological model IMRPhenomTPHM ( Estellés et al. 2022a ) .

For potential NSBH (where the secondary has posterior support in the range m 2 < 3 ​ M ⊙ m_{2}<3\mathit{M_{\odot}} as expected for NS , and the primary has posterior support in the range m 1 > 3 ​ M ⊙ m_{1}>3\mathit{M_{\odot}} as expected for BH ), we perform additional analyses with and without matter effects.
For our baseline results we employ our BBH models IMRPhenomXPHM_SpinTaylor and SEOBNRv5PHM Abac et al. 2024 , in the case of GW230529_181500; which include higher-multipolar emission and precession but neglect matter effects.
We additionally use IMRPhenomNSBH ( Thompson et al. 2020 ) and SEOBNRv4_ROM_NRTidalv2_NSBH ( Matas et al. 2020 ) which include matter effects tuned to NSBH systems but which neglect precession.
We also apply IMRPhenomPv2_NRTidalv2 ( Dietrich et al. 2019a ) , which includes precession and tidal effects.
Since these latter three models do not incorporate higher multipolar emission, we analytically marginalize over the coalescence phase.
These three models also differ in the ranges over which the primary spin has been calibrated, and thus we enforce χ 1 < 0.5 \chi_{1}<0.5 for IMRPhenomNSBH , χ 1 < 0.9 \chi_{1}<0.9 for SEOBNRv4_ROM_NRTidalv2_NSBH , and allow nearly maximal spins χ 1 < 0.99 \chi_{1}<0.99 for IMRPhenomPv2_NRTidalv2 .
In all three cases we adopt the bound χ 2 < 0.05 \chi_{2}<0.05 , corresponding to the largest projected spins near merger for Galactic BNS which will merge in a Hubble time ( Burgay et al. 2003 ; Stovall et al. 2018 ) .
Depending on the model, multiple methods to accelerate the likelihood were employed, including multibanding for IMRPhenomXPHM ( García-Quirós et al. 2021 ; Morisaki 2021 ) ,
heterodyning ( Cornish 2010 ; Cornish 2021 ; Zackay et al. 2018 ; Krishna et al. 2023 , also called relative binning;) for models including matter effects, and reduced-order quadrature ( Canizares et al. 2015 ; Smith et al. 2016 ; Morisaki et al. 2023 ) for some analyses involving IMRPhenomPv2_NRTidalv2 .
Finally, for GW230529_181500, we employ additional models with reduced physical content in order to test for the presence of effects such as precession ( Abac et al. 2024 ) .

For all new candidates presented in GWTC-4.0 , the luminosity distance is marginalized over during sampling.
For sampling we use a distance prior uniform in comoving volume and comoving time with the default cosmological model of the Astropy software package, a flat- Λ \Lambda CDM cosmology with H 0 = 67.66 ​ km ​ s − 1 ​ Mpc − 1 H_{0}=67.66~\mathrm{km\,s^{-1}\,Mpc^{-1}} and Ω m = 0.30966 \Omega_{\mathrm{m}}=0.30966 .
The cosmology assumed during sampling is not the default cosmology we present our results in.
Instead, the final samples are reweighted to our preferred cosmology ( Ade et al. 2016 ) as described in Section V.5 .

#### V.9.2 Candidates found in O1 , O2 and O3

As a cumulative catalog, GWTC-4.0 includes candidates detected during the first three observing runs of the advanced detector network.
As discussed in Section III.6 , GWTC-3.0 included GW candidates identified during these runs with FAR less than a threshold value, which is 1 per 30 d 30\text{\,}\mathrm{d} for O1 and O2 and 1 per 2 d 2\text{\,}\mathrm{d} for O3 .
We have previously performed full PE for the subset of these candidates having p astro > 0.5 p_{\mathrm{astro}}>0.5 plus the NSBH candidate GW200105_162426 ( Abbott et al. 2021b ) , and our PE results for these candidates remain the same in GWTC-4.0 .
These inferences were first presented in GWTC-2.1 ( Abbott et al. 2024 , for candidates found in O1 , O2 , and O3a ) and GWTC-3.0 ( Abbott et al. 2023a , for candidates found in O3b ).
The exception is the BNS candidate GW170817, for which the PE results were not updated in GWTC-2.1 , and so remain the same as those presented in GWTC-1.0 ( Abbott et al. 2019a ) .
Both sets of analyses from GWTC-2.1 and GWTC-3.0 used the same methods and settings which we now summarize.

For each candidate, PSD were generated using BayesWave ( Cornish & Littenberg 2015 ; Littenberg & Cornish 2015 ; Cornish et al. 2021 ; Hourihane et al. 2022 ) as described in Section V.3 .
For these candidates the roll-on of Tukey window applied to the time domain-data before transforming to the frequency domain was 0.4 s 0.4\text{\,}\mathrm{s} .
Multiple waveform models were used in each case in order to understand systematic uncertainties in the inferences.

For BBH candidates, PE was carried out using two waveform models which include higher harmonics and the effects of orbital precession.
The phenomenological model IMRPhenomXPHM ( García-Quirós et al. 2020 ; Pratten et al. 2020a ) was used with a multiscale prescription for the precession dynamics ( Chatziioannou et al. 2017 ) and sampling was carried out with Bilby .
The EOB model SEOBNRv4PHM ( Ossokine et al. 2020 ) was also used for each BBH candidate, using RIFT to carry out PE .

For the NSBH candidates, multiple waveform models were also used for PE .
Our baseline results are drawn from the same models as for BBH candidates, namely IMRPhenomXPHM and SEOBNRv4PHM .
These models include higher harmonics and precession but neglect matter effects such as the tidal deformation or disruption of the NS on the waveform.
This is because such effects are negligible for the NSBH candidates identified in O3b ( Abbott et al. 2021b ) .
In order to assess the importance of matter effects on the GW signal, models which include the effects to tidal deformation and models which are specifically tailored for NSBH systems were also used for inference.
These were IMRPhenomNSBH and SEOBNRv4_ROM_NRTidalv2_NSBH .
As with the new NSBH candidates from O4a , we analytically marginalize over the coalescence phase of these latter models which neglect higher multipolar emission.
For each model two analyses were performed, one restricting the dimensionless spin magnitude on the secondary to χ 2 ≤ 0.05 \chi_{2}\leq 0.05 , and the second allowing it to range to χ 2 ≤ 0.99 \chi_{2}\leq 0.99 or the largest value allowed by the model.
These inferences are computationally expensive, and a number of samplers were employed depending on the waveform model, including Dynesty as accessed through Bilby , RIFT , ParallelBilby , and LALInference .

Up to GWTC-4.0 , two BNS candidates have been identified, GW170817 and GW190425.
Multiple models are used for PE of GW170817 ( Abbott et al. 2019a ) .
GW170817 was analysed with three frequency-domain models using LALInference : TaylorF2 including tidal effects ( Sturani 2015 ; Isoyama et al. 2020 ; Flanagan & Hinderer 2008 ; Vines et al. 2011 ) , IMRPhenomPv2_NRTidal , and SEOBNRv4_ROM_NRTidal , and with two time-domain models using RIFT : SEOBNRv4T ( Hinderer et al. 2016 ; Steinhoff et al. 2016 ) , and TEOBResumS ( Nagar et al. 2018 ) .
For this candidate we marginalize over the phase analytically for models that assume spins aligned with the orbital plane.
As with our other analyses on candidates including NS , multiple analyses are carried out allowing only for relatively small spin magnitudes χ i ≤ 0.05 \chi_{i}\leq 0.05 and allowing for spin magnitudes up to the maximum allowed for a given model, as large as χ i ≤ 0.99 \chi_{i}\leq 0.99 .
The second BNS candidate, GW190425 ( Abbott et al. 2020c ) , was detected during O3a and its PE results updated in GWTC-2.1 .
For this candidate we present results using the precessing, tidal approximant IMRPhenomPv2_NRTidal using Dynesty through Bilby , and both relatively low- and high-spin prior limits on the component spins.
To accelerate inference we employ reduced-order quadrature.

When using Bilby or ParallelBilby to analyze candidates from the first three observing runs, the posteriors are marginalized over luminosity distance and geocenter time, with the exception of the Bilby analysis of GW190425 which only used distance marginalization.
For these candidates, initial sampling was carried out with a distance prior uniform in Euclidean volume.
During postprocessing, the posterior samples were then reweighted to the cosmological model described in Section V.5 ( Ade et al. 2016 ) .

#### V.9.3 Calibration Prior Settings for Candidates from O1 , O2 , and O3

We marginalized over the calibration uncertainties when producing
the PE results from GWTC-1.0 , GWTC-2.0 , GWTC-2.1 and GWTC-3.0 , as discussed in Section V.4 .
Due to an error in implementation, an incorrect prior on the calibration parameters for LHO and LLO was used for these results.
The priors were set using the median and CI of η ~ R {\tilde{\eta}_{R}} from Equation ( 11 ) for data from the LIGO detectors, rather than those of 1 / η ~ R 1/{\tilde{\eta}_{R}} as required by the method.
In the limit of small calibration uncertainties, this amounts to a sign error in the means of the Gaussian priors for the calibration parameters.
In the case that the means of the priors are zero the error has no effect.
However, the calibration uncertainties for LHO and LLO have nonzero means.
Meanwhile, the priors on the calibration parameters were set correctly for Virgo data.

For candidates detected in O1 , O2 , and O3 the means are generally small relative to the standard deviation of the priors on the calibration parameters.
Further the absolute sizes of the standard deviations of these parameters are small
in the sensitive band of the detectors, of the order of a few percent in amplitude and a few degrees in phase for the two LIGO interferometers ( Abbott et al. 2019a ; Abbott et al. 2021a ; Abbott et al. 2024 ; Abbott et al. 2023a ) ,
and so a priori the impact of this error on our inferences is expected to be small.
We have verified this expectation through preliminary re-analysis of the potentially impacted candidates,
carried out by repeating PE with corrected priors and by reweighting the likelihood values of
existing PE samples in order to correct for the erroneous calibration priors.
None of the scientific conclusions reported in previous studies is affected by the error.
In addition, the error does not impact the significance of any of our candidates, since the GW searches described in Section III do not incorporate the effect of uncertain strain calibration.

The typical change in the posteriors following preliminary re-analysis is within statistical sampling error,
as quantified by the Jensen–Shannon divergence ( Lin 1991 ) between one-dimensional marginal distributions
before and after correction (cf. Romero-Shaw et al. 2020b ; Abbott et al. 2021a , Appendix A) .
As a particular case, the localization of the source of GW170817 receives only a small correction when re-analyzed,
and its association with the electromagnetic counterpart emission from AT 2017gfo ( Abbott et al. 2017b ) is unaffected by the error.

Another case is GW150914, which displays visible differences in the sky location posteriors when re-analyzed (although the bounds of the 90 % 90\% CI of the right ascension and declination remain nearly unchanged).
Meanwhile, our inferences of the intrinsic parameters of GW150914 remain unchanged to within sampling errors.

While the impact on individual candidates is small, a possible concern is that this error can bias analyses
that aggregate data from multiple candidates, such as population studies and cosmological inferences.
We are investigating the impact of the calibration marginalization error on these analyses,
but the effects are expected to be negligible compared to other sources of systematic error.
This error does not impact the PE of new candidates observed in O4a ( Abac et al. 2025b ) , and
we have updated the PE results for GW230529_181500 ( Abac et al. 2024 ) to correct for the error.

### V.10 On the Likelihood used for Inference

Late in the preparation of this manuscript, we discovered a normalization error in the likelihood used for the inference codes BayesWave , Bilby , LALInference , ParallelBilby , and RIFT .
The error arises due to the incorrect application of a window factor that was intended to account for the power lost in the noise residuals due to the Tukey window applied to the data before transforming them to the frequency domain.
This error causes the likelihood to be overly constrained by a factor depending on the window function used to mitigate spectral leakage.
The incorrect likelihood p ^ ​ ( d | 𝜽 ) \hat{{p}}(d|\boldsymbol{\theta}) is related to the correct likelihood p ⁡ ( d | 𝜽 ) {p({d}|{\boldsymbol{\theta}})} via the average power in the Tukey window p ^ ​ ( d | 𝜽 ) = p ​ ( d | 𝜽 ) β \hat{{p}}(d|\boldsymbol{\theta})=p({d}|{\boldsymbol{\theta}})^{\beta} with

where T w T_{\mathrm{w}} is the roll-off time of the Tukey window to one side, and T T is the segment duration.
The window factor is applied when computing the PSD via standard methods, but should not be applied to
the data when the signal has support only where the window function is unity, as is the case in our analyses.
Although accounting for the windowing using a single window factor in PSD estimation is still an approximation when computing
the likelihood, multiple investigations and the use of
probability–probability tests ( Veitch et al. 2015b ; Romero-Shaw et al. 2020b ) have confirmed its accuracy.
Further, these tests have confirmed the normalization error in our inference codes and the correctness of our updated likelihood.
More details on the error and validation of the updated likelihood can be found in Talbot et al. 2025 .

We have reanalysed the O4a candidates presented in GWTC-4.0 using the correct likelihood and we find that the differences in the posteriors are small, but systematically widen the posterior distributions.
For the reanalyses, we use rejection sampling to reweight the samples from the original posteriors, which were produced using the incorrect likelihood.
The acceptance ratio is the ratio of the likelihoods using the correct and incorrect likelihoods, p ​ ( d | 𝜽 ) / p ^ ​ ( d | 𝜽 ) p({d}|{\boldsymbol{\theta}})/\hat{{p}}(d|\boldsymbol{\theta}) .
In some cases the rejection efficiency is poor, and so for all candidates we resample with replacement until we achieve the original number of samples.
This procedure produces a new set of unbiased samples, but the samples are not independent.
For the worst cases, T w = 1 s T_{\mathrm{w}}=$1\text{\,}\mathrm{s}$ and T = 4 s T=$4\text{\,}\mathrm{s}$ , and so β = 1.45 \beta=1.45 , which also corresponds to
overestimated SNR from PE by a factor 1.21 1.21 .
The impact is less for lower-mass candidates whose durations are larger, so that for BBH candidates with T w = 1 s T_{\mathrm{w}}=$1\text{\,}\mathrm{s}$ and T = 8 s T=$8\text{\,}\mathrm{s}$ , β = 1.19 \beta=1.19 and the SNR are overestimated by a factor of 1.09 1.09 .
The error also impacts previous analyses from O1 through O3 , but the impact is reduced because of the smaller Tukey window applied
when performing PE for candidates from those observing runs, and we have not corrected these past inferences.
For results from these previous runs, the worst cases have T w = 0.4 s T_{\mathrm{w}}=$0.4\text{\,}\mathrm{s}$ and T = 4 s T=$4\text{\,}\mathrm{s}$ , and so β = 1.14 \beta=1.14 and
the SNR are overestimated by a factor of 1.07 1.07 .
However, these new posteriors were not created in time to be included in the downstream analyses.
Therefore, for O4a candidates, we release both the original posteriors using the incorrect likelihood and the new reweighted posteriors using the correct likelihood.

## VI Waveform Consistency Tests

As we have seen in the earlier Sections, a common assumption made so far for GWTC candidates is that the signal source is a quasi-circular CBC , in vacuum, as predicted by GR .
Although no candidates have yet been proven to violate this assumption, GW190521 ( Abbott et al. 2020d ) , GW200105_042309 ( Abbott et al. 2021b ) , and GW231123_135430 ( Abac et al. 2025d ) highlight the importance of continuously checking its validity, in order to ensure the reliability of astrophysical interpretations.
One way of checking this assumption is to perform waveform consistency tests .
These tests compare different waveform reconstruction techniques to assess their agreement and identify any unexpected features in the reconstructed signals.
Waveform reconstruction techniques can be minimally modeled (as seen for cWB in Section III.1 ) or template based (Sections III and V ).
Minimally-modeled techniques use time–frequency wavelets to identify coherent features in the data of a network of multiple detectors.
This generic approach enables the discovery of unexpected phenomena (which might be present if the signal source violates the assumption of a quasi-circular CBC ) but does not provide a direct mapping between the reconstructed waveform and the source’s physical properties, such as the masses and spins of a binary system and the distance to the source.

To evaluate the consistency between template-based and minimally-modeled reconstructions, we implement a systematic injection study ( Abbott et al. 2019a ; Abbott et al. 2021a ; Abbott et al. 2023a ; Salemi et al. 2019 ; Ghonge et al. 2020 ; Johnson-McDaniel et al. 2022a ) .
This involves injecting CBC waveform samples from the posterior parameter distributions (Section V ) into detector data at times near but distinct from the candidate ( off-source injections).
These injections are then reconstructed using minimally-modeled methods.
By comparing the reconstructed waveforms from off-source injections ( w i w_{i} ) with the reconstruction of the candidate ( w ^ \hat{w} ), we can assess how well the CBC PE posteriors align with the minimally-modeled reconstruction.
We quantify the agreement between waveform reconstructions using the overlap , defined as

where h 1 h_{1} and h 2 h_{2} are the waveforms being compared and ⟨ ⋅ | ⋅ ⟩ \langle\cdot|\cdot\rangle denotes the noise-weighted inner product ( Abac et al. 2025a , Appendix B) . The overlap, 𝒪 ⁡ ( h 1 , h 2 ) \mathcal{O}(h_{1},h_{2}) , is bounded between [ − 1 , + 1 ] [-1,+1] .

For each candidate, we compute two types of overlap measurements and compare them to assess waveform consistency in terms of p p -values:

- 1. The off-source overlaps 𝒪 ⁡ ( w i , h i ) \mathcal{O}(w_{i},h_{i}) between injected waveforms and their minimally-modeled reconstructions, forming a reference distribution 𝒪 \mathcal{O} ;

The off-source overlaps 𝒪 ⁡ ( w i , h i ) \mathcal{O}(w_{i},h_{i}) between injected waveforms and their minimally-modeled reconstructions, forming a reference distribution 𝒪 \mathcal{O} ;

- 2. The on-source overlap 𝒪 ⁡ ( w ^ , h maxL ) \mathcal{O}(\hat{w},h_{\mathrm{maxL}}) between the maximum-likelihood posterior sample and the actual minimally-modeled reconstruction.

The on-source overlap 𝒪 ⁡ ( w ^ , h maxL ) \mathcal{O}(\hat{w},h_{\mathrm{maxL}}) between the maximum-likelihood posterior sample and the actual minimally-modeled reconstruction.

This comparison has an inherent asymmetry: for off-source cases, we calculate the overlap between known waveforms and their minimally-modeled reconstructions, while for on-source cases, we compare the maximum-likelihood template from PE with the minimally-modeled reconstruction.
This asymmetry typically results in off-source matches being systematically lower than what would be expected from a true null distribution ( Abbott et al. 2023a ) .
Consequently, the derived p p -values are conservative by construction.
Despite this limitation, the on-source p p -value remains a useful indicator for identifying unexpected signal features, though with reduced statistical power compared to an unbiased test.

To ensure reliable waveform consistency tests, we selected all O4a candidates that meet four key criteria:
(i) data availability from both LIGO detectors,
(ii) presence of PE results using the NRSur7dq4 waveform family,
(iii) detector-frame chirp mass ( 1 + z ) ​ ℳ > 15 ​ M ⊙ (1+z)\mathcal{M}>15\mathit{M_{\odot}} , and
(iv) a network SNR > 10 \acs{SNR}>$10$ .
These criteria reflect that minimally-modeled methods require multi-detector data, and that they are particularly effective for high-mass CBC with high SNR signals.

The candidates satisfying these criteria are analyzed in a companion paper ( Abac et al. 2025b ) using three minimally-modeled waveform reconstruction methods: BayesWave ( Cornish & Littenberg 2015 ; Cornish et al. 2021 ; Ghonge et al. 2020 ) , and two configurations of the cWB pipeline described in Section III.1 .
Specifically, cWB-2G ( Klimenko et al. 2016 ; Drago et al. 2020 ) which employs the WDM wavelet transform and an excess power statistic to identify coherent features and cWB -BBH ( Klimenko 2022 ) which uses the WaveScan transform and a cross-power statistic.
Both BayesWave and cWB-2G are designed for generic GW transients, whereas cWB -BBH is optimized for CBC signals, also adopting specialized frequency bands and time–frequency resolutions.

For each selected candidate, our injection campaign used for

- • BayesWave approximately 400 400 random posterior samples injected within ± 8192 s \pm$8192\text{\,}\mathrm{s}$ of the candidate time,

BayesWave approximately 400 400 random posterior samples injected within ± 8192 s \pm$8192\text{\,}\mathrm{s}$ of the candidate time,

- • cWB-2G and cWB -BBH several thousand random posterior samples injected across a 2–3 week period surrounding the candidate time.

cWB-2G and cWB -BBH several thousand random posterior samples injected across a 2–3 week period surrounding the candidate time.

This analysis provides a robust statistical baseline to quantify the degree of agreement between template-based and minimally-modeled reconstructions for a relatively large subset of the candidates from GWTC-4.0 . By comparing the on-source overlap to the distribution from off-source injections, we can verify their consistency with the quasi-circular CBC hypothesis, as well as identify those that may exhibit unexpected features.

## VII Data Management

The workflow of data analyses described in this paper outlines a complex chain of disparate analyses required to find and characterize GW transients (see Figure 1 ).
In addition to the internal complexity of each analysis, coordinating each stage of this analysis and effectively tracking that input and output data is a significant challenge.
This challenge grows with the number of GW candidates observed, necessitating the development of tools to manage these tasks with little to no human intervention.
For O4a , this development included the augmentation of existing infrastructure and the development of new software packages including cbcflow and the catalog data-product pipeline.

The online and offline analysis results from the search pipelines described in Section III are stored in GraceDB ( Moe et al. 2014 ) .
For offline results, GraceDB is also used to generate the final candidate list for the catalog.
To facilitate the tracking of these offline results, GraceDB has been augmented to provide version-controlled snapshots of the state of the catalog during the progression of the offline analyses.

As in GWTC-2.0 , GWTC-2.1 , and GWTC-3.0 , the PE analyses described in Section V are managed with the Asimov software package ( Williams et al. 2023 ) . Asimov ingests data-quality recommendations and preliminary PE analyses, and uses this to automatically determine appropriate configuration for PE analyses, as well as automating the production of PSD estimates.
Once all desired PE is complete, Asimov packages results into a standard format including all inputs and configuration required for reproduction using PESummary ( Hoy & Raymond 2021 ) .

The cbcflow ( Ashton et al. 2022 ) software package is used to manage the flow of data between the various analyses and to track metadata about each stage of the analysis.
A monitor process fetches search metadata from GraceDB and preliminary PE results from a shared directory on the Caltech computing cluster.
Data-quality information about candidates is updated following the studies described in Section IV . Asimov reads cbcflow for search, data-quality, and preliminary- PE metadata, which is used to configure production analyses.
Upon completion of those analyses, metadata about them are written back to cbcflow .
All other downstream analyses such as searches for lensed pairs of candidates ( Abac et al. 2025e ) and tests of GR ( Abac et al. 2025f ; Abac et al. 2025g ; Abac et al. 2025h ) also utilize cbcflow to track their progress and results.

Finally, the release data product is assembled by a collection of scripts.
These read cbcflow to identify the preferred search and PE results, as well as tracking their finalization status.
These are then collated into the data product itself, and tables of summary information are generated to facilitate downstream use.

## VIII Conclusion

Leading on from the introduction presented in Abac et al. 2025a , this article describes the analysis methods used to transform the interferometric strain data from the LVK detectors into version 4.0 of the GWTC ; the results of these analyses are presented in Abac et al. 2025b .
We began in Section II with a description of the waveform models used to describe the GW signals from CBC involving BH and NS .
In Section III , we described the search methods we use to filter the strain data to identify candidate transient GW signals (sensitive to both CBC sources as well as minimally-modeled bursts of GW radiation), and how these candidates are then ranked to identify the most significant ones.
Likely GW candidates are then studied to understand the quality of data and identify any transient non-Gaussian noise that may bias later analyses (see Section IV ).
Section V described how a subset of likely GW candidates are then characterized using computational Bayesian inference methods to estimate the parameters of the GW source, such as the masses and spins of the compact objects involved.
The PE results however assume that the GW source is a quasi-circular CBC in vacuum as modeled in Section II .
To check this assumption, we described in Section VI how waveform consistency tests compare different waveform reconstruction techniques to assess their agreement and identify any unexpected features in the reconstructed signals.
Finally, in Section VII , we described the data management and workflow tools used to coordinate the various analyses and track the input and output data.

The methods described in this work are continually developed to improve the capabilities of the LVK network to detect and characterize GW transients.
Specifically, as the detectors evolve towards higher sensitivity, and more detectors are added to the network, we continue to see a greater number of signals and more high-fidelity signals at larger SNR ( Abbott et al. 2020a ) .
This necessitates efficiency improvements across all the methods to avoid computational bottlenecks and to ensure that the GW transient candidates can be processed in a timely manner.
Moreover, the increased SNR requires refinements to the waveform models to reduce systematic biases as much as possible.
The evolution of the detectors also necessitates continual improvements to the data analysis methods to ensure optimal data processing (e.g., as the noise floor of the detectors lowers, new glitch classes may become relevant, requiring development to searches and data-quality studies).
Finally, as the time–volume explored increases, we hope to further expand the range of astrophysical sources that can be detected and characterized, which in turn requires the development of new models, search, and PE methods.

Data Availability: The data products generated by the methods described within this work are openly available in the GWTC-4 online catalog, which is hosted at https://gwosc.org/GWTC-4.0 and documented further in Abac et al. 2025c .

## Acknowledgements

This material is based upon work supported by NSF’s LIGO Laboratory, which is a
major facility fully funded by the National Science Foundation.
The authors also gratefully acknowledge the support of
the Science and Technology Facilities Council (STFC) of the
United Kingdom, the Max-Planck-Society (MPS), and the State of
Niedersachsen/Germany for support of the construction of Advanced LIGO
and construction and operation of the GEO 600 detector.
Additional support for Advanced LIGO was provided by the Australian Research Council.
The authors gratefully acknowledge the Italian Istituto Nazionale di Fisica Nucleare (INFN),
the French Centre National de la Recherche Scientifique (CNRS) and
the Netherlands Organization for Scientific Research (NWO)
for the construction and operation of the Virgo detector
and the creation and support of the EGO consortium.
The authors also gratefully acknowledge research support from these agencies as well as by
the Council of Scientific and Industrial Research of India,
the Department of Science and Technology, India,
the Science & Engineering Research Board (SERB), India,
the Ministry of Human Resource Development, India,
the Spanish Agencia Estatal de Investigación (AEI),
the Spanish Ministerio de Ciencia, Innovación y Universidades,
the European Union NextGenerationEU/PRTR (PRTR-C17.I1),
the ICSC - CentroNazionale di Ricerca in High Performance Computing, Big Data
and Quantum Computing, funded by the European Union NextGenerationEU,
the Comunitat Autonòma de les Illes Balears through the Conselleria d’Educació i Universitats,
the Conselleria d’Innovació, Universitats, Ciència i Societat Digital de la Generalitat Valenciana and
the CERCA Programme Generalitat de Catalunya, Spain,
the Polish National Agency for Academic Exchange,
the National Science Centre of Poland and the European Union - European Regional
Development Fund;
the Foundation for Polish Science (FNP),
the Polish Ministry of Science and Higher Education,
the Swiss National Science Foundation (SNSF),
the Russian Science Foundation,
the European Commission,
the European Social Funds (ESF),
the European Regional Development Funds (ERDF),
the Royal Society,
the Scottish Funding Council,
the Scottish Universities Physics Alliance,
the Hungarian Scientific Research Fund (OTKA),
the French Lyon Institute of Origins (LIO),
the Belgian Fonds de la Recherche Scientifique (FRS-FNRS),
Actions de Recherche Concertées (ARC) and
Fonds Wetenschappelijk Onderzoek - Vlaanderen (FWO), Belgium,
the Paris Île-de-France Region,
the National Research, Development and Innovation Office of Hungary (NKFIH),
the National Research Foundation of Korea,
the Natural Sciences and Engineering Research Council of Canada (NSERC),
the Canadian Foundation for Innovation (CFI),
the Brazilian Ministry of Science, Technology, and Innovations,
the International Center for Theoretical Physics South American Institute for Fundamental Research (ICTP-SAIFR),
the Research Grants Council of Hong Kong,
the National Natural Science Foundation of China (NSFC),
the Israel Science Foundation (ISF),
the US-Israel Binational Science Fund (BSF),
the Leverhulme Trust,
the Research Corporation,
the National Science and Technology Council (NSTC), Taiwan,
the United States Department of Energy,
and
the Kavli Foundation.
The authors gratefully acknowledge the support of the NSF, STFC, INFN and CNRS for provision of computational resources.

This work was supported by MEXT,
the JSPS Leading-edge Research Infrastructure Program,
JSPS Grant-in-Aid for Specially Promoted Research 26000005,
JSPS Grant-in-Aid for Scientific Research on Innovative Areas 2402: 24103006,
24103005, and 2905: JP17H06358, JP17H06361 and JP17H06364,
JSPS Core-to-Core Program A. Advanced Research Networks,
JSPS Grants-in-Aid for Scientific Research (S) 17H06133 and 20H05639,
JSPS Grant-in-Aid for Transformative Research Areas (A) 20A203: JP20H05854,
the joint research program of the Institute for Cosmic Ray Research,
University of Tokyo,
the National Research Foundation (NRF),
the Computing Infrastructure Project of the Global Science experimental Data hub
Center (GSDC) at KISTI,
the Korea Astronomy and Space Science Institute (KASI),
the Ministry of Science and ICT (MSIT) in Korea,
Academia Sinica (AS),
the AS Grid Center (ASGC) and the National Science and Technology Council (NSTC)
in Taiwan under grants including the Science Vanguard Research Program,
the Advanced Technology Center (ATC) of NAOJ,
and the Mechanical Engineering Center of KEK.

Additional acknowledgements for support of individual authors may be found in the following document: https://dcc.ligo.org/LIGO-M2300033/public .
For the purpose of open access, the authors have applied a Creative Commons Attribution (CC BY)
license to any Author Accepted Manuscript version arising.
We request that citations to this article use ’A. G. Abac et al. (LIGO-Virgo-KAGRA Collaboration), …’ or similar phrasing, depending on journal convention.

## References

- Aasi et al. (2013) Aasi, J., et al. 2013, Phys. Rev. D, 87, 022002,
doi: 10.1103/PhysRevD.87.022002

- Aasi et al. (2015) —. 2015, Class. Quant. Grav., 32, 074001,
doi: 10.1088/0264-9381/32/7/074001

- Abac et al. (2024) Abac, A. G., et al. 2024, Astrophys. J. Lett., 970, L34,
doi: 10.3847/2041-8213/ad5beb

- Abac et al. (2025a) —. 2025a, To be published in this issue. https://dcc.ligo.org/LIGO-P2400293/public

- Abac et al. (2025b) —. 2025b, To be published in this issue. https://dcc.ligo.org/LIGO-P2400386/public

- Abac et al. (2025c) —. 2025c, To be published in this issue. https://dcc.ligo.org/LIGO-P2500167/public

- Abac et al. (2025d) —. 2025d. https://arxiv.org/abs/2507.08219

- Abac et al. (2025e) —. 2025e, To be published in this issue

- Abac et al. (2025f) —. 2025f, To be published in this issue

- Abac et al. (2025g) —. 2025g, To be published in this issue

- Abac et al. (2025h) —. 2025h, To be published in this issue

- Abadie et al. (2012a) Abadie, J., et al. 2012a, Astrophys. J., 760, 12,
doi: 10.1088/0004-637X/760/1/12

- Abadie et al. (2012b) —. 2012b, Phys. Rev. D, 85, 082002,
doi: 10.1103/PhysRevD.85.082002

- Abbott et al. (2016a) Abbott, B. P., et al. 2016a, Astrophys. J. Lett., 833, L1,
doi: 10.3847/2041-8205/833/1/L1

- Abbott et al. (2016b) —. 2016b, Phys. Rev. X, 6, 041015,
doi: 10.1103/PhysRevX.6.041015

- Abbott et al. (2016c) —. 2016c, Astrophys. J. Suppl., 227, 14,
doi: 10.3847/0067-0049/227/2/14

- Abbott et al. (2016d) —. 2016d, Phys. Rev. Lett., 116, 241102,
doi: 10.1103/PhysRevLett.116.241102

- Abbott et al. (2017a) —. 2017a, Phys. Rev. Lett., 119, 161101,
doi: 10.1103/PhysRevLett.119.161101

- Abbott et al. (2017b) —. 2017b, Astrophys. J. Lett., 848, L12,
doi: 10.3847/2041-8213/aa91c9

- Abbott et al. (2019a) —. 2019a, Phys. Rev. X, 9, 031040,
doi: 10.1103/PhysRevX.9.031040

- Abbott et al. (2019b) —. 2019b, Astrophys. J., 875, 161,
doi: 10.3847/1538-4357/ab0e8f

- Abbott et al. (2020a) —. 2020a, Living Rev. Rel., 23, 3,
doi: 10.1007/s41114-020-00026-9

- Abbott et al. (2020b) —. 2020b, Class. Quant. Grav., 37, 055002,
doi: 10.1088/1361-6382/ab685e

- Abbott et al. (2020c) —. 2020c, Astrophys. J. Lett., 892, L3,
doi: 10.3847/2041-8213/ab75f5

- Abbott et al. (2020d) Abbott, R., et al. 2020d, Phys. Rev. Lett., 125, 101102,
doi: 10.1103/PhysRevLett.125.101102

- Abbott et al. (2021a) —. 2021a, Phys. Rev. X, 11, 021053,
doi: 10.1103/PhysRevX.11.021053

- Abbott et al. (2021b) —. 2021b, Astrophys. J. Lett., 915, L5,
doi: 10.3847/2041-8213/ac082e

- Abbott et al. (2023a) —. 2023a, Phys. Rev. X, 13, 041039,
doi: 10.1103/PhysRevX.13.041039

- Abbott et al. (2023b) —. 2023b, Phys. Rev. X, 13, 011048,
doi: 10.1103/PhysRevX.13.011048

- Abbott et al. (2024) —. 2024, Phys. Rev. D, 109, 022001, doi: 10.1103/PhysRevD.109.022001

- Accadia et al. (2014) Accadia, T., et al. 2014, Class. Quant. Grav., 31, 165013,
doi: 10.1088/0264-9381/31/16/165013

- Acernese et al. (2015) Acernese, F., et al. 2015, Class. Quant. Grav., 32, 024001,
doi: 10.1088/0264-9381/32/2/024001

- Acernese et al. (2018) —. 2018, Class. Quant. Grav., 35, 205004, doi: 10.1088/1361-6382/aadf1a

- Acernese et al. (2022) —. 2022, Class. Quant. Grav., 39, 045006, doi: 10.1088/1361-6382/ac3c8e

- Acernese et al. (2023) —. 2023, Class. Quant. Grav., 40, 185006, doi: 10.1088/1361-6382/acd92d

- Adams et al. (2016) Adams, T., Buskulic, D., Germain, V., et al. 2016, Class. Quant. Grav., 33,
175012, doi: 10.1088/0264-9381/33/17/175012

- Ade et al. (2016) Ade, P. A. R., et al. 2016, Astron. Astrophys., 594, A13,
doi: 10.1051/0004-6361/201525830

- Agathos et al. (2015) Agathos, M., Meidam, J., Del Pozzo, W., et al. 2015, Phys. Rev. D, 92,
023012, doi: 10.1103/PhysRevD.92.023012

- Ajith et al. (2007) Ajith, P., et al. 2007, Class. Quant. Grav., 24, S689,
doi: 10.1088/0264-9381/24/19/S31

- Ajith et al. (2011) —. 2011, Phys. Rev. Lett., 106, 241101,
doi: 10.1103/PhysRevLett.106.241101

- Akcay et al. (2019) Akcay, S., Bernuzzi, S., Messina, F., et al. 2019, Phys. Rev. D, 99, 044051,
doi: 10.1103/PhysRevD.99.044051

- Akutsu et al. (2019) Akutsu, T., et al. 2019, Nature Astron., 3, 35,
doi: 10.1038/s41550-018-0658-y

- Allen (2005) Allen, B. 2005, Phys. Rev. D, 71, 062001, doi: 10.1103/PhysRevD.71.062001

- Allen et al. (2012) Allen, B., Anderson, W. G., Brady, P. R., Brown, D. A., & Creighton, J. D. E.
2012, Phys. Rev. D, 85, 122006, doi: 10.1103/PhysRevD.85.122006

- Alléné et al. (2025) Alléné, C., et al. 2025, Class. Quant. Grav., 42, 105009,
doi: 10.1088/1361-6382/add234

- Andres et al. (2022) Andres, N., et al. 2022, Class. Quant. Grav., 39, 055002,
doi: 10.1088/1361-6382/ac482a

- Ashton et al. (2022) Ashton, G., Udall, R., & Yarbrough, Z. 2022, CBC Workflow. https://git.ligo.org/cbc/projects/cbcflow

- Ashton et al. (2019) Ashton, G., et al. 2019, Astrophys. J. Suppl., 241, 27,
doi: 10.3847/1538-4365/ab06fc

- Aubin et al. (2021) Aubin, F., et al. 2021, Class. Quant. Grav., 38, 095004,
doi: 10.1088/1361-6382/abe913

- Aubin et al. (2025) Aubin, F., Bentara, I., Buskulic, D., et al. 2025, The MBTA PSD calculation
for the O4a offline all-sky search, Tech. Rep. TDS-0722A. https://tds.virgo-gw.eu/?r=25024

- Babak et al. (2013) Babak, S., et al. 2013, Phys. Rev. D, 87, 024033,
doi: 10.1103/PhysRevD.87.024033

- Barausse et al. (2012) Barausse, E., Buonanno, A., Hughes, S. A., et al. 2012, Phys. Rev. D, 85,
024046, doi: 10.1103/PhysRevD.85.024046

- Bernuzzi et al. (2015) Bernuzzi, S., Nagar, A., Dietrich, T., & Damour, T. 2015, Phys. Rev. Lett.,
114, 161103, doi: 10.1103/PhysRevLett.114.161103

- Bhaumik et al. (2025) Bhaumik, S., Gayathri, V., Bartos, I., et al. 2025, Phys. Rev. D, 111,
123032, doi: 10.1103/hwr5-scp4

- Biscoveanu et al. (2021) Biscoveanu, S., Isi, M., Varma, V., & Vitale, S. 2021, Phys. Rev. D, 104,
103018, doi: 10.1103/PhysRevD.104.103018

- Blackman et al. (2017a) Blackman, J., Field, S. E., Scheel, M. A., et al. 2017a, Phys.
Rev. D, 95, 104023, doi: 10.1103/PhysRevD.95.104023

- Blackman et al. (2017b) —. 2017b, Phys. Rev. D, 96, 024058,
doi: 10.1103/PhysRevD.96.024058

- Blanchet (2014) Blanchet, L. 2014, Living Rev. Rel., 17, 2, doi: 10.12942/lrr-2014-2

- Bohé et al. (2016) Bohé, A., Hannam, M., Husa, S., et al. 2016, PhenomPv2 - Technical Notes
for LAL Implementation, Tech. Rep. LIGO-T1500602, LIGO Project. https://dcc.ligo.org/LIGO-T1500602

- Bohe et al. (2013) Bohe, A., Marsat, S., Faye, G., & Blanchet, L. 2013, Class. Quant. Grav., 30,
075017, doi: 10.1088/0264-9381/30/7/075017

- Bohé et al. (2017) Bohé, A., et al. 2017, Phys. Rev. D, 95, 044028,
doi: 10.1103/PhysRevD.95.044028

- Borchers et al. (2024) Borchers, A., Ohme, F., Mielke, J., & Ghosh, S. 2024, Phys. Rev. D, 110,
024037, doi: 10.1103/PhysRevD.110.024037

- Bose et al. (2011) Bose, S., Dayanga, T., Ghosh, S., & Talukder, D. 2011, Classical and Quantum
Gravity, 28, 134009, doi: 10.1088/0264-9381/28/13/134009

- Boyle et al. (2011) Boyle, M., Owen, R., & Pfeiffer, H. P. 2011, Phys. Rev. D, 84, 124011,
doi: 10.1103/PhysRevD.84.124011

- Brown et al. (2013) Brown, D. A., Kumar, P., & Nitz, A. H. 2013, Phys. Rev. D, 87, 082004,
doi: 10.1103/PhysRevD.87.082004

- Buonanno et al. (2003) Buonanno, A., Chen, Y.-b., & Vallisneri, M. 2003, Phys. Rev. D, 67, 104025,
doi: 10.1103/PhysRevD.67.104025

- Buonanno & Damour (1999) Buonanno, A., & Damour, T. 1999, Phys. Rev. D, 59, 084006,
doi: 10.1103/PhysRevD.59.084006

- Buonanno & Damour (2000) —. 2000, Phys. Rev. D, 62, 064015, doi: 10.1103/PhysRevD.62.064015

- Buonanno et al. (2009) Buonanno, A., Iyer, B., Ochsner, E., Pan, Y., & Sathyaprakash, B. S. 2009,
Phys. Rev. D, 80, 084043, doi: 10.1103/PhysRevD.80.084043

- Buonanno et al. (2007) Buonanno, A., Pan, Y., Baker, J. G., et al. 2007, Phys. Rev. D, 76, 104049,
doi: 10.1103/PhysRevD.76.104049

- Burgay et al. (2003) Burgay, M., et al. 2003, Nature, 426, 531, doi: 10.1038/nature02124

- Cabero et al. (2019) Cabero, M., et al. 2019, Class. Quant. Grav., 36, 15,
doi: 10.1088/1361-6382/ab2e14

- Cahillane et al. (2017) Cahillane, C., et al. 2017, Phys. Rev. D, 96, 102001,
doi: 10.1103/PhysRevD.96.102001

- Calderón Bustillo et al. (2016) Calderón Bustillo, J., Husa, S., Sintes, A. M., & Pürrer, M. 2016,
Phys. Rev. D, 93, 084019, doi: 10.1103/PhysRevD.93.084019

- Calderón Bustillo et al. (2017) Calderón Bustillo, J., Laguna, P., & Shoemaker, D. 2017, Phys. Rev. D, 95,
104038, doi: 10.1103/PhysRevD.95.104038

- Calderón Bustillo et al. (2021) Calderón Bustillo, J., Sanchis-Gual, N., Torres-Forné, A., & Font, J. A.
2021, Phys. Rev. Lett., 126, 201101, doi: 10.1103/PhysRevLett.126.201101

- Canizares et al. (2015) Canizares, P., Field, S. E., Gair, J., et al. 2015, Phys. Rev. Lett., 114,
071104, doi: 10.1103/PhysRevLett.114.071104

- Cannon et al. (2012a) Cannon, K., Hanna, C., & Keppel, D. 2012a, Phys. Rev. D, 85,
081504, doi: 10.1103/PhysRevD.85.081504

- Cannon et al. (2013) —. 2013, Phys. Rev. D, 88, 024025, doi: 10.1103/PhysRevD.88.024025

- Cannon et al. (2015) Cannon, K., Hanna, C., & Peoples, J. 2015. https://arxiv.org/abs/1504.04632

- Cannon et al. (2012b) Cannon, K., et al. 2012b, Astrophys. J., 748, 136,
doi: 10.1088/0004-637X/748/2/136

- Cannon et al. (2020) —. 2020. https://arxiv.org/abs/2010.05082

- Capano et al. (2014) Capano, C., Pan, Y., & Buonanno, A. 2014, Phys. Rev. D, 89, 102003,
doi: 10.1103/PhysRevD.89.102003

- Chandra et al. (2021) Chandra, K., Villa-Ortega, V., Dent, T., et al. 2021, Phys. Rev. D, 104,
042004, doi: 10.1103/PhysRevD.104.042004

- Chatziioannou (2020) Chatziioannou, K. 2020, Gen. Rel. Grav., 52, 109,
doi: 10.1007/s10714-020-02754-3

- Chatziioannou et al. (2015) Chatziioannou, K., Cornish, N., Klein, A., & Yunes, N. 2015, Astrophys. J.
Lett., 798, L17, doi: 10.1088/2041-8205/798/1/L17

- Chatziioannou et al. (2021) Chatziioannou, K., Cornish, N., Wijngaarden, M., & Littenberg, T. B. 2021,
Phys. Rev. D, 103, 044013, doi: 10.1103/PhysRevD.103.044013

- Chatziioannou et al. (2019) Chatziioannou, K., Haster, C.-J., Littenberg, T. B., et al. 2019, Phys. Rev.
D, 100, 104004, doi: 10.1103/PhysRevD.100.104004

- Chatziioannou et al. (2013) Chatziioannou, K., Klein, A., Yunes, N., & Cornish, N. 2013, Phys. Rev. D, 88,
063011, doi: 10.1103/PhysRevD.88.063011

- Chatziioannou et al. (2017) —. 2017, Phys. Rev. D, 95, 104004, doi: 10.1103/PhysRevD.95.104004

- Chia et al. (2024) Chia, H. S., Edwards, T. D. P., Wadekar, D., et al. 2024, Phys. Rev. D, 110,
063007, doi: 10.1103/PhysRevD.110.063007

- Chu et al. (2022) Chu, Q., et al. 2022, Phys. Rev. D, 105, 024023,
doi: 10.1103/PhysRevD.105.024023

- Colleoni et al. (2025a) Colleoni, M., Ramis Vidal, F. A., Johnson-McDaniel, N. K., et al.
2025a, Phys. Rev. D, 111, 064025,
doi: 10.1103/PhysRevD.111.064025

- Colleoni et al. (2025b) Colleoni, M., Vidal, F. A. R., García-Quirós, C., Akçay, S., &
Bera, S. 2025b, Phys. Rev. D, 111, 104019,
doi: 10.1103/PhysRevD.111.104019

- Cornish (2010) Cornish, N. J. 2010. https://arxiv.org/abs/1007.4820

- Cornish (2021) —. 2021, Phys. Rev. D, 104, 104054, doi: 10.1103/PhysRevD.104.104054

- Cornish & Littenberg (2015) Cornish, N. J., & Littenberg, T. B. 2015, Class. Quant. Grav., 32, 135012,
doi: 10.1088/0264-9381/32/13/135012

- Cornish et al. (2021) Cornish, N. J., Littenberg, T. B., Bécsy, B., et al. 2021, Phys. Rev. D,
103, 044006, doi: 10.1103/PhysRevD.103.044006

- Cotesta et al. (2018) Cotesta, R., Buonanno, A., Bohé, A., et al. 2018, Phys. Rev. D, 98,
084028, doi: 10.1103/PhysRevD.98.084028

- Cotesta et al. (2020) Cotesta, R., Marsat, S., & Pürrer, M. 2020, Phys. Rev. D, 101, 124040,
doi: 10.1103/PhysRevD.101.124040

- Creighton (2019) Creighton, J. 2019, Certain Identities in FGMC, Tech. Rep. LIGO-T1700029-v2,
LIGO. https://dcc.ligo.org/T1700029/public

- Cutler & Flanagan (1994) Cutler, C., & Flanagan, E. E. 1994, Phys. Rev. D, 49, 2658,
doi: 10.1103/PhysRevD.49.2658

- Dal Canton & Harry (2017) Dal Canton, T., & Harry, I. W. 2017. https://arxiv.org/abs/1705.01845

- Dal Canton et al. (2015) Dal Canton, T., Lundgren, A. P., & Nielsen, A. B. 2015, Phys. Rev. D, 91,
062010, doi: 10.1103/PhysRevD.91.062010

- Dal Canton et al. (2021) Dal Canton, T., Nitz, A. H., Gadre, B., et al. 2021, Astrophys. J., 923, 254,
doi: 10.3847/1538-4357/ac2f9a

- Dal Canton et al. (2014) Dal Canton, T., et al. 2014, Phys. Rev. D, 90, 082004,
doi: 10.1103/PhysRevD.90.082004

- Damour et al. (2001) Damour, T., Iyer, B. R., & Sathyaprakash, B. S. 2001, Phys. Rev. D, 63,
044023, doi: 10.1103/PhysRevD.63.044023

- Damour & Nagar (2014) Damour, T., & Nagar, A. 2014, Phys. Rev. D, 90, 044018,
doi: 10.1103/PhysRevD.90.044018

- Damour et al. (2012) Damour, T., Nagar, A., & Villain, L. 2012, Phys. Rev. D, 85, 123007,
doi: 10.1103/PhysRevD.85.123007

- Dartez et al. (2025) Dartez, L., et al. 2025, Characterization of systematic error in Advanced
LIGO calibration in the fourth observing run, In preparation

- Davies et al. (2020) Davies, G. S., Dent, T., Tápai, M., et al. 2020, Phys. Rev. D, 102,
022004, doi: 10.1103/PhysRevD.102.022004

- Davies & Harry (2022) Davies, G. S. C., & Harry, I. W. 2022, Class. Quant. Grav., 39, 215012,
doi: 10.1088/1361-6382/ac8862

- Davis et al. (2022) Davis, D., Littenberg, T. B., Romero-Shaw, I. M., et al. 2022, Class. Quant.
Grav., 39, 245013, doi: 10.1088/1361-6382/aca238

- Dent (2023) Dent, T. 2023, Technical note: PyCBC Live p_astro for O4, https://dcc.ligo.org/LIGO-T2300168/public

- Dent (2025) —. 2025, Extending the PyCBC pastro calculation to a global network, Tech.
Rep. LIGO-T2100060-v3, LIGO. https://dcc.ligo.org/T2100060/public

- Devine et al. (2016) Devine, C., Etienne, Z. B., & McWilliams, S. T. 2016, Class. Quant. Grav., 33,
125025, doi: 10.1088/0264-9381/33/12/125025

- Dietrich et al. (2017) Dietrich, T., Bernuzzi, S., & Tichy, W. 2017, Phys. Rev. D, 96, 121501,
doi: 10.1103/PhysRevD.96.121501

- Dietrich et al. (2019a) Dietrich, T., Samajdar, A., Khan, S., et al. 2019a, Phys. Rev.
D, 100, 044003, doi: 10.1103/PhysRevD.100.044003

- Dietrich et al. (2018) Dietrich, T., Radice, D., Bernuzzi, S., et al. 2018, Class. Quant. Grav., 35,
24LT01, doi: 10.1088/1361-6382/aaebc0

- Dietrich et al. (2019b) Dietrich, T., et al. 2019b, Phys. Rev. D, 99, 024029,
doi: 10.1103/PhysRevD.99.024029

- Drago et al. (2020) Drago, M., et al. 2020, doi: 10.1016/j.softx.2021.100678

- Earl & Deem (2005) Earl, D. J., & Deem, M. W. 2005, Physical Chemistry Chemical Physics
(Incorporating Faraday Transactions), 7, 3910, doi: 10.1039/B509983H

- Essick et al. (2020) Essick, R., Godwin, P., Hanna, C., Blackburn, L., & Katsavounidis, E. 2020,
Machine Learning: Science and Technology, 2, 015004,
doi: 10.1088/2632-2153/abab5f

- Essick et al. (2025) Essick, R., et al. 2025. https://arxiv.org/abs/2508.10638

- Estellés et al. (2025) Estellés, H., Buonanno, A., Enficiaud, R., Foo, C., & Pompili, L. 2025. https://arxiv.org/abs/2506.19911

- Estellés et al. (2022a) Estellés, H., Colleoni, M., García-Quirós, C., et al.
2022a, Phys. Rev. D, 105, 084040,
doi: 10.1103/PhysRevD.105.084040

- Estellés et al. (2022b) Estellés, H., Husa, S., Colleoni, M., et al. 2022b, Phys.
Rev. D, 105, 084039, doi: 10.1103/PhysRevD.105.084039

- Estellés et al. (2021) Estellés, H., Ramos-Buades, A., Husa, S., et al. 2021, Phys. Rev. D, 103,
124060, doi: 10.1103/PhysRevD.103.124060

- Ewing et al. (2024) Ewing, B., et al. 2024, Phys. Rev. D, 109, 042008,
doi: 10.1103/PhysRevD.109.042008

- Farr (2014) Farr, W. 2014, Marginalisation of the time and phase parameters in CBC
parameter estimation, Tech. Rep. DCC-T1400460, LIGO. https://dcc.ligo.org/LIGO-T1400460/public

- Farr et al. (2014) Farr, W., Farr, B., & Littenberg, T. 2014, Modelling calibration errors in
CBC waveforms, Tech. Rep. DCC-T1400682, LIGO. https://dcc.ligo.org/LIGO-T1400682/public

- Farr et al. (2015) Farr, W. M., Gair, J. R., Mandel, I., & Cutler, C. 2015, Phys. Rev. D, 91,
023005, doi: 10.1103/PhysRevD.91.023005

- Favata et al. (2022) Favata, M., Kim, C., Arun, K. G., Kim, J., & Lee, H. W. 2022, Phys. Rev. D,
105, 023003, doi: 10.1103/PhysRevD.105.023003

- Finn (1992) Finn, L. S. 1992, Phys. Rev. D, 46, 5236, doi: 10.1103/PhysRevD.46.5236

- Flanagan & Hinderer (2008) Flanagan, E. E., & Hinderer, T. 2008, Phys. Rev. D, 77, 021502,
doi: 10.1103/PhysRevD.77.021502

- Fong (2018) Fong, H. K. Y. 2018, PhD thesis, Toronto U.

- Foucart et al. (2018) Foucart, F., Hinderer, T., & Nissanke, S. 2018, Phys. Rev. D, 98, 081501,
doi: 10.1103/PhysRevD.98.081501

- Foucart et al. (2014) Foucart, F., Deaton, M. B., Duez, M. D., et al. 2014, Phys. Rev. D, 90,
024026, doi: 10.1103/PhysRevD.90.024026

- Gamba et al. (2021) Gamba, R., Bernuzzi, S., & Nagar, A. 2021, Phys. Rev. D, 104, 084058,
doi: 10.1103/PhysRevD.104.084058

- Gamba et al. (2023a) Gamba, R., Breschi, M., Carullo, G., et al. 2023a, Nature
Astron., 7, 11, doi: 10.1038/s41550-022-01813-w

- Gamba et al. (2023b) Gamba, R., et al. 2023b, Analytically improved and
numerical-relativity informed effective-one-body model for coalescing binary
neutron stars. https://arxiv.org/abs/2307.15125

- García-Quirós et al. (2020) García-Quirós, C., Colleoni, M., Husa, S., et al. 2020, Phys. Rev.
D, 102, 064002, doi: 10.1103/PhysRevD.102.064002

- García-Quirós et al. (2021) García-Quirós, C., Husa, S., Mateu-Lucena, M., & Borchers, A. 2021,
Class. Quant. Grav., 38, 015006, doi: 10.1088/1361-6382/abc36e

- Gayathri et al. (2022) Gayathri, V., Healy, J., Lange, J., et al. 2022, Nature Astron., 6, 344,
doi: 10.1038/s41550-021-01568-w

- Gerosa et al. (2023) Gerosa, D., Fumagalli, G., Mould, M., et al. 2023, Phys. Rev. D, 108, 024042,
doi: 10.1103/PhysRevD.108.024042

- Gerosa et al. (2015) Gerosa, D., Kesden, M., Sperhake, U., Berti, E., & O’Shaughnessy, R. 2015,
Phys. Rev. D, 92, 064016, doi: 10.1103/PhysRevD.92.064016

- Ghonge et al. (2020) Ghonge, S., Chatziioannou, K., Clark, J. A., et al. 2020, Phys. Rev. D, 102,
064056, doi: 10.1103/PhysRevD.102.064056

- Ghonge et al. (2024) Ghonge, S., Brandt, J., Sullivan, J. M., et al. 2024, Phys. Rev. D, 110,
122002, doi: 10.1103/PhysRevD.110.122002

- Ghosh et al. (2024) Ghosh, S., Kolitsidou, P., & Hannam, M. 2024, Phys. Rev. D, 109, 024061,
doi: 10.1103/PhysRevD.109.024061

- Glanzer et al. (2023) Glanzer, J., et al. 2023, Class. Quant. Grav., 40, 065004,
doi: 10.1088/1361-6382/acb633

- Godwin (2020) Godwin, P. 2020, PhD thesis, Penn State U.

- Godwin et al. (2020) Godwin, P., et al. 2020. https://arxiv.org/abs/2010.15282

- Goggans & Chi (2004) Goggans, P. M., & Chi, Y. 2004, AIP Conference Proceedings, 707, 59,
doi: 10.1063/1.1751356

- Gonzalez et al. (2023a) Gonzalez, A., Gamba, R., Breschi, M., et al. 2023a, Phys. Rev.
D, 107, 084026, doi: 10.1103/PhysRevD.107.084026

- Gonzalez et al. (2023b) Gonzalez, A., et al. 2023b, Class. Quant. Grav., 40, 085011,
doi: 10.1088/1361-6382/acc231

- Graff et al. (2015) Graff, P. B., Buonanno, A., & Sathyaprakash, B. S. 2015, Phys. Rev. D, 92,
022002, doi: 10.1103/PhysRevD.92.022002

- Guo et al. (2018) Guo, X., Chu, Q., Chung, S. K., et al. 2018, Comput. Phys. Commun., 231, 62,
doi: 10.1016/j.cpc.2018.05.002

- Gupte et al. (2024) Gupte, N., et al. 2024, Evidence for eccentricity in the population of
binary black holes observed by LIGO-Virgo-KAGRA. https://arxiv.org/abs/2404.14286

- Hamilton et al. (2021) Hamilton, E., London, L., Thompson, J. E., et al. 2021, Phys. Rev. D, 104,
124027, doi: 10.1103/PhysRevD.104.124027

- Hanna et al. (2020) Hanna, C., et al. 2020, Phys. Rev. D, 101, 022003,
doi: 10.1103/PhysRevD.101.022003

- Hanna et al. (2022) —. 2022, Phys. Rev. D, 106, 084033, doi: 10.1103/PhysRevD.106.084033

- Hanna et al. (2023) —. 2023, Phys. Rev. D, 108, 042003, doi: 10.1103/PhysRevD.108.042003

- Hannam et al. (2014) Hannam, M., Schmidt, P., Bohé, A., et al. 2014, Phys. Rev. Lett., 113,
151101, doi: 10.1103/PhysRevLett.113.151101

- Harris et al. (2020) Harris, C. R., et al. 2020, Nature, 585, 357,
doi: 10.1038/s41586-020-2649-2

- Harris (1978) Harris, F. 1978, Proceedings of the IEEE, 66, 51,
doi: 10.1109/PROC.1978.10837

- Harry & Hinderer (2018) Harry, I., & Hinderer, T. 2018, Class. Quant. Grav., 35, 145010,
doi: 10.1088/1361-6382/aac7e3

- Harry et al. (2016) Harry, I., Privitera, S., Bohé, A., & Buonanno, A. 2016, Phys. Rev. D, 94,
024012, doi: 10.1103/PhysRevD.94.024012

- Harry et al. (2009) Harry, I. W., Allen, B., & Sathyaprakash, B. S. 2009, Phys. Rev. D, 80,
104014, doi: 10.1103/PhysRevD.80.104014

- Harry & Fairhurst (2011) Harry, I. W., & Fairhurst, S. 2011, Physical Review D, 83,
doi: 10.1103/physrevd.83.084002

- Hastings (1970) Hastings, W. K. 1970, Biometrika, 57, 97, doi: 10.1093/biomet/57.1.97

- Healy & Lousto (2017) Healy, J., & Lousto, C. O. 2017, Phys. Rev. D, 95, 024037,
doi: 10.1103/PhysRevD.95.024037

- Henry (2023) Henry, Q. 2023, Phys. Rev. D, 107, 044057, doi: 10.1103/PhysRevD.107.044057

- Henry et al. (2020) Henry, Q., Faye, G., & Blanchet, L. 2020, Phys. Rev. D, 102, 044033,
doi: 10.1103/PhysRevD.102.044033

- Hinderer (2008) Hinderer, T. 2008, Astrophys. J., 677, 1216, doi: 10.1086/533487

- Hinderer et al. (2016) Hinderer, T., et al. 2016, Phys. Rev. Lett., 116, 181101,
doi: 10.1103/PhysRevLett.116.181101

- Hofmann et al. (2016) Hofmann, F., Barausse, E., & Rezzolla, L. 2016, Astrophys. J. Lett., 825, L19,
doi: 10.3847/2041-8205/825/2/L19

- Hooper et al. (2012) Hooper, S., Chung, S. K., Luan, J., et al. 2012, Phys. Rev. D, 86, 024012,
doi: 10.1103/PhysRevD.86.024012

- Hourihane et al. (2022) Hourihane, S., Chatziioannou, K., Wijngaarden, M., et al. 2022, Phys. Rev. D,
106, 042006, doi: 10.1103/PhysRevD.106.042006

- Hoy & Raymond (2021) Hoy, C., & Raymond, V. 2021, SoftwareX, 15, 100765,
doi: 10.1016/j.softx.2021.100765

- Hunter (2007) Hunter, J. D. 2007, Comput. Sci. Eng., 9, 90, doi: 10.1109/MCSE.2007.55

- Husa et al. (2016) Husa, S., Khan, S., Hannam, M., et al. 2016, Phys. Rev. D, 93, 044006,
doi: 10.1103/PhysRevD.93.044006

- Islam et al. (2023) Islam, T., Field, S. E., & Khanna, G. 2023, Phys. Rev. D, 108, 064048,
doi: 10.1103/PhysRevD.108.064048

- Isoyama et al. (2020) Isoyama, S., Sturani, R., & Nakano, H. 2020,
doi: 10.1007/978-981-15-4702-7_31-1

- Jiménez-Forteza et al. (2017) Jiménez-Forteza, X., Keitel, D., Husa, S., et al. 2017, Phys. Rev. D, 95,
064024, doi: 10.1103/PhysRevD.95.064024

- Johnson-McDaniel et al. (2022a) Johnson-McDaniel, N. K., Ghosh, A., Ghonge, S., et al. 2022a,
Phys. Rev. D, 105, 044020, doi: 10.1103/PhysRevD.105.044020

- Johnson-McDaniel et al. (2016) Johnson-McDaniel, N. K., Gupta, A., Ajith, P., et al. 2016, Determining the
final spin of a binary black hole system including in-plane spins: Method and
checks of accuracy, Tech. Rep. DCC-T1600168, LIGO. https://dcc.ligo.org/LIGO-T1600168/public

- Johnson-McDaniel et al. (2022b) Johnson-McDaniel, N. K., Kulkarni, S., & Gupta, A. 2022b, Phys.
Rev. D, 106, 023001, doi: 10.1103/PhysRevD.106.023001

- Joshi et al. (2023) Joshi, P., Tsukada, L., & Hanna, C. 2023, Phys. Rev. D, 108, 084032,
doi: 10.1103/PhysRevD.108.084032

- Joshi et al. (2025a) Joshi, P., et al. 2025a. https://arxiv.org/abs/2506.06497

- Joshi et al. (2025b) —. 2025b. https://arxiv.org/abs/2505.23959

- Kalogera & Baym (1996) Kalogera, V., & Baym, G. 1996, Astrophys. J. Lett., 470, L61,
doi: 10.1086/310296

- Kapadia et al. (2020) Kapadia, S. J., et al. 2020, Class. Quant. Grav., 37, 045007,
doi: 10.1088/1361-6382/ab5f2d

- Kawaguchi et al. (2015) Kawaguchi, K., Kyutoku, K., Nakano, H., et al. 2015, Phys. Rev. D, 92,
024014, doi: 10.1103/PhysRevD.92.024014

- Keitel et al. (2017) Keitel, D., et al. 2017, Phys. Rev. D, 96, 024006,
doi: 10.1103/PhysRevD.96.024006

- Khalil et al. (2023) Khalil, M., Buonanno, A., Estelles, H., et al. 2023, Phys. Rev. D, 108,
124036, doi: 10.1103/PhysRevD.108.124036

- Khan et al. (2016) Khan, S., Husa, S., Hannam, M., et al. 2016, Phys. Rev. D, 93, 044007,
doi: 10.1103/PhysRevD.93.044007

- Khan et al. (2020) Khan, S., Ohme, F., Chatziioannou, K., & Hannam, M. 2020, Phys. Rev. D, 101,
024056, doi: 10.1103/PhysRevD.101.024056

- Kiuchi et al. (2017) Kiuchi, K., Kawaguchi, K., Kyutoku, K., et al. 2017, Phys. Rev. D, 96,
084060, doi: 10.1103/PhysRevD.96.084060

- Klein et al. (2013) Klein, A., Cornish, N., & Yunes, N. 2013, Phys. Rev. D, 88, 124015,
doi: 10.1103/PhysRevD.88.124015

- Klein et al. (2014) —. 2014, Phys. Rev. D, 90, 124029, doi: 10.1103/PhysRevD.90.124029

- Klimenko (2022) Klimenko, S. 2022. https://arxiv.org/abs/2201.01096

- Klimenko et al. (2005) Klimenko, S., Mohanty, S., Rakhmanov, M., & Mitselmakher, G. 2005, Phys. Rev.
D, 72, 122002, doi: 10.1103/PhysRevD.72.122002

- Klimenko et al. (2008) Klimenko, S., Yakushin, I., Mercer, A., & Mitselmakher, G. 2008, Class. Quant.
Grav., 25, 114029, doi: 10.1088/0264-9381/25/11/114029

- Klimenko et al. (2016) Klimenko, S., et al. 2016, Phys. Rev. D, 93, 042004,
doi: 10.1103/PhysRevD.93.042004

- Kolitsidou et al. (2024) Kolitsidou, P., Thompson, J. E., & Hannam, M. 2024, Impact of anti-symmetric
contributions to signal multipoles in the measurement of black-hole spins. https://arxiv.org/abs/2402.00813

- Kovalam et al. (2022) Kovalam, M., Patwary, M. A. K., Sreekumar, A. K., et al. 2022, Astrophys. J.
Lett., 927, L9, doi: 10.3847/2041-8213/ac5687

- Krishna et al. (2023) Krishna, K., Vijaykumar, A., Ganguly, A., et al. 2023. https://arxiv.org/abs/2312.06009

- Krishnendu & Ohme (2022) Krishnendu, N. V., & Ohme, F. 2022, Phys. Rev. D, 105, 064012,
doi: 10.1103/PhysRevD.105.064012

- Krolak & Schutz (1987) Krolak, A., & Schutz, B. F. 1987, Gen. Rel. Grav., 19, 1163,
doi: 10.1007/BF00759095

- Kumar & Dent (2024) Kumar, P., & Dent, T. 2024, Phys. Rev. D, 110, 043036,
doi: 10.1103/PhysRevD.110.043036

- Kyutoku et al. (2011) Kyutoku, K., Okawa, H., Shibata, M., & Taniguchi, K. 2011, Phys. Rev. D, 84,
064018, doi: 10.1103/PhysRevD.84.064018

- Lackey et al. (2019) Lackey, B. D., Pürrer, M., Taracchini, A., & Marsat, S. 2019, Phys. Rev.
D, 100, 024002, doi: 10.1103/PhysRevD.100.024002

- Lang & Hughes (2006) Lang, R. N., & Hughes, S. A. 2006, Phys. Rev. D, 74, 122001,
doi: 10.1103/PhysRevD.75.089902

- Lange et al. (2017) Lange, J., et al. 2017, Phys. Rev. D, 96, 104041,
doi: 10.1103/PhysRevD.96.104041

- Lenon et al. (2020) Lenon, A. K., Nitz, A. H., & Brown, D. A. 2020, Mon. Not. Roy. Astron. Soc.,
497, 1966, doi: 10.1093/mnras/staa2120

- LIGO Scientific Collaboration et al. (2018) LIGO Scientific Collaboration, Virgo Collaboration, & KAGRA
Collaboration. 2018, LVK Algorithm Library - LALSuite, Free software
(GPL), doi: 10.7935/GT1W-FZ16

- LIGO Scientific Collaboration et al. (2022) LIGO Scientific Collaboration, Virgo Collaboration, & KAGRA
collaboration. 2022, Noise curves used for Simulations in the update of the
Observing Scenarios Paper, Tech. Rep. LIGO-T2000012. https://dcc.ligo.org/LIGO-T2000012/public

- LIGO Scientific Collaboration et al. (2023) LIGO Scientific Collaboration, Virgo Collaboration, & KAGRA
Collaboration. 2023, GRB Coordinates Network, 34065, 1. https://ui.adsabs.harvard.edu/abs/2023GCN.34065....1L

- LIGO Scientific Collaboration et al. (2025) —. 2025, LIGO/Virgo/KAGRA Public Alerts User Guide. https://emfollow.docs.ligo.org/userguide

- Lin (1991) Lin, J. 1991, IEEE Trans. Info. Theor., 37, 145, doi: 10.1109/18.61115

- Littenberg & Cornish (2009) Littenberg, T. B., & Cornish, N. J. 2009, Phys. Rev. D, 80, 063007,
doi: 10.1103/PhysRevD.80.063007

- Littenberg & Cornish (2015) —. 2015, Phys. Rev. D, 91, 084034, doi: 10.1103/PhysRevD.91.084034

- Liu et al. (2012) Liu, Y., Du, Z., Chung, S. K., et al. 2012, Class. Quant. Grav., 29, 235018,
doi: 10.1088/0264-9381/29/23/235018

- London et al. (2018) London, L., Khan, S., Fauchon-Jones, E., et al. 2018, Phys. Rev. Lett., 120,
161102, doi: 10.1103/PhysRevLett.120.161102

- Lower et al. (2018) Lower, M. E., Thrane, E., Lasky, P. D., & Smith, R. 2018, Phys. Rev. D, 98,
083028, doi: 10.1103/PhysRevD.98.083028

- Luan et al. (2012) Luan, J., Hooper, S., Wen, L., & Chen, Y. 2012, Phys. Rev. D, 85, 102002,
doi: 10.1103/PhysRevD.85.102002

- Maggiore (2007) Maggiore, M. 2007, Gravitational Waves. Vol. 1: Theory and Experiments
(Oxford University Press), doi: 10.1093/acprof:oso/9780198570745.001.0001

- Marsat et al. (2013) Marsat, S., Blanchet, L., Bohe, A., & Faye, G. 2013, Gravitational waves from
spinning compact object binaries: New post-Newtonian results. https://arxiv.org/abs/1312.5375

- Martel & Poisson (1999) Martel, K., & Poisson, E. 1999, Phys. Rev. D, 60, 124008,
doi: 10.1103/PhysRevD.60.124008

- Matas et al. (2020) Matas, A., et al. 2020, Phys. Rev. D, 102, 043023,
doi: 10.1103/PhysRevD.102.043023

- Mehta et al. (2025) Mehta, A. K., Wadekar, D., Roulet, J., et al. 2025. https://arxiv.org/abs/2501.17939

- Messick et al. (2017) Messick, C., et al. 2017, Phys. Rev. D, 95, 042001,
doi: 10.1103/PhysRevD.95.042001

- Mihaylov et al. (2023) Mihaylov, D. P., Ossokine, S., Buonanno, A., et al. 2023, pySEOBNR: a
software package for the next generation of effective-one-body multipolar
waveform models. https://arxiv.org/abs/2303.18203

- Mihaylov et al. (2021) Mihaylov, D. P., Ossokine, S., Buonanno, A., & Ghosh, A. 2021, Phys. Rev. D,
104, 124087, doi: 10.1103/PhysRevD.104.124087

- Mishra et al. (2025) Mishra, T., Bhaumik, S., Gayathri, V., et al. 2025, Phys. Rev. D, 111,
023054, doi: 10.1103/PhysRevD.111.023054

- Mishra et al. (2021) Mishra, T., O’Brien, B., Gayathri, V., et al. 2021, Phys. Rev. D, 104,
023014, doi: 10.1103/PhysRevD.104.023014

- Mishra et al. (2022) Mishra, T., et al. 2022, Phys. Rev. D, 105, 083018,
doi: 10.1103/PhysRevD.105.083018

- Moe et al. (2014) Moe, B., Brady, P., Stephens, B., et al. 2014, GraceDB: A Gravitational Wave
Candidate Event Database, Tech. Rep. LIGO-T1400365-v5, LIGO Scientific
Collaboration. https://dcc.ligo.org/LIGO-T1400365/public

- Morisaki (2021) Morisaki, S. 2021, Phys. Rev. D, 104, 044062,
doi: 10.1103/PhysRevD.104.044062

- Morisaki et al. (2023) Morisaki, S., Smith, R., Tsukada, L., et al. 2023, Phys. Rev. D, 108, 123040,
doi: 10.1103/PhysRevD.108.123040

- Morras et al. (2025a) Morras, G., Pratten, G., & Schmidt, P. 2025a, Phys. Rev. D, 111,
084052, doi: 10.1103/PhysRevD.111.084052

- Morras et al. (2025b) —. 2025b. https://arxiv.org/abs/2503.15393

- Mould & Gerosa (2022) Mould, M., & Gerosa, D. 2022, Phys. Rev. D, 105, 024076,
doi: 10.1103/PhysRevD.105.024076

- Mozzon et al. (2020) Mozzon, S., Nuttall, L. K., Lundgren, A., et al. 2020, Class. Quant. Grav.,
37, 215014, doi: 10.1088/1361-6382/abac6c

- Mukherjee et al. (2021) Mukherjee, D., et al. 2021, Phys. Rev. D, 103, 084047,
doi: 10.1103/PhysRevD.103.084047

- Nagar & Rettegno (2019) Nagar, A., & Rettegno, P. 2019, Phys. Rev. D, 99, 021501,
doi: 10.1103/PhysRevD.99.021501

- Nagar & Shah (2016) Nagar, A., & Shah, A. 2016, Phys. Rev. D, 94, 104017,
doi: 10.1103/PhysRevD.94.104017

- Nagar et al. (2018) Nagar, A., et al. 2018, Phys. Rev. D, 98, 104052,
doi: 10.1103/PhysRevD.98.104052

- Necula et al. (2012) Necula, V., Klimenko, S., & Mitselmakher, G. 2012, J. Phys. Conf. Ser., 363,
012032, doi: 10.1088/1742-6596/363/1/012032

- Nitz (2018) Nitz, A. H. 2018, Class. Quant. Grav., 35, 035016,
doi: 10.1088/1361-6382/aaa13d

- Nitz et al. (2019) Nitz, A. H., Capano, C., Nielsen, A. B., et al. 2019, Astrophys. J., 872,
195, doi: 10.3847/1538-4357/ab0108

- Nitz et al. (2018) Nitz, A. H., Dal Canton, T., Davis, D., & Reyes, S. 2018, Phys. Rev. D, 98,
024050, doi: 10.1103/PhysRevD.98.024050

- Nitz et al. (2017) Nitz, A. H., Dent, T., Dal Canton, T., Fairhurst, S., & Brown, D. A. 2017,
Astrophys. J., 849, 118, doi: 10.3847/1538-4357/aa8f50

- Nitz et al. (2020a) Nitz, A. H., Schäfer, M., & Dal Canton, T. 2020a, Astrophys.
J. Lett., 902, L29, doi: 10.3847/2041-8213/abbc10

- Nitz et al. (2020b) Nitz, A. H., Dent, T., Davies, G. S., et al. 2020b, Astrophys.
J., 891, 123, doi: 10.3847/1538-4357/ab733f

- Nuttall (2018) Nuttall, L. K. 2018, Phil. Trans. Roy. Soc. Lond. A, 376, 20170286,
doi: 10.1098/rsta.2017.0286

- O’Shaughnessy et al. (2012) O’Shaughnessy, R., Healy, J., London, L., Meeks, Z., & Shoemaker, D. 2012,
Phys. Rev. D, 85, 084003, doi: 10.1103/PhysRevD.85.084003

- O’Shea & Kumar (2023) O’Shea, E., & Kumar, P. 2023, Phys. Rev. D, 108, 104018,
doi: 10.1103/PhysRevD.108.104018

- Ossokine et al. (2020) Ossokine, S., et al. 2020, Phys. Rev. D, 102, 044055,
doi: 10.1103/PhysRevD.102.044055

- Owen (1996) Owen, B. J. 1996, Phys. Rev. D, 53, 6749, doi: 10.1103/PhysRevD.53.6749

- Pan et al. (2014) Pan, Y., Buonanno, A., Taracchini, A., et al. 2014, Phys. Rev. D, 89, 084006,
doi: 10.1103/PhysRevD.89.084006

- Pankow et al. (2015) Pankow, C., Brady, P., Ochsner, E., & O’Shaughnessy, R. 2015, Phys. Rev. D,
92, 023002, doi: 10.1103/PhysRevD.92.023002

- Pankow et al. (2018) Pankow, C., et al. 2018, Phys. Rev. D, 98, 084016,
doi: 10.1103/PhysRevD.98.084016

- Pannarale et al. (2015) Pannarale, F., Berti, E., Kyutoku, K., Lackey, B. D., & Shibata, M. 2015,
Phys. Rev. D, 92, 084050, doi: 10.1103/PhysRevD.92.084050

- Pannarale et al. (2013) Pannarale, F., Berti, E., Kyutoku, K., & Shibata, M. 2013, Phys. Rev. D, 88,
084011, doi: 10.1103/PhysRevD.88.084011

- Pannarale et al. (2011) Pannarale, F., Rezzolla, L., Ohme, F., & Read, J. S. 2011, Phys. Rev. D, 84,
104017, doi: 10.1103/PhysRevD.84.104017

- Payne et al. (2020) Payne, E., Talbot, C., Lasky, P. D., Thrane, E., & Kissel, J. S. 2020, Phys.
Rev. D, 102, 122004, doi: 10.1103/PhysRevD.102.122004

- Peters (1964) Peters, P. C. 1964, Phys. Rev., 136, B1224, doi: 10.1103/PhysRev.136.B1224

- Peters & Mathews (1963) Peters, P. C., & Mathews, J. 1963, Phys. Rev., 131, 435,
doi: 10.1103/PhysRev.131.435

- Phukon et al. (2025) Phukon, K. S., Schmidt, P., & Pratten, G. 2025, Phys. Rev. D, 111, 043040,
doi: 10.1103/PhysRevD.111.043040

- Planas et al. (2025a) Planas, M. d. L., Husa, S., Ramos-Buades, A., & Valencia, J.
2025a. https://arxiv.org/abs/2506.01760

- Planas et al. (2025b) Planas, M. d. L., Ramos-Buades, A., García-Quirós, C., et al.
2025b, Eccentric or circular? A reanalysis of binary black hole
gravitational wave events for orbital eccentricity signatures. https://arxiv.org/abs/2504.15833

- Poisson (1998) Poisson, E. 1998, Phys. Rev. D, 57, 5287, doi: 10.1103/PhysRevD.57.5287

- Pompili et al. (2023) Pompili, L., et al. 2023, Phys. Rev. D, 108, 124035,
doi: 10.1103/PhysRevD.108.124035

- Powell (2018) Powell, J. 2018, Class. Quant. Grav., 35, 155017,
doi: 10.1088/1361-6382/aacf18

- Pratten et al. (2020a) Pratten, G., Husa, S., Garcia-Quiros, C., et al. 2020a, Phys.
Rev. D, 102, 064001, doi: 10.1103/PhysRevD.102.064001

- Pratten et al. (2020b) Pratten, G., Schmidt, P., Buscicchio, R., & Thomas, L. M. 2020b,
Phys. Rev. Res., 2, 043096, doi: 10.1103/PhysRevResearch.2.043096

- Pratten et al. (2021) Pratten, G., et al. 2021, Phys. Rev. D, 103, 104056,
doi: 10.1103/PhysRevD.103.104056

- Privitera et al. (2014) Privitera, S., Mohapatra, S. R. P., Ajith, P., et al. 2014, Phys. Rev. D, 89,
024003, doi: 10.1103/PhysRevD.89.024003

- Ramos-Buades et al. (2023) Ramos-Buades, A., Buonanno, A., Estellés, H., et al. 2023, Phys. Rev. D,
108, 124037, doi: 10.1103/PhysRevD.108.124037

- Ramos-Buades et al. (2020a) Ramos-Buades, A., Husa, S., Pratten, G., et al. 2020a, Phys.
Rev. D, 101, 083015, doi: 10.1103/PhysRevD.101.083015

- Ramos-Buades et al. (2020b) Ramos-Buades, A., Schmidt, P., Pratten, G., & Husa, S. 2020b,
Phys. Rev. D, 101, 103014, doi: 10.1103/PhysRevD.101.103014

- Ramos-Buades et al. (2020c) Ramos-Buades, A., Tiwari, S., Haney, M., & Husa, S. 2020c, Phys.
Rev. D, 102, 043005, doi: 10.1103/PhysRevD.102.043005

- Ray et al. (2023) Ray, A., et al. 2023. https://arxiv.org/abs/2306.07190

- Rhoades & Ruffini (1974) Rhoades, Jr., C. E., & Ruffini, R. 1974, Phys. Rev. Lett., 32, 324,
doi: 10.1103/PhysRevLett.32.324

- Rodriguez et al. (2016) Rodriguez, C. L., Zevin, M., Pankow, C., Kalogera, V., & Rasio, F. A. 2016,
Astrophys. J. Lett., 832, L2, doi: 10.3847/2041-8205/832/1/L2

- Romero-Shaw et al. (2023) Romero-Shaw, I. M., Gerosa, D., & Loutrel, N. 2023, Mon. Not. Roy. Astron.
Soc., 519, 5352, doi: 10.1093/mnras/stad031

- Romero-Shaw et al. (2020a) Romero-Shaw, I. M., Lasky, P. D., Thrane, E., & Bustillo, J. C.
2020a, Astrophys. J. Lett., 903, L5,
doi: 10.3847/2041-8213/abbe26

- Romero-Shaw et al. (2020b) Romero-Shaw, I. M., et al. 2020b, Mon. Not. Roy. Astron. Soc.,
499, 3295, doi: 10.1093/mnras/staa2850

- Roy et al. (2019) Roy, S., Sengupta, A. S., & Ajith, P. 2019, Phys. Rev. D, 99, 024048,
doi: 10.1103/PhysRevD.99.024048

- Roy et al. (2017) Roy, S., Sengupta, A. S., & Thakor, N. 2017, Phys. Rev. D, 95, 104045,
doi: 10.1103/PhysRevD.95.104045

- Sachdev et al. (2019) Sachdev, S., et al. 2019. https://arxiv.org/abs/1901.08580

- Sakon et al. (2024) Sakon, S., et al. 2024, Phys. Rev. D, 109, 044066,
doi: 10.1103/PhysRevD.109.044066

- Salemi et al. (2019) Salemi, F., Milotti, E., Prodi, G. A., et al. 2019, Phys. Rev. D, 100,
042003, doi: 10.1103/PhysRevD.100.042003

- Salpeter (1955) Salpeter, E. E. 1955, Astrophys. J., 121, 161, doi: 10.1086/145971

- Samajdar & Dietrich (2018) Samajdar, A., & Dietrich, T. 2018, Phys. Rev. D, 98, 124030,
doi: 10.1103/PhysRevD.98.124030

- Samsing & Ramirez-Ruiz (2017) Samsing, J., & Ramirez-Ruiz, E. 2017, Astrophys. J. Lett., 840, L14,
doi: 10.3847/2041-8213/aa6f0b

- Santamaria et al. (2010) Santamaria, L., et al. 2010, Phys. Rev. D, 82, 064016,
doi: 10.1103/PhysRevD.82.064016

- Schmidt et al. (2012) Schmidt, P., Hannam, M., & Husa, S. 2012, Phys. Rev. D, 86, 104063,
doi: 10.1103/PhysRevD.86.104063

- Schmidt et al. (2011) Schmidt, P., Hannam, M., Husa, S., & Ajith, P. 2011, Phys. Rev. D, 84, 024046,
doi: 10.1103/PhysRevD.84.024046

- Schmidt et al. (2015) Schmidt, P., Ohme, F., & Hannam, M. 2015, Phys. Rev. D, 91, 024043,
doi: 10.1103/PhysRevD.91.024043

- Singer & Price (2016) Singer, L. P., & Price, L. R. 2016, Phys. Rev. D, 93, 024013,
doi: 10.1103/PhysRevD.93.024013

- Singer et al. (2016a) Singer, L. P., et al. 2016a, Astrophys. J. Lett., 829, L15,
doi: 10.3847/2041-8205/829/1/L15

- Singer et al. (2016b) —. 2016b, Astrophys. J. Suppl., 226, 10,
doi: 10.3847/0067-0049/226/1/10

- Skilling (2006) Skilling, J. 2006, Bayesian Analysis, 1, 833, doi: 10.1214/06-BA127

- Smith et al. (2016) Smith, R., Field, S. E., Blackburn, K., et al. 2016, Phys. Rev. D, 94,
044031, doi: 10.1103/PhysRevD.94.044031

- Smith et al. (2020) Smith, R. J. E., Ashton, G., Vajpeyi, A., & Talbot, C. 2020, Mon. Not. Roy.
Astron. Soc., 498, 4492, doi: 10.1093/mnras/staa2483

- Soni et al. (2024) Soni, S., Glanzer, J., Effler, A., et al. 2024, Class. Quant. Grav., 41,
135015, doi: 10.1088/1361-6382/ad494a

- Soni et al. (2020) Soni, S., et al. 2020, Class. Quant. Grav., 38, 025016,
doi: 10.1088/1361-6382/abc906

- Soni et al. (2025) —. 2025, Class. Quant. Grav., 42, 085016, doi: 10.1088/1361-6382/adc4b6

- Speagle (2020) Speagle, J. S. 2020, Mon. Not. Roy. Astron. Soc., 493, 3132,
doi: 10.1093/mnras/staa278

- Steinhoff et al. (2016) Steinhoff, J., Hinderer, T., Buonanno, A., & Taracchini, A. 2016, Phys. Rev.
D, 94, 104028, doi: 10.1103/PhysRevD.94.104028

- Steinle & Kesden (2022) Steinle, N., & Kesden, M. 2022, Phys. Rev. D, 106, 063028,
doi: 10.1103/PhysRevD.106.063028

- Stevenson et al. (2017) Stevenson, S., Berry, C. P. L., & Mandel, I. 2017, Mon. Not. Roy. Astron.
Soc., 471, 2801, doi: 10.1093/mnras/stx1764

- Stovall et al. (2018) Stovall, K., et al. 2018, Astrophys. J. Lett., 854, L22,
doi: 10.3847/2041-8213/aaad06

- Sturani (2015) Sturani, R. 2015, Note on the derivation of the angular momentum and spin
precessing equations in SpinTaylor codes, Tech. Rep. DCC-T1500554, LIGO. https://dcc.ligo.org/LIGO-T1500554/public

- Sun et al. (2020) Sun, L., et al. 2020, Class. Quant. Grav., 37, 225008,
doi: 10.1088/1361-6382/abb14e

- Sun et al. (2021) —. 2021. https://arxiv.org/abs/2107.00129

- Talbot & Thrane (2017) Talbot, C., & Thrane, E. 2017, Phys. Rev. D, 96, 023012,
doi: 10.1103/PhysRevD.96.023012

- Talbot et al. (2025) Talbot, C., et al. 2025. https://arxiv.org/abs/2508.11091

- Tantau (2023) Tantau, T. 2023, The TikZ and PGF Packages. https://github.com/pgf-tikz/pgf

- Taracchini et al. (2014a) Taracchini, A., Buonanno, A., Khanna, G., & Hughes, S. A. 2014a,
Phys. Rev. D, 90, 084025, doi: 10.1103/PhysRevD.90.084025

- Taracchini et al. (2014b) Taracchini, A., et al. 2014b, Phys. Rev. D, 89, 061502,
doi: 10.1103/PhysRevD.89.061502

- Thompson et al. (2020) Thompson, J. E., Fauchon-Jones, E., Khan, S., et al. 2020, Phys. Rev. D, 101,
124059, doi: 10.1103/PhysRevD.101.124059

- Thompson et al. (2024) Thompson, J. E., Hamilton, E., London, L., et al. 2024, Phys. Rev. D, 109,
063012, doi: 10.1103/PhysRevD.109.063012

- Thrane & Talbot (2019) Thrane, E., & Talbot, C. 2019, Publ. Astron. Soc. Austral., 36, e010,
doi: 10.1017/pasa.2019.2

- Tiwari et al. (2016) Tiwari, V., Klimenko, S., Necula, V., & Mitselmakher, G. 2016, Class. Quant.
Grav., 33, 01LT01, doi: 10.1088/0264-9381/33/1/01LT01

- Tsukada et al. (2023) Tsukada, L., et al. 2023, Phys. Rev. D, 108, 043004,
doi: 10.1103/PhysRevD.108.043004

- Tucker & Will (2021) Tucker, A., & Will, C. M. 2021, Phys. Rev. D, 104, 104023,
doi: 10.1103/PhysRevD.104.104023

- Usman et al. (2016) Usman, S. A., et al. 2016, Class. Quant. Grav., 33, 215004,
doi: 10.1088/0264-9381/33/21/215004

- van de Meent et al. (2023) van de Meent, M., Buonanno, A., Mihaylov, D. P., et al. 2023, Phys. Rev. D,
108, 124038, doi: 10.1103/PhysRevD.108.124038

- van der Sluys et al. (2008) van der Sluys, M., Raymond, V., Mandel, I., et al. 2008, Class. Quant. Grav.,
25, 184011, doi: 10.1088/0264-9381/25/18/184011

- Varma et al. (2019a) Varma, V., Field, S. E., Scheel, M. A., et al. 2019a, Phys. Rev.
Research., 1, 033015, doi: 10.1103/PhysRevResearch.1.033015

- Varma et al. (2019b) Varma, V., Gerosa, D., Stein, L. C., Hébert, F., & Zhang, H.
2019b, Phys. Rev. Lett., 122, 011101,
doi: 10.1103/PhysRevLett.122.011101

- Varma et al. (2020) Varma, V., Isi, M., & Biscoveanu, S. 2020, Phys. Rev. Lett., 124, 101104,
doi: 10.1103/PhysRevLett.124.101104

- Vecchio (2004) Vecchio, A. 2004, Phys. Rev. D, 70, 042001, doi: 10.1103/PhysRevD.70.042001

- Veitch et al. (2015a) Veitch, J., Pürrer, M., & Mandel, I. 2015a, Phys. Rev. Lett.,
115, 141101, doi: 10.1103/PhysRevLett.115.141101

- Veitch et al. (2015b) Veitch, J., et al. 2015b, Phys. Rev. D, 91, 042003,
doi: 10.1103/PhysRevD.91.042003

- Villa-Ortega et al. (2022) Villa-Ortega, V., Dent, T., & Barroso, A. C. 2022, Mon. Not. Roy. Astron.
Soc., 515, 5718, doi: 10.1093/mnras/stac2120

- Vinciguerra et al. (2017) Vinciguerra, S., Veitch, J., & Mandel, I. 2017, Class. Quant. Grav., 34,
115006, doi: 10.1088/1361-6382/aa6d44

- Vines et al. (2011) Vines, J., Flanagan, E. E., & Hinderer, T. 2011, Phys. Rev. D, 83, 084051,
doi: 10.1103/PhysRevD.83.084051

- Vitale et al. (2014) Vitale, S., Lynch, R., Veitch, J., Raymond, V., & Sturani, R. 2014, Phys. Rev.
Lett., 112, 251101, doi: 10.1103/PhysRevLett.112.251101

- Warburton et al. (2021) Warburton, N., Pound, A., Wardell, B., Miller, J., & Durkan, L. 2021, Phys.
Rev. Lett., 127, 151102, doi: 10.1103/PhysRevLett.127.151102

- Wen (2003) Wen, L. 2003, Astrophys. J., 598, 419, doi: 10.1086/378794

- Wen (2008) —. 2008, International Journal of Modern Physics D, 17, 1095–1104,
doi: 10.1142/s0218271808012723

- Wette (2020) Wette, K. 2020, SoftwareX, 12, 100634, doi: 10.1016/j.softx.2020.100634

- Williams et al. (2023) Williams, D., Veitch, J., Chiofalo, M. L., et al. 2023, J. Open Source
Softw., 8, 4170, doi: 10.21105/joss.04170

- Wysocki et al. (2019) Wysocki, D., O’Shaughnessy, R., Lange, J., & Fang, Y.-L. L. 2019, Phys. Rev.
D, 99, 084026, doi: 10.1103/PhysRevD.99.084026

- Zackay et al. (2018) Zackay, B., Dai, L., & Venumadhav, T. 2018. https://arxiv.org/abs/1806.08792

- Zappa et al. (2019) Zappa, F., Bernuzzi, S., Pannarale, F., Mapelli, M., & Giacobbo, N. 2019,
Phys. Rev. Lett., 123, 041102, doi: 10.1103/PhysRevLett.123.041102

- Zhu et al. (2018) Zhu, X., Thrane, E., Oslowski, S., Levin, Y., & Lasky, P. D. 2018, Phys. Rev.
D, 98, 043002, doi: 10.1103/PhysRevD.98.043002