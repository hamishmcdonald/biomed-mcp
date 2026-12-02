---
title: "Machine Learning-Driven Bioelectronics for Closed-Loop Control of Cells , Advanced Intelligent Systems , 2(12): 2000140"
year: "2020"
doi: "10.1002/aisy.202000140"
source_format: "markdown"
source_path: "levin_archive\papers\2020SelbergMachineLearningDrivenBioelectronicsForClosedLoopContr.md"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---
# Machine Learning-Driven Bioelectronics for Closed-Loop Control of Cells , Advanced Intelligent Systems , 2(12): 2000140

Correspondence ,
Stefan Wiens, Psykologiska institutionen, Stockholms universitet, Frescati Hagväg 9A, 106 91 Stockholm, Sweden.
Email: sws@psychology.su.se

Received 2020 Apr 2; Revised 2020 Jul 26; Accepted 2020 Aug 17; Issue date 2020 Dec.

This is an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License, which permits use, distribution and reproduction in any medium, provided the original work is properly cited.

## Abstract

The auditory pathway consists of multiple recurrent loops of afferent and efferent connections that extend from the cochlea up to the prefrontal cortex. The early‐filter theory proposes that these loops allow top‐down filtering of early and middle latency auditory responses. Furthermore, the adaptive filtering model suggests that the filtering of irrelevant auditory stimuli should start lower in the pathway during more demanding tasks. If so, the 40‐Hz auditory steady‐state responses (ASSRs) to irrelevant sounds should be affected by top‐down crossmodal attention to a visual task, and effects should vary with the load of the visual task. Because few studies have examined this possibility, we conducted two preregistered studies that manipulated visual load (Study 1: N = 43, Study 2: N = 45). Study 1 used two levels (low and high), and Study 2 used four levels (no, low, high, and very high). Subjects were asked to ignore a 500‐Hz task‐irrelevant tone that was amplitude‐modulated to evoke 40‐Hz ASSRs. Results from Bayesian analyses provided moderate to extreme support for no effect of load (or of a task) on ASSRs. Results also supported no interaction with time (i.e., over blocks, over minutes, or with changes in ASSRs that were synchronized with the onset of the visual stimuli). Further, results provided moderate support for no correlation between the effects of load and working memory capacity. Because the present findings support the robustness of ASSRs against manipulations of crossmodal attention, they are not consistent with the adaptive filtering model.

## Short abstract

The adaptive filtering model suggests that the filtering of irrelevant auditory stimuli should start lower in the auditory pathway during more demanding tasks. Two preregistered studies ( N = 43, N = 45) examined the effects of visual perceptual load (from no to very high) on the 40‐Hz auditory steady‐state response (ASSR) to a task‐irrelevant tone. Bayesian analyses provided evidence for no effect of load. This robustness of ASSR against manipulations of crossmodal attention is not consistent with the adaptive filter model.

## 1. INTRODUCTION

Hearing is an early‐warning system that constantly monitors the environment {{cite key="Henneman_1952" text="Henneman, 1952"}}. Unlike vision, hearing is not limited in scope and can detect stimuli from any direction. However, some auditory inputs are task‐irrelevant and potentially distracting. Accordingly, although hearing is useful as a warning system, the ability to dampen the processing of auditory distractors seems highly relevant for daily tasks, such as when one is working in an open‐space office and writing a report while other people are talking on their phones. Therefore, a balance is needed between stimulus‐driven (early‐warning, bottom‐up) and goal‐oriented (top‐down) attention Corbetta, Patel, & {{cite key="Shulman_2008" text="Shulman, 2008"}}.

To investigate this balance, research has used crossmodal attention tasks to study the extent to which goal‐oriented attention to a visual task dampens or filters the processing of task‐irrelevant sounds. According to early‐filter theory, the auditory pathway consists of loops of afferent and efferent connections (corticopetal‐corticofugal loops) that reach all the way down to the cochlea and allow top‐down attentional modulation of very early as well as late auditory responses by the prefrontal cortex {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}} Sarter, Gehring, & {{cite key="Kozak_2006" text="Kozak, 2006"}} and by other, multisensory areas {{cite key="Driver_Noesselt_2008" text="Driver & Noesselt, 2008"}} {{cite key="Macaluso_Driver_2005" text="Macaluso & Driver, 2005"}}. Also, selection is believed to be more efficient when the ignored stimuli are predictable {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}}. Furthermore, according to the adaptive filtering model, the filtering is dynamic; thus, the modulation of the responses in the auditory pathway should occur at earlier stages of processing for difficult tasks than for easy tasks Giard, Fort, Mouchetant‐Rostaing, & {{cite key="Pernier_2000" text="Pernier, 2000"}}. Taken together, these models suggest that effects of crossmodal attention to a visual task on the processing of task‐irrelevant, predictable sounds vary with the visual task demand and can be detected at various stages of auditory processing.

Auditory processing at middle latency can be conveniently studied with auditory steady‐state responses (ASSRs). Typically, ASSRs are recorded with electroencephalography (EEG) and are elicited by trains of clicks or noise bursts Galambos, Makeig, & {{cite key="Talmachoff_1981" text="Talmachoff, 1981"}}, sounds that are modulated in amplitude or frequency Picton, Skinner, Champagne, Kellett, & {{cite key="Maiste_1987" text="Maiste, 1987"}}, or other periodic, rhythmic stimuli for review, see Picton, John, Dimitrijevic, & {{cite key="Purcell_2003" text="Purcell, 2003"}}. Because the stimuli that evoke ASSRs are highly predictable, ASSRs should be sensitive to crossmodal attention effects on auditory processing, as implied by Marsh and Campbell 2016.

Furthermore, because ASSRs do not require subjective responses, they are widely used in audiology to measure the auditory threshold of individuals who cannot provide a subjective response (e.g., preverbal children) {{cite key="Dimitrijevic_et_al__2002" text="Dimitrijevic et al., 2002"}} Kuwada, Batra, & {{cite key="Maher_1986" text="Maher, 1986"}} {{cite key="Lins_et_al__1996" text="Lins et al., 1996"}} {{cite key="Picton_et_al__2003" text="Picton et al., 2003"}}. However, because these individuals can potentially ignore the auditory stimuli and focus their attention elsewhere, it is relevant for this clinical context to investigate the extent to which ASSRs are sensitive to changes in crossmodal attention.

The most popular method to evoke ASSRs is with amplitude‐modulated tones. For example, the amplitude of a 500‐Hz tone can be modulated at 40 Hz with 100% modulation depth; that is, the amplitude of this tone changes from zero to maximum and back to zero 40 times per second (i.e., every 25 ms). According to the superposition hypothesis Bohórquez & Özdamar, 2008 {{cite key="Galambos_et_al__1981" text="Galambos et al., 1981"}}, each tone peak elicits an event‐related potential (ERP) that comprises a series of positive and negative amplitude deflections. As the tone peaks are repeated, the ERPs to these consecutive tone peaks overlap and sum to a periodic, steady‐state brain response. The frequency of this response is equal to the amplitude‐modulation frequency of the stimulus. Thus, for a tone that is amplitude‐modulated at 40 Hz, the steady‐state response occurs at 40 Hz {{cite key="Collura_1995" text="Collura, 1995"}} {{cite key="Gutschalk_et_al__1999" text="Gutschalk et al., 1999"}} {{cite key="Herdman_et_al__2002" text="Herdman et al., 2002"}}.

ASSRs are strongest and most commonly measured at 40 Hz {{cite key="Galambos_et_al__1981" text="Galambos et al., 1981"}} Hari, Hämäläinen, & {{cite key="Joutsiniemi_1989" text="Joutsiniemi, 1989"}} {{cite key="Picton_et_al__1987" text="Picton et al., 1987"}} Roß, Borgmann, Draganova, Roberts, & {{cite key="Pantev_2000" text="Pantev, 2000"}}. Evidence suggests that for 40‐Hz ASSRs, the overlap during superposition includes mainly ERP peaks from wave V, Pa, Na, Pb, and Nb Bohórquez & Özdamar, 2008 {{cite key="Galambos_et_al__1981" text="Galambos et al., 1981"}} but only Pa, Na, Pb, and Nb in {{cite key="Gutschalk_et_al__1999" text="Gutschalk et al., 1999"}}. Because these peaks are separated in time by approximately 25 ms, which is the same interval as that between consecutive cycles in a 40‐Hz stimulus, this overlap explains why 40‐Hz ASSRs are strongest {{cite key="Picton_et_al__2003" text="Picton et al., 2003"}}. Research shows that the wave V is generated in the brainstem, in the vicinity of the lateral lemniscus and inferior colliculus {{cite key="Hall_2007" text="Hall, 2007"}} {{cite key="Liveson_Ma_1999" text="Liveson & Ma, 1999"}} {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}} Møller & {{cite key="Jannetta_1983" text="Jannetta, 1983"}}, and the middle‐latency responses (MLRs: peaks Pa, Na, Pb, and Nb) are generated by the auditory cortex, specifically Heschl's gyrus Godey, Schwartz, de Graaf, Chauvel, & Liégeois‐{{cite key="Chauvel_2001" text="Chauvel, 2001"}} Kuriki, Nogai, & {{cite key="Hirata_1995" text="Hirata, 1995"}}. Consistent with these findings, research shows that 40‐Hz ASSRs have generators in both the brainstem and the auditory cortex, specifically Heschl's gyrus Engelien, Schulz, Ross, Arolt, & {{cite key="Pantev_2000" text="Pantev, 2000"}} {{cite key="Gutschalk_et_al__1999" text="Gutschalk et al., 1999"}} {{cite key="Herdman_et_al__2002" text="Herdman et al., 2002"}} Korczak, Smart, Delgado, Strobel, & {{cite key="Bradford_2012" text="Bradford, 2012"}} Luke, De Vos, & {{cite key="Wouters_2017" text="Wouters, 2017"}} {{cite key="Picton_et_al__2003" text="Picton et al., 2003"}} Plourde, Stapells, & {{cite key="Picton_1991" text="Picton, 1991"}}.

However, brain activity is not linear, and in some studies, the recorded ASSRs did not match the simulated ERP overlap {{cite key="Azzena_et_al__1995" text="Azzena et al., 1995"}} Ross, Herdman, & {{cite key="Pantev_2005" text="Pantev, 2005"}} Zhang, Peng, Zhang, & {{cite key="Hu_2013" text="Hu, 2013"}}. Therefore, there may be an additional mechanism of ASSRs in terms of independent activity of specific neurons responding at preferred modulation rates, thereby inducing entrainment of neuronal rhythm. This additional mechanism is postulated by the oscillatory entrainment hypothesis {{cite key="Azzena_et_al__1995" text="Azzena et al., 1995"}} Pantev, Roberts, Elbert, Roβ, & {{cite key="Wienbruch_1996" text="Wienbruch, 1996"}} {{cite key="Picton_et_al__2003" text="Picton et al., 2003"}} {{cite key="Ross_et_al__2005" text="Ross et al., 2005"}} {{cite key="Zhang_et_al__2013" text="Zhang et al., 2013"}}.

Regarding the effects of crossmodal attention on 40‐Hz ASSRs, most studies have compared ASSRs recorded during a visual task with those recorded during an auditory task e.g., Ross, Picton, Herdman, & {{cite key="Pantev_2004" text="Pantev, 2004"}} Saupe, Widmann, Bendixen, Müller, & Schröger, 2009. However, because modality switching and task switching within a modality seem to operate by separate mechanisms {{cite key="Hunt_Kingstone_2004" text="Hunt & Kingstone, 2004"}} Murray, Santis, Thut, & {{cite key="Wylie_2009" text="Wylie, 2009"}}, it is unresolved whether any differences in the studies' findings reflect switching attention between modalities, between tasks, or both. To study the effects of crossmodal attention while minimizing the effects of modality switching, a preferable approach is to manipulate visual task difficulty or load while simultaneously presenting task‐irrelevant auditory stimuli.

Only a few previous studies have tested the effects of crossmodal attention on 40‐Hz ASSRs by manipulating the difficulty or load of the visual task. These visual tasks had several different load levels: detecting an easy versus difficult target Parks, Hilimire, & {{cite key="Corballis_2011" text="Corballis, 2011"}}, detecting versus discriminating a change in target brightness de Jong, Toffanin, & {{cite key="Harbers_2010" text="Harbers, 2010"}}, reading versus performing a visual search task Griskova‐Bulanova, Ruksenas, Dapsys, Maciulis, & {{cite key="Arnfred_2011" text="Arnfred, 2011"}}, playing an easy versus difficult Tetris game {{cite key="Roth_et_al__2013" text="Roth et al., 2013"}}, flying an airplane in a flight simulator during self‐reported low versus high mental workload Tsuruhara, Arake, Ogawa, Aiba, & {{cite key="Tomitsuka_2015" text="Tomitsuka, 2015"}}, and performing n ‐back tasks with different n to vary the difficulty {{cite key="Yokota_Naruse_2015" text="Yokota & Naruse, 2015"}} Yokota, Tanaka, Miyamoto, & {{cite key="Naruse_2017" text="Naruse, 2017"}}.

It is unclear whether these studies provide evidence for an effect of visual load on 40‐Hz ASSRs. Four studies showed a statistically significant decrease in ASSRs as a result of visual load. Of these studies, three showed smaller ASSR amplitude for high load than for low load {{cite key="Roth_et_al__2013" text="Roth et al., 2013"}} {{cite key="Tsuruhara_et_al__2015" text="Tsuruhara et al., 2015"}} {{cite key="Yokota_Naruse_2015" text="Yokota & Naruse, 2015"}}, and two showed lower phase locking for high than for low load {{cite key="Yokota_et_al__2017" text="Yokota et al., 2017"}} , {{cite key="Yokota_Naruse_2015" text="Yokota & Naruse, 2015"}}. However, in other studies, either the effect was unclear, or there was no apparent statistically significant effect. Specifically, a study by de Jong et al. 2010 showed no effect of load on ASSRs on expected electrodes but claimed (post hoc) a statistically significant effect on ASSR amplitude at unexpected (occipital) electrodes. Two other studies did not report statistically significant differences between the visual conditions Griskova‐{{cite key="Bulanova_et_al__2011" text="Bulanova et al., 2011"}} {{cite key="Parks_et_al__2011" text="Parks et al., 2011"}}. Finally, one study did not analyze the ASSRs, because the authors were interested in different responses Mossbridge, Grabowecky, & {{cite key="Suzuki_2013" text="Suzuki, 2013"}}. Thus, these studies do not seem to provide clear evidence for or against an effect of visual load on ASSRs.

Furthermore, previous studies have several important limitations. First, several studies used visual stimuli that differed physically between the loads Griskova‐{{cite key="Bulanova_et_al__2011" text="Bulanova et al., 2011"}} {{cite key="Roth_et_al__2013" text="Roth et al., 2013"}} {{cite key="Tsuruhara_et_al__2015" text="Tsuruhara et al., 2015"}}. Because visual conditions differed, any differences in ASSRs between loads could have been driven by these physical differences. Second, it is difficult to rule out flexibility in data processing in any of the studies. For example, several studies used a data‐driven method to select the electrodes for analysis Griskova‐{{cite key="Bulanova_et_al__2011" text="Bulanova et al., 2011"}} de {{cite key="Jong_et_al__2010" text="Jong et al., 2010"}} {{cite key="Parks_et_al__2011" text="Parks et al., 2011"}} {{cite key="Roth_et_al__2013" text="Roth et al., 2013"}}. Therefore, it is unclear whether results are biased John, Loewenstein, & {{cite key="Prelec_2012" text="Prelec, 2012"}} {{cite key="Luck_Gaspelin_2017" text="Luck & Gaspelin, 2017"}} Simmons, Nelson, & {{cite key="Simonsohn_2011" text="Simonsohn, 2011"}}. Third, statistically nonsignificant effects cannot be interpreted as direct support for no effect {{cite key="Dienes_2008" text="Dienes, 2008"}} {{cite key="Wiens_Nilsson_2017" text="Wiens & Nilsson, 2017"}}, and statistically significant effects cannot be interpreted as direct support for a theoretical effect {{cite key="Dienes_McLatchie_2018" text="Dienes & McLatchie, 2018"}}.

The main goal of the present research was to examine the effects of load on 40‐Hz ASSRs while avoiding the above‐mentioned limitations. In Study 1, we used a visual task with two levels of load, similar to that used by Parks et al. 2011. Subjects were asked to detect a target in a rapid series of crosses. On each trial, the cross was either upright or upside‐down, and it had one of the five colors. In low load, the target was a cross of a particular color but of either orientation (the two targets were red upright and red inverted crosses). In high load, the target was a combination of color and orientation (the two targets were yellow upright and green inverted crosses). Because high load presumably requires more attentional resources than low load, this task is considered to be a prototypical manipulation of perceptual load {{cite key="Lavie_2005" text="Lavie, 2005"}}. The visual and auditory stimuli in the two load conditions were physically identical and only the instructions differed, to ensure that any differences in the ASSRs were not confounded by physical differences in the load conditions.

In both studies, ASSRs were measured in terms of their mean amplitude and their intertrial phase coherence (ITC). We used both measures for two reasons. First, they reflect independent aspects of the response: Whereas amplitude measures the size of the response across trials, ITC measures the coherence of the phase among trials. It is possible that two conditions could differ in mean amplitude but not in ITC, or vice versa. For example, if high load has lower mean amplitude than low load, this difference could be driven by a lower ITC for high load than low load. Therefore, it is informative to measure both mean amplitude and ITC. Second, previous research has used various measures of amplitude and ITC, and it is unclear whether the choice of a particular measure was data‐driven (and thus potentially biased). Therefore, we preregistered to measure both amplitude and ITC and to capture the signal level (i.e., 40 Hz) relative to the noise level (i.e., neighboring frequencies).

In preview, Bayesian analyses in Study 1 showed no effect of visual load on the ASSRs. As a follow‐up, Study 2 used a similar visual task but included three load levels and a passive viewing condition (as baseline). Subjects were asked to detect target letters in a rapid series of letters that differed in name, color, and capitalization. In no load , there was no target, and subjects passively viewed the letter stream. The low load and high load conditions resembled those in Study 1: In low load , targets were letters of a particular color, regardless of name and capitalization (e.g., red). In high load , targets were letters of a combination of color and name, regardless of capitalization (e.g., yellow K or k , and blue R or r ). In very high load , target letters were a combination of color, name, and capitalization (e.g., green h and purple M ). In the different conditions, the visual stimuli were physically identical but occurred in different proportions (to retain a constant proportion of targets). Thus, any differences in the ASSRs were probably not due to physical differences in the load conditions.

To minimize bias in the results, we preregistered both studies with regard to the analyzed electrodes, the ASSR measurements, and the statistical analyses Nosek, Ebersole, DeHaven, & {{cite key="Mellor_2018" text="Mellor, 2018"}}. Also, we conducted Bayesian hypothesis tests (i.e., Bayesian one‐sample t tests) and computed the Bayes factor ( BF ) to differentiate among results that supported the null hypothesis, supported the alternative hypothesis, or were inconclusive {{cite key="Dienes_2016" text="Dienes, 2016"}}.

In both studies, we recorded discrimination ability and reaction times to targets to assess whether the load manipulations were strong enough. In addition, after finishing data collection for Study 1, we realized that we could conduct an exploratory analysis of the visual P3. The visual P3 was used as an additional measure of load manipulation to index increased attention to the visual targets versus nontargets {{cite key="Polich_2007" text="Polich, 2007"}}. The visual P3 to targets versus nontargets should be smaller during high load than during low load because of reduced certainty about the target or increased allocation of cognitive resources to the task Gomarus, Althaus, Wijers, & {{cite key="Minderaa_2006" text="Minderaa, 2006"}} Hagen, Gatherwright, Lopez, & {{cite key="Polich_2006" text="Polich, 2006"}} {{cite key="Kok_2001" text="Kok, 2001"}} Watter, Geffen, & {{cite key="Geffen_2001" text="Geffen, 2001"}}. Because results for the visual P3 for Study 1 were promising, we preregistered the analyses of the visual P3 for Study 2. As an additional manipulation check for load, Study 2 recorded subjective ratings of workload in terms of mental demand, physical demand, temporal demand, performance, effort, and frustration {{cite key="Hart_Staveland_1988" text="Hart & Staveland, 1988"}}.

A final goal of the present research was to investigate the relationship between working memory capacity (WMC) and the effect of visual load on ASSRs. No previous study has addressed this specific question, even though the new early‐filter model predicts a relationship {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}}. According to the model, the top‐down ability to control the early stages of auditory processing should be better in individuals with high WMC than in those with low WMC because high WMC is associated with greater attentional control. In support, a crossmodal study of auditory brainstem responses (ABRs) to task‐irrelevant auditory stimuli found that relative to individuals with low WMC, individuals with high WMC had smaller ABRs during high load than during low load in a visual n‐back task Sörqvist, Stenfelt, & Rönnberg, 2012. Specifically, WMC was correlated with a greater decrease of the ABR from low to high load. Notably, during low load, the ABRs did not differ between individuals with high and low WMC.

However, results from a behavioral study suggest that WMC effects may not be straightforward Halin, Marsh, & Sörqvist, 2015. In that study, subjects were administered a surprise memory test about the content of the background speech (auditory distractors) that they had been asked to ignore during a previous visual n‐back task at low and high load. Individuals with high WMC had low performance on the incidental memory test after both low and high load, whereas individuals with low WMC showed a decrease from low to high load. After low load, incidental memory performance was worse in individuals with high than with low WMC. These results suggest that whereas individuals with low WMC can effectively ignore task‐irrelevant sounds during high load only, individuals with high WMC may be able to ignore these sounds during both high and low load.

These two studies differed with regard to the directionality of the correlation between WMC and the effect of load (low vs. high) on the distractors. In one study Sörqvist et al., 2012, high WMC was associated with a larger decrease in distractor processing from low to high load, whereas in the other study {{cite key="Halin_et_al__2015" text="Halin et al., 2015"}}, high WMC was associated with a smaller decrease in distractor processing from low to high load. Because of these inconsistencies, we did not predict a specific direction of the correlation between WMC and the effect of visual load on ASSRs.

To summarize, we examined the effects of visual load on 40‐Hz ASSRs. Study 1 involved a prototypical visual load task with two levels of perceptual load. Study 2 involved a similar visual load task but with three levels of load and a passive viewing condition. As manipulation checks, we recorded task performance in the form of signal detection index d′ and reaction time to targets (Studies 1 and 2), the visual P3 to targets versus nontargets (Studies 1 and 2), and subjective ratings of workload (Study 2). We also measured WMC to investigate the relationship between the effects of load on 40‐Hz ASSRs and WMC.

## 2. STUDY 1

### 2.1. Method

All Supporting Information is available at a university depository {{cite key="Wiens_Szychowska_2020" text="Wiens & Szychowska, 2020"}}. This material includes raw data, scripts, and results of main and supplementary analyses.

Method and analyses were preregistered before any data were collected ( {{cite key="10.17605/OSF.IO/UYJVA" doi="10.17605/OSF.IO/UYJVA" text="10.17605/OSF.IO/UYJVA"}} ). Deviations from the preregistration are noted below. Analyses that were not mentioned in the preregistration are labeled as exploratory. Data were processed and analyzed with the MNE‐Python package {{cite key="Gramfort_et_al__2013" text="Gramfort et al., 2013"}} in Python Van {{cite key="Rossum_Drake_2009" text="Rossum & Drake, 2009"}} and R R Core {{cite key="Team_2020" text="Team, 2020"}} in RStudio RStudio {{cite key="Team_2019" text="Team, 2019"}}.

Forty‐four subjects were recruited from local universities and through online billboards in Stockholm, Sweden. One subject had to be excluded because of electrode failure. The final sample consisted of 43 subjects (age M = 25.65, SD = 4.37, 39 right‐handed, 23 male). Subjects were compensated with a cinema ticket, a 100‐SEK gift voucher, or course credits. Before the experiment, subjects provided written consent in accordance with the Declaration of Helsinki. The study was conducted in accordance with the principles of the regional ethics board. Subjects were recruited if they reported that they were between 18 and 40 years old, had no history of neurological or psychological illness, and had a normal or corrected‐to‐normal vision and normal hearing. To ensure normal hearing (≤20 dB HL), hearing was tested directly at the beginning of the experiment with pure tone audiometry at 500 Hz (the relevant frequency for the study), 750 Hz, and 1,000 Hz. Although we preregistered that data collection would finish by the end of May 2018, we continued collecting data after that date because the BF indicated inconclusive results ( BF < 3). We analyzed the data after testing several new subjects, and we continued testing until we reached BF > 3.

During the preprocessing of the EEG data, five subjects retained less than 70% of the trials in at least one block after artifact rejection. In line with our preregistered criteria, these subjects were initially excluded; after exclusion, the sample consisted of 38 subjects (age M = 25.76, SD = 4.02, 34 right‐handed, 20 male). However, because results were comparable for the sample before and after exclusion (see Supporting Information), we decided to report only the results for the larger sample ( N = 43).

### 2.2. Auditory stimuli

The auditory stimulus was an amplitude‐modulated tone with a carrier frequency ( f c ) of 500 Hz, a modulation frequency ( f m ) of 40.96 Hz, and a modulation depth of 100%. This particular modulation frequency was chosen because it was the closest frequency to the target frequency of 40 Hz that our EEG equipment could resolve (at a sampling frequency of 1,024 Hz, 1,024/40.96 = 25 cycles). To minimize the response to the carrier frequency, the carrier frequency started with either the condensation or the rarefaction phase. For each subject, the phase was assigned randomly for the first block and then alternated every two blocks (so that in a set of low and high load, phase was identical). Tones were presented binaurally at 60 dB SL through in‐ear tubephones (ER2; Etymotic Research Inc., IL; www.etymotic.com ).

### 2.3. Procedure

#### 2.3.1. Visual detection task

Figure 1 illustrates the visual detection task that was modeled after the task in Parks et al. 2011. On each 500‐ms trial, a cross was shown in the center of the screen for 100 ms. Crosses varied in color (red, blue, yellow, green, and violet) and orientation (upright and inverted). The size of the crosses was 3.2° × 3.2° (in visual degrees). In low load , subjects responded to any red cross (upright or inverted). In high load , subjects responded to upright yellow and inverted green crosses (i.e., conjunction search). Subjects were instructed to press the spacebar on a keyboard as quickly as possible when they detected a target.

##### FIGURE 1.

Schematic depiction of the visual task in Study 1. Low and high load involved identical visual stimuli and differed only in which stimuli were designated as the target stimuli (see labels above the visual stimuli). The amplitude‐modulated tone started 200 ms before block onset

Subjects performed eight blocks of the task. Visual load (low or high) alternated over blocks. The initial load level was determined randomly for each subject. Each block consisted of 360 trials and lasted slightly longer than 3 min (360 × 0.5 s = 3 min 3.5 s). The target was presented in 20% of the 360 trials (i.e., 72 targets and 288 nontargets). All combinations of color and orientation were presented equally often and in pseudo‐random order over trials. Each target trial was separated from the next by two to six nontarget trials. At the beginning of each block, seven additional nontarget trials were included so as to avoid presenting a target early on in the block. The amplitude‐modulated tone started 200 ms before each block and was played continuously until the end of the block. Subjects were instructed to ignore the tone while responding to the target crosses.

#### 2.3.2. Working memory capacity task

After the visual task, subjects completed a working memory capacity test OSPAN, {{cite key="Conway_et_al__2005" text="Conway et al., 2005"}} by Py‐Span‐task software von der {{cite key="Malsburg_2015" text="Malsburg, 2015"}}. The task was to remember the sequences of letters. After each letter was displayed for 1 s, a mathematical expression—for example, (8 − 2) × 4 = 28—was shown (as a distractor), and subjects had to read it out loud and judge its correctness. The expression was presented until subjects responded on a keyboard by pressing the letter c for correct or i for incorrect, or until time ran out (the time limit was adjusted for each subject during a practice session). After each letter sequence, subjects were instructed to type in the letters in their correct order on a keyboard. Sequence length varied between two and six letters, and each sequence length was presented three times. Over trials, the order of the sequence lengths was randomized. For each sequence, the proportion of correctly recalled letters in the correct positions was computed. The partial credit unit (PCU) score was calculated as the mean proportion across all sequences.

### 2.4. EEG recording

The EEG data were recorded from six electrodes at standard 10/20 positions (Fpz, Fz, FCz, Cz, P9, and P10) and from two additional electrodes (at the tip of the nose and on the cheek) with an ActiveTwo BioSemi system (BioSemi, Amsterdam, Netherlands). Fpz, Fz, FCz, Cz, P9, and P10 were recorded with pin electrodes in a 64‐electrode EEG cap. Data from the tip of the nose and the cheek were recorded with flat electrodes attached with adhesive disks. Because the left and right mastoids (M1 and M2) were not available in the EEG cap, we used the nearby positions P9 and P10 for convenience. Two additional, system‐specific positions were recorded with pin electrodes in the EEG cap ( https://www.biosemi.com/faq/cms&drl.htm ). Data were sampled at 1,024 Hz and filtered with a software high‐pass filter at 0.1 Hz (Butterworth 4th degree two‐pass filter) and a hardware low‐pass filter at 208 Hz.

### 2.5. EEG analysis

#### 2.5.1. Preprocessing

For each block, the first 3 min of auditory stimulation were divided into 115 epochs with a duration of 1.5625 s (the first epoch started with tone onset). At this epoch length, one cycle of the frequency of interest (40.96 Hz) could occur exactly 64 times (1/40.96 × 64 = 1.5625). Also, this epoch length allows satisfactory frequency resolution when the signal is transformed into the frequency spectrum (Δ f = 0.64 Hz). Tone onset was identified with a Cedrus StimTracker (Cedrus Corporation, San Pedro, CA, United States). Fpz, Fz, FCz, Cz, and the mastoids (M1 and M2) were re‐referenced to the tip of the nose, and Fpz was also re‐referenced to the cheek electrode to detect vertical and horizontal eye movements.

For each subject, amplitude ranges (i.e., max minus min) within individual epochs were extracted, and the distribution of these ranges was visually inspected to exclude apparent extreme values. Cutoffs were adjusted individually to retain as many trials as possible while reducing the potential effects of extreme values. Because epochs were long (1.56 s) and consecutive epochs in a block covered 3 min of continuous data, eye blinks were inevitable and were not necessarily regarded as extreme values, unless a subject had only a few of them. Notably, because the frequency of interest (40.96 Hz) is much higher than that of eye blinks (<3 Hz), ASSRs should be unaffected by eye blinks. Artifact rejection was unbiased because it was blind to the load level of individual epochs {{cite key="Keil_et_al__2014" text="Keil et al., 2014"}}. After artifact rejection, five subjects had fewer than 70% of epochs left in at least one of the eight blocks. Because 70% was the permitted minimum according to our preregistration, these subjects were excluded from the preregistered analyses. However, they were included in the analyses reported below because their data had no effect on the overall results.

#### 2.5.2. ASSR

For each subject, a mean waveform was computed across all epochs, separately for each of the eight blocks, and each preregistered electrode (Fz and FCz). For the larger sample ( N = 43) with a lenient artifact rejection, the minimum number of epochs for any block was 104 (i.e., 90.4% of 115 epochs). Each of these 16 mean waveforms was converted into amplitude spectra with a fast Fourier transform. Originally, we preregistered to compute the signal‐to‐noise ratio (SNR) of amplitudes to obtain a single measure that would capture the strength of the signal relative to the noise. However, during data analysis, we realized that amplitude SNR was not the best measure of the difference between signal and noise (as explained in the Supporting Information). To obtain a single measure of the difference between signal and noise, we computed the amplitude difference of signal minus noise (SmN), defined as the amplitude at 40.96 Hz minus the mean amplitude across the neighboring 20 frequencies (ten on each side but omitting two immediate neighbors).

The phase was derived from complex components of the Fourier transform applied to each individual epoch in each condition. The ITC represents the phase coherence among the individual epochs in each condition and can range between 0 (no coherence) and 1 (perfect coherence). For consistency, we report ITC SmN (rather than the ITC). Note that the results for other measures (S, N, and SNR) are available as Supporting Information. For simplicity, we use the terms amplitude and ITC below to refer to the SmN measures of ASSRs.

#### 2.5.3. Visual P3

Even though we did not preregister to measure the visual P3, we decided to explore it in Study 1 as a manipulation check for the effect of visual load. We computed ERPs for targets and for nontargets, separately for each load condition. The mean number of epochs was at least 64.9 (90.1% of 72) for targets and 255.1 (88.6% of 288) for nontargets in any condition and block. Epochs were extracted from 100 ms before letter onset to 500 ms after letter onset. Each epoch was baseline‐corrected by subtracting the mean amplitude of the 100‐ms interval before letter onset. The data were re‐referenced to the tip of the nose. Fpz was also referenced to the cheek to detect vertical and horizontal eye movements. For each subject, the distribution of epochs in terms of their amplitude ranges (i.e., max minus min within each epoch) was visually inspected, and outlying epochs were removed. Cutoffs were adjusted individually to retain as many trials as possible while reducing the potential effects of outliers. Inspection was blind to the load and target condition of individual trials. The data were low‐pass filtered at 30 Hz for plotting purposes but not for the analyses. To capture the visual P3, mean amplitudes were extracted between 300 and 400 ms across electrode Cz after the onset of the letters. The visual P3 was the difference between targets and nontargets.

### 2.6. Statistical analysis

To evaluate the evidence for or against the alternative hypothesis, we computed the BF from Bayesian one‐sample t tests of difference scores. Unlike ANOVAs, t tests can be used to address specific, informative questions with contrast analyses {{cite key="Wiens_Nilsson_2017" text="Wiens & Nilsson, 2017"}}. In contrast to null hypothesis significance testing, Bayesian hypothesis testing allows one to distinguish among results that support the alternative hypothesis, support the null hypothesis, or are inconclusive {{cite key="Dienes_2008" text="Dienes, 2008"}} , 2016 Wagenmakers, Love, et al., 2018 Wagenmakers, Marsman, et al., 2018 {{cite key="Wiens_Nilsson_2017" text="Wiens & Nilsson, 2017"}}. The BF compares the likelihood of the data given an alternative hypothesis with the likelihood of the data given the null hypothesis. For example, a BF 01 = 3 indicates that the data are three times more likely under the null hypothesis than under the alternative hypothesis. In contrast, a BF 10 = 3 indicates that the data are three times more likely under the alternative hypothesis than the null hypothesis. Although the BF is a continuous measure, we adopted an interpretation scheme in which 3 < BF < 10 is considered moderate evidence, 10 < BF < 30 is considered strong evidence, 30 < BF < 100 is considered very strong evidence, and 100 < BF is considered extreme evidence Wagenmakers, Love, et al., 2018.

We hypothesized that for ASSRs, amplitude and ITC would be smaller during high visual load than during low visual load. Difference scores for amplitude and ITC were obtained by subtracting the values in the high load condition from the values in the low load condition (i.e., low minus high). We modeled the alternative hypothesis (prior) as a uniform distribution from −1 to +1. To capture the possible lower and upper limits of a load effect, we used a wide, two‐tailed alternative hypothesis, as recommended {{cite key="Dienes_2014" text="Dienes, 2014"}}. The null hypothesis was that there would be no differences between the loads. We computed the BF with Aladins R scripts {{cite key="Wiens_2017" text="Wiens, 2017"}}. We also hypothesized that the difference scores (low minus high load) would be correlated with WMC scores (but we did not preregister a particular prior). For all mean differences and correlations, we computed 95% confidence intervals to facilitate an estimation approach {{cite key="Wiens_Nilsson_2017" text="Wiens & Nilsson, 2017"}}.

Three exploratory analyses addressed whether the effect of the load varied over time. First, a repeated‐measures ANOVA of load (low vs. high) by block (4 levels) examined whether the load effect varied over blocks (in general or with a linear trend). Second, a repeated‐measures ANOVA of load by minute (1 to 3) examined whether the load effect varied over the 3 min within a block (in general or with a linear trend).

Third, a time‐frequency analysis examined whether the 40‐Hz signal changed periodically with the onset of the visual stimuli, which were shown every 500 ms (i.e., at 2 Hz). If the onsets of the visual stimuli affect the 40‐Hz ASSRs, then the 40‐Hz signal should change at 2 Hz. To detect this change at 2 Hz, epoch length was 10 s (i.e., each epoch contained 20 visual onsets). SmN was defined as the difference between the 2‐Hz signal and the noise, which was defined by surrounding frequencies (10 on each side of 2 Hz, excluding the two nearest neighbors).

A potential concern in this analysis is that the 40‐Hz ASSRs might be confounded by indirect visual effects on the same electrodes as used for ASSRs. That is, the electrodes that were used to record ASSRs might pick up unrelated ERP activity from visual onsets (similarly as for eye blinks). However, because ASSRs are recorded at 40 Hz whereas visual events occur at 2 Hz, an analysis of only the 40‐Hz response should already remove confounding effects of the visual events at 2 Hz (because the frequency is much lower, as for eye blinks). Accordingly, any 2‐Hz activity within the 40‐Hz ASSRs suggests that ASSRs are affected by the visual onsets.

In these exploratory analyses of time, the results of the repeated‐measures ANOVAs are reported from a null hypothesis significance perspective (i.e., p values) and from a Bayesian perspective (i.e., BF with a Cauchy prior, r = .5).

## 3. RESULTS

Table 1 shows the means and 95% confidence intervals of the behavioral and electrophysiological variables for low and high load and for the difference of low minus high load.

Means and 95% confidence intervals for all relevant behavioral and physiological variables, separately for low load, high load, and their difference (low minus high load) in Study 1 ( N = 43)

Abbreviations: Amp, amplitude; ITC, intertrial phase coherence; pcu, partial‐credit unit score of working memory capacity; RT, reaction time; SmN, signal minus noise.

### 3.1. Manipulation check of load

#### 3.1.1. Behavioral results

Table 1 shows the mean reaction time to targets and the mean signal‐detection index d′ , which measures detection ability on the basis of hits and false alarms. Although the definition of hits was not preregistered, they were defined as responses made between 200 and 1,000 ms after visual target onset, whereas false alarms were defined as responses made at other times. Subjects performed better ( d′ M diff = 1.72, 95% CI [1.54, 1.89]) and were faster (RT M diff = 127 ms, 95% CI [116, 139]) during low load than high load. These results confirmed that low load was easier than high load.

#### 3.1.2. Visual P3

Figure 2 shows the grand mean ERPs for visual targets and nontargets, separately for low and high load. Results showed that the visual P3 (i.e., targets minus nontargets) was larger in low than in high load ( M diff = 6.02 µV, 95% CI [4.83, 7.21]). This result suggests that low load was easier than high load.

##### FIGURE 2.

Grand mean ERPs at Cz to targets and nontargets for low and high load in Study 1 ( N = 43). The visual P3 was extracted from the interval between 300 and 400 ms after stimulus onset. In the figure, the data were low‐pass filtered at 30 Hz

### 3.2. Amplitude

Figure 3 shows the mean ERPs (top panel) and mean amplitude spectra (bottom panel) averaged across electrodes (Fz and FCz) for both low and high load. As shown in Table 1 , the amplitude of the frequency of interest (40.96 Hz) was larger than the amplitudes of the neighboring frequencies; thus, the SmN was relatively large (≈ 0.19 µV). In both conditions, the signal amplitude was large (≈ 0.24 µV) whereas the noise amplitude was very low (≈ 0.05 µV). Critically, the amplitude SmN did not differ between the load levels (SmN difference = 0.006 µV, 95% CI [−0.004, 0.017]). In support, the BF provided very strong evidence for the null hypothesis ( BF 01 = 72.4) when the alternative hypothesis was modeled as a uniform distribution from −1 to +1, as preregistered. Although this alternative hypothesis states that load effects could be in either direction, another reasonable alternative hypothesis is that the amplitude SmN should be smaller in high load than in low load. This one‐tailed hypothesis (between 0 and +1) provided very strong evidence for the null ( BF 01 = 40.1).

#### FIGURE 3.

Grand mean ERPs (top) and mean amplitude spectra (bottom) averaged across all blocks and electrodes (Fz, FCz) for low and high load in Study 1 ( N = 43)

### 3.3. Intertrial phase coherence

As shown in Table 1 , ITC at the frequency of interest (40.96 Hz) was larger than ITC at the neighboring frequencies; thus, the SmN was relatively large (≈ 0.30). In both conditions, the signal was large (≈ 0.38) whereas the noise was very low (≈ 0.08). Critically, the ITC SmN did not differ between the load levels (SmN difference = 0.019, 95% CI [0, 0.038]. In support, the BF provided strong evidence for the null hypothesis ( BF 01 = 12.1) with the alternative hypothesis modeled as a uniform distribution from −1 to +1, as preregistered. Even when the alternative hypothesis was one‐tailed (between 0 and 1), results provided moderate support for the null hypothesis ( BF 01 = 6.2).

### 3.4. Working memory capacity

Working memory capacity did not correlate with the effect of load on the amplitude ( r = .008, 95% CI [−0.284, 0.291], BF 01 = 5.3) or with the effect of load on the ITC ( r = −.020, 95% CI [−0.313, 0.272], BF 01 = 5.2). In these analyses, the BF and the credible intervals were calculated with the alternative hypothesis modeled as a flat prior ( β = 1).

### 3.5. Effect of time

In a recent study {{cite key="Yokota_et_al__2017" text="Yokota et al., 2017"}}, the load effect on ITC varied with time on task: The ITC was higher during low load than during high load only in the first half of the experiment. To determine whether the load effect varied over time, we conducted exploratory ANOVAs of load (2 levels: low vs. high) by block (4 levels), as shown in the Supporting Information. In these 2 × 4 ANOVAs, the overall interaction (with 3 df s) of load by block and the contrast interaction (with 1 df ) of load by the linear trend of the block were not significant for either amplitude or ITC (all p > .68). Exploratory Bayesian ANOVAs (with a Cauchy prior, r = .5) suggested strong evidence that a model with only the main effects (i.e., load and block) explained the data better than a model that also included the interaction, both for amplitude and for ITC (both BF 01 > 21). Additionally, to test whether the load effect varied within a block of 3 min, we divided each block into three miniblocks of 1 min each, averaged each minute across the four blocks of load, and conducted exploratory 2 × 3 ANOVAs of load (low vs. high) by minute (1st, 2nd, 3rd). The overall interaction (with 2 df s) of load by minute and the contrast interaction (with 1 df ) of load by the linear trend of minute were not significant for either amplitude or ITC (all p > .33). In support, Bayesian analyses suggested strong evidence for a model without the interaction (both BF 01 > 10). Last, the time‐frequency analysis for a 2‐Hz signal within the 40‐Hz ASSRs provided moderate evidence for no effect of load ( p = .626, BF 01 = 4.1).

## 4. STUDY 2

Study 2 was a follow‐up to Study 1. Because the method and analyses were identical to those of Study 1 in many aspects, only deviations are listed below.

### 4.1. Method

All Supporting Information is available at a university depository {{cite key="Wiens_Szychowska_2020" text="Wiens & Szychowska, 2020"}}. This material includes raw data, scripts, and results of main and supplementary analyses.

The method and analyses were preregistered before any data were collected ( {{cite key="10.17605/OSF.IO/JVMFD" doi="10.17605/OSF.IO/JVMFD" text="10.17605/OSF.IO/JVMFD"}} ). Forty‐seven subjects were recruited from local universities and through online billboards in Stockholm, Sweden. Two subjects had to be excluded because of the failure of the StimTracker. The complete sample for analyses of ASSRs consisted of 45 subjects (age M = 27.2, SD = 4.77, 42 right‐handed, 21 male). Because the results for ASSRs in Study 1 suggested that an exclusion criterion of less than 70% of epochs for any block was too strict, this exclusion criterion was not used in Study 2. Thus, all subjects were retained for analyses of ASSRs.

Because of photodiode failure, the onset of the visual stimuli could not be identified for three subjects. Therefore, the results for the visual P3 and for the visual onsets (at 2‐Hz) on ASSRs are based on only 42 subjects. Although we preregistered that subjects would perform a working memory test at the end of the whole experiment, the first three subjects reported feeling tired after the visual task. Thus, after the third subject, the working memory task was administered before the visual task. The first three subjects were excluded from the analyses involving WMC. Two more subjects were excluded because of a program failure. Thus, the results for WMC are based only on 40 subjects. Although we preregistered that data collection would finish by the end of June 2019, we continued collecting data after that date until we reached BF > 3.

### 4.2. Procedure

Subjects performed a visual search task on a sequence of letters of varying color, name, and capitalization while ignoring a tone played continuously in the background. After each block, subjects rated the subjective workload of the task. Before the experiment, subjects performed a WMC test.

#### 4.2.1. Visual detection task

The visual stimuli were letters that differed in name (K, R, M, or H), color (red, blue, green, yellow, or violet), and capitalization (uppercase or lowercase). Each block had one of the four conditions: no load, low load, high load, and very high load. Figure 4 illustrates the low load, high load, and very high load conditions in the visual search task. In no load , there was no target, and subjects passively viewed the letters presented on the screen. In low load , targets were letters of a particular color regardless of name and capitalization. In high load , targets were particular name‐color combinations regardless of capitalization; for example, yellow K or k, and blue H or h. Thus, low load and high load resembled the conditions in Study 1. In very high load , targets were combinations of name, color, and capitalization; for example, green h and violet M. Subjects were instructed to ignore the task‐irrelevant background tone and to perform the visual task; that is, either to respond to target letters as quickly and accurately as possible (in the three load conditions) or to view the letters passively (in the no load condition). Note that the condition labels used here for high and very high load differ from those in the preregistration: The label high corresponds to the label medium in the preregistration, and the label very high corresponds to the label high in the preregistration. The labels were changed to keep the labeling consistent between the studies.

##### FIGURE 4.

Schematic depiction of the visual task in Study 2. Low, high, and very high load involved similar visual stimuli but differed in which stimuli were designated as the target stimuli (see labels above the visual stimuli). The amplitude‐modulated tone started 200 ms before block onset

Subjects performed 16 blocks of the task. Each condition was administered four times. For each subject, the order was randomly determined within a set of four conditions. For each subject, targets in the different conditions were chosen pseudo‐randomly to avoid conflicts. For example, if red was the target in low load, no other condition for that subject had a red target. Also, if for one subject, yellow letters were assigned as targets in low load, then for another subject, blue letters were assigned as targets in low load. In the different conditions, the visual stimuli were physically identical but occurred in different proportions (to retain a constant proportion of targets). Thus, any differences in the ASSRs are unlikely to be due to physical differences in the load conditions. The targets and nontargets were drawn randomly without replacement from target and nontarget pools, separately for each subject and condition.

#### 4.2.2. Self‐reported workload

After each block, subjects rated the experienced workload during the block by responding to the NASA‐Task Load Index (NASA‐TLX) {{cite key="Hart_Staveland_1988" text="Hart & Staveland, 1988"}}. Participants rated mental demand, physical demand, temporal demand, performance, effort, and frustration. The NASA‐TLX's original rating scale was replaced with the Borg CR100 scale {{cite key="Borg_Borg_2002" text="Borg & Borg, 2002"}}. One advantage of the Borg CR100 scale is that it uses explicit verbal anchors. For example, 100 is represented by maximal , and 50 is represented by strong and heavy . Another advantage is that the scale allows subjects to use values above 100, which avoids ceiling effects.

### 4.3. EEG

The EEG data were recorded as in Study 1 except that we recorded CPz and Pz (instead of P9 and P10, to improve measurement of the visual P3). Electrodes CPz and Pz were re‐referenced to the tip of the nose. All subjects were retained because we did not use the same strict exclusion criterion (of at least 70% epochs in each block) used in Study 1. For ASSRs, the minimum number of epochs for any block was 105 (i.e., 91.3% of 115 trials). To capture the visual P3, mean amplitudes were extracted between 300 and 400 ms after the onset of the letters across electrodes Cz, CPz, and Pz. For the low, high, and very high load conditions, the visual P3 was the difference between targets and nontargets. For the visual P3, the mean number of epochs was at least 64.5 (89.6% of 72) for targets and 247.6 (86.0% of 288) for nontargets in any condition and block.

### 4.4. Statistical analysis

We preregistered three hypotheses: The difference between very high load and low load captures the effect of load, the difference between low load and no load captures the effect of task, and the difference between very high load and no load captures the combined effect of load and task. However, as described below, results suggested that high load was more difficult than the very high load. Therefore, we used high load rather than very high load to test the hypotheses.

## 5. RESULTS

The main results are shown in figures. For completeness, the exact means and 95% confidence intervals of the behavioral and electrophysiological variables for low, high, and very high load, and for the relevant difference scores are available as Supporting Information {{cite key="Wiens_Szychowska_2020" text="Wiens & Szychowska, 2020"}}.

### 5.1. Manipulation check of load

#### 5.1.1. Behavioral results

Figure 5 shows the mean signal‐detection index d′ and mean reaction times to targets in low, high, and very high load. The figures suggested that subjects performed best and were fastest during low load, and they performed worst and were slowest during high load. Surprisingly, the very high load was not the most difficult one. This pattern of results was supported by the 95% CIs of the difference scores between conditions (see Supporting Information). Results were similar for visual P3 and subjective ratings of workload (see below).

##### FIGURE 5.

Mean d′ (left) and mean reaction times (right) averaged across all blocks for low, high, and very high load in Study 2 ( N = 45)

#### 5.1.2. Visual P3

As suggested in Figure 6 , the visual P3 was largest in low load ( M = 6.9 µV), smaller in very high load ( M = 3.9 µV), and smallest in high load ( M = 2.1 µV). These results suggest that high load was more difficult than both low load and very high load. In support, low minus high M diff = 4.8 µV, 95% CI [3.5, 6.1], and very high minus high M diff = 1.8 µV, 95% CI [1.0, 2.5].

##### FIGURE 6.

Grand mean ERPs across Cz, CPz, and Pz to targets and nontargets for low, high, and very high load in Study 2 ( N = 42). The visual P3 was extracted from the interval between 300 and 400 ms after the stimulus onset. In the figure, the data were low‐pass filtered at 30 Hz

#### 5.1.3. Workload ratings

As shown in Figure 7 , among the four conditions, high load had the highest ratings on mental demand, physical demand, temporal demand, effort, and frustration. In contrast, it had the lowest ratings on performance. Because high load was clearly more difficult than very high load (see Supporting Information), we deviated from the preregistration and used high load (rather than very high load) to capture the effects of load.

##### FIGURE 7.

Mean ratings of self‐reported workload (NASA‐TLX) for no, low, high, and very high load in Study 2 ( N = 45)

### 5.2. Amplitude

Figure 8 shows mean ERPs (top panel) and mean amplitude spectra (bottom panel) averaged across two electrodes (Fz and FCz) for the four loads. The amplitude of the frequency of interest (40.96 Hz) was substantially larger than the amplitudes of the neighboring frequencies; for all conditions, the SmN was large, SmN ≈ 0.24 µV. Critically, as shown in Figure 9 , the SmN did not differ among the conditions (all SmN differences < 0.002). In support, the BF s (see Table 2 ) provided extreme evidence for the null hypothesis ( BF 01 > 123) for all relevant comparisons (e.g., no vs. high load) with the alternative hypothesis modeled as a uniform distribution from −1 to +1. Similar results were obtained with a one‐tailed hypothesis (0 to +1).

#### FIGURE 8.

Grand mean ERPs (top) and mean amplitude spectra (bottom) averaged across all blocks and electrodes (Fz, FCz) for no, low, high, and very high load in Study 2 ( N = 45)

#### FIGURE 9.

Means and 95% CIs of signal minus noise (SmN) measures of amplitude (left) and intertrial coherence (ITC, right) for all conditions and for the combined effect of load and task (no load minus high load) in Study 2 ( N = 45). Individual subjects' values are plotted as circles, and the gray lines connect all values for each individual. lo = low, hi = high, vh = high load, and noMhi = no minus high

#### TABLE 2.

Mean differences and Bayes factors ( BF s) for signal minus noise (SmN) measures of amplitude and intertrial phase coherence (ITC) for the effects of load (low minus high), task (no minus low), and load and task combination (no minus high) in Study 2. BF 01 captures the strength of the evidence for the null hypothesis relative to the alternative hypothesis. The alternative hypothesis was modeled as a uniform distribution that ranged from −1 to +1 (H1), 0 to +1 (H2), or 0 to +0.2 (H3)

Abbreviation: Amp, amplitude.

### 5.3. Intertrial phase coherence

The ITC at the frequency of interest (40.96 Hz) was larger than the ITC at the neighboring frequencies (SmN ≈ 0.37). Critically, as illustrated in Figure 9 , the ITC SmN did not differ between the conditions (−0.005 < SmN difference < 0.012). In support, the BF s (see Table 2 ) provided very strong evidence for the null hypothesis ( BF 01 > 53) for all relevant comparisons (e.g., no vs. high load) with the alternative hypothesis modeled as a uniform distribution from −1 to +1. Similar results were obtained with a one‐tailed hypothesis (0 to +1).

### 5.4. Working memory capacity

Working memory capacity did not correlate with any of the effects (load, task, combined) in terms of amplitude (−0.13 < r < .12, all BF 01 > 3.7) or ITC (−0.08 < r < .15, all BF 01 > 3.4). In these analyses, the BF was calculated with the alternative hypothesis modeled as a flat prior ( β = 1).

### 5.5. Effect of time

ANOVAs (2 × 4) were used to test the combined effect of load and task (2 levels: no vs. high) on the amplitude and ITC by block (4 levels). The overall interaction (with 3 df s) of load by block and the contrast interaction (with 1 df ) of load by the linear trend of the block were not significant for either amplitude or ITC (all p > .32). Exploratory Bayesian ANOVAs suggested strong evidence that a model with only the main effects (i.e., load and block) explained the data better than a model that also included the interaction, both for amplitude and for ITC (both BF 01 > 13). Additionally, ANOVAs of load (no vs. high) by minute (1st, 2nd, 3rd) were used to test the combined effect of load and task (no vs. high) within a block. The overall interaction (with 2 df s) of the combined effect by minute and the contrast interaction (with 1 df ) of the combined effect by the linear trend of minute were not significant for either amplitude or ITC (all p > .27). Bayesian ANOVAs also favored a model without the interaction (both BF 01 > 7). Last, the time‐frequency analysis for a 2‐Hz signal within the 40‐Hz ASSRs provided strong evidence for no effect of load ( p = .449, BF 01 = 11.8).

## 6. GENERAL DISCUSSION

We recorded 40‐Hz ASSRs to task‐irrelevant tones while subjects performed a visual task with either low or high load (Study 1), or a visual task with no, low, high, or very high load (Study 2). The combined results provided strong to extreme evidence for no effect of visual load (low vs. high load) on 40‐Hz ASSRs. Also, the results of Study 2 provided very strong to extreme evidence for no effect of task (no vs. low load) and for no effect of a combination of task and load (no vs. high load) on 40‐Hz ASSRs. Exploratory analyses of time provided moderate to strong evidence that these results did not vary over blocks, within blocks, or in terms of activity that was synchronized to the visual onsets (at 2 Hz). Further, results from both studies provided moderate support for no correlation between WMC and a load effect on 40‐Hz ASSRs.

### 6.1. High load more difficult than very high load

The purpose of Study 2 to examine the effects of load on 40‐Hz ASSRs by including a stronger task manipulation than in Study 1. In Study 1, visual targets were crosses that varied in terms of color and orientation. For Study 2, we thought that adding a third dimension would make the task more difficult. Accordingly, whereas visual targets in high load varied only by color and name, targets in very high load varied by color, name, and capitalization. In high load, example targets are yellow K and k, and blue H and h. In very high load, example targets are green h and violet M. Results clearly showed that our prediction was incorrect: High load was more difficult than very high load. Specifically, compared to very high load, high load was characterized by poor behavioral performance ( d ′ and RT), small visual P3, and high ratings of workload. Consistent with these findings, previous research suggests that capitalized and noncapitalized letters are treated differently: It is more difficult to recognize that two letters are the same when they differ in capitalization than when they are physically identical {{cite key="Hellige_Webster_1981" text="Hellige & Webster, 1981"}} McDermott, Bavelier, & {{cite key="Green_2014" text="Green, 2014"}} {{cite key="Posner_Mitchell_1967" text="Posner & Mitchell, 1967"}}. Accordingly, high load might have been more difficult than very high load because the same letters with different capitalizations were treated as separate items. For example, the targets yellow K and k, and blue H and h in high load were actually treated as four rather than two targets. Thus, high load was more difficult than very high load, which had only two targets (e.g., green h and violet M). Critically, because substantial load effects were observed for high load in Study 2 in terms of task performance, visual P3, and subjective ratings of workload, our misclassification of very high load does not challenge our results with regard to load effects on ASSRs.

Notably, when we compared performance differences between studies (see Supporting Information), d ′ tended to decrease more strongly from low load to high load in Study 2 than in Study 1 ( M diff = −0.32, 95% CI [−0.56, −0.07]), whereas effects on reaction time were similar for both studies ( M diff = −7.58 ms, 95% CI [−22.11, 6.94]). These results suggest that load effects (from low to high) were stronger in Study 2 than in Study 1.

### 6.2. No effect of load, task, or their combination on 40‐Hz ASSRs

Results provided moderate to extreme evidence (12 < BF 01 < 145) that both amplitude and ITC of the 40‐Hz ASSRs were unaffected by load, task, or the combination of load and task (e.g., Table 2 for Study 2). Furthermore, exploratory analyses of time (i.e., block, minute, and activity that was synchronized to the visual onsets) provided moderate to strong evidence (7 < BF 01 < 24) for no interactions with load. The findings of no load effect match those reported by Parks et al. 2011. These authors used a perceptual load manipulation similar to ours.

A possible explanation for the absence of an effect is that this particular load manipulation is not strong enough. However, in our two studies and in the Parks et al. 2011 study, subjects showed large differences in behavioral performance between loads. These findings are strong manipulation checks that high load was substantially more difficult than low load. Furthermore, in other studies that used the same load manipulation and reported load effects on other variables, the load effects on behavioral performance were similar to ours Jacoby, Hall, & {{cite key="Mattingley_2012" text="Mattingley, 2012"}} {{cite key="Kamke_et_al__2012" text="Kamke et al., 2012"}} {{cite key="Parks_et_al__2011" text="Parks et al., 2011"}} {{cite key="Schwartz_et_al__2005" text="Schwartz et al., 2005"}}. Last, the type of load used in the present study has been advocated as a prototypical manipulation of perceptual load {{cite key="Lavie_2005" text="Lavie, 2005"}}. Further, whereas previous studies used only behavioral measures as a manipulation check for load, we found substantial load effects on the visual P3 to targets and nontargets and on subjective workload ratings. In terms of mental demand, temporal demand, and effort, subjects rated high load as strong and heavy. Taken together, the arguments that high load was not strong enough are not convincing.

Another potential explanation is that the tone was hard to ignore at about 60 dB SL. However, this sound level is considered comparable to that of average conversations in restaurants and offices IAC {{cite key="Acoustics_2020" text="Acoustics, 2020"}}. Also, it appears that no previous study of the effects of visual load on ASSRs has used auditory stimuli with sound levels lower than 60 dB. Nevertheless, we cannot rule out the possibility that at lower sound levels, subjects would be better at ignoring the sounds.

Yet another potential explanation is that although auditory processing was dampened or filtered, we simply missed the auditory processing stage at which the filtering occurred. According to the adaptive filtering model {{cite key="Giard_et_al__2000" text="Giard et al., 2000"}}, the filtering stage varies with the difficulty or load of the visual task. Two situations are thus conceivable: First, if low load is already highly demanding, the filtering may have started before or at the level of wave V coming from the brainstem, or MLRs coming from the auditory cortex (in line with the superposition hypothesis). In this case, high load had no effect because filtering occurred in both low and high load. However, the low load task was a simple color‐detection task (pop‐out effect), and performance was at the ceiling. Nonetheless, we added the condition of no load in Study 2 and found no effect on the 40‐Hz ASSRs without versus with a task. Thus, this explanation is unlikely. Second, high load may dampen auditory processing only after the auditory pathway stage that generates MLRs. Accordingly, if it is assumed that 40‐Hz ASSRs comprise an overlap of wave V from the brainstem and MLR (in line with the superposition hypothesis), the ASSRs in the present research did not differ with load and task because we recorded responses that happen before the filtering occurred. However, because primary auditory cortex is the main generator of 40‐Hz ASSRs {{cite key="Brugge_et_al__2009" text="Brugge et al., 2009"}} {{cite key="Engelien_2000" text="Engelien, 2000"}} {{cite key="Gutschalk_1999" text="Gutschalk, 1999"}} {{cite key="Herdman_2002" text="Herdman, 2002"}} {{cite key="Pantev_1996" text="Pantev, 1996"}} Ross, Miyazaki, & {{cite key="Fujioka_2012" text="Fujioka, 2012"}}, this explanation would be inconsistent with findings that load affects activations related to figure‐ground segregation in the auditory cortex, as measured with magnetoencephalography Molloy, Lavie, & {{cite key="Chait_2019" text="Chait, 2019"}}.

To examine whether attentional filtering can occur earlier or later in the auditory pathway, future studies should use modulation frequencies other than 40 Hz. For faster modulations (e.g., 80 Hz), ASSRs seem to originate mostly from the brainstem {{cite key="Giraud_et_al__2000" text="Giraud et al., 2000"}} {{cite key="Herdman_et_al__2002" text="Herdman et al., 2002"}} {{cite key="Kuwada_et_al__2002" text="Kuwada et al., 2002"}} {{cite key="Luke_et_al__2017" text="Luke et al., 2017"}} {{cite key="Picton_et_al__2003" text="Picton et al., 2003"}} {{cite key="Plourde_et_al__1991" text="Plourde et al., 1991"}}, whereas, for slower modulations (below 40 Hz), ASSRs seem to originate mostly from the auditory cortex {{cite key="Giraud_et_al__2000" text="Giraud et al., 2000"}} {{cite key="Kuwada_et_al__2002" text="Kuwada et al., 2002"}} {{cite key="Luke_et_al__2017" text="Luke et al., 2017"}}. Accordingly, faster modulations may be informative about earlier stages of the auditory pathway (brainstem), and slower modulations may be informative about later processing stages.

### 6.3. No correlation with WMC

In both studies, we examined a proposed relationship between WMC and the effect of load on auditory distractors {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}}. We did not predict any particular direction of the correlation because of the inconsistent findings of previous studies {{cite key="Halin_et_al__2015" text="Halin et al., 2015"}} Sörqvist et al., 2012. The present results provide moderate support for no correlation between WMC and the effect of load and task on ASSRs. As such, the present findings are not consistent with the proposed role of working memory capacity in auditory filtering {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}}. In contrast, our findings are consistent with recent evidence in a large sample ( N = 601) for no relationship between WMC and either the changing state effect or the deviation effect in serial recall Körner, Röer, Buchner, & {{cite key="Bell_2017" text="Bell, 2017"}}.

The present results suggest that visual load has no effect on the amplitude and intertrial coherence of ASSRs to a 40‐Hz amplitude‐modulated tone. This is useful information for clinicians who use ASSRs to test hearing thresholds in individuals who are unable to provide a subjective response (e.g., preverbal children). If ASSRs are unaffected by whether individuals engage in a low or high visual load task or no task, results of clinical audiometry with ASSRs should be unaffected by the directed attention of the tested individuals.

To conclude, the present findings support the robustness of 40‐Hz ASSRs against manipulations of crossmodal attention and, thus, are not consistent with the adaptive filtering model. However, even if the filtering is not adaptive, it can occur at the same stage of the pathway for all load conditions. If so, the current results would be consistent with the early‐filter theory.

## AUTHOR CONTRIBUTIONS

Malina Szychowska: Conceptualization; Data curation; Formal analysis; Investigation; Methodology; Project administration; Software; Validation; Visualization; Writing‐original draft; Writing‐review & editing. Stefan Wiens: Conceptualization; Data curation; Formal analysis; Funding acquisition; Investigation; Methodology; Project administration; Resources; Software; Supervision; Validation; Visualization; Writing‐original draft; Writing‐review & editing.

## ACKNOWLEDGMENTS

Funded by grant 2015‐01181 from the Swedish Research Council (Vetenskapsrådet). The authors thank Erik van Berlekom, Sandra Challma, and Rasmus Eklund for assistance during data collection, and Rasmus Eklund for help with programming. The authors also thank Mats E. Nilsson for helpful discussions and Steve Palmer for editing.

Szychowska M, Wiens S. Visual load does not decrease the auditory steady‐state response to 40‐Hz amplitude‐modulated tones. Psychophysiology. 2020;57:e13689
10.1111/psyp.13689

## REFERENCES

- Azzena, G. B.
,
Conti, G.
,
Santarelli, R.
,
Ottaviani, F.
,
Paludetti, G.
, &
Maurizi, M.
 1995. Generation of human auditory steady state responses (SSRs). I: Stimulus rate effects. Hearing Research, 83(1), 1–8. 10.1016/0378-5955(94)00184-R [ DOI ] [ PubMed ] [ Google Scholar ]

- Bohórquez, J.
, &
Özdamar, Ö.
 2008. Generation of the 40‐Hz auditory steady‐state response (ASSR) explained using convolution. Clinical Neurophysiology, 119(11), 2598–2607. 10.1016/j.clinph.2008.08.002 [ DOI ] [ PubMed ] [ Google Scholar ]

- Borg, E.
, &
Borg, G.
 2002. A comparison of AME and CR100 for scaling perceived exertion. Acta Psychologica, 109(2), 157–175. 10.1016/s0001-6918(01)00055-5 [ DOI ] [ PubMed ] [ Google Scholar ]

- Brugge, J. F.
,
Nourski, K. V.
,
Oya, H.
,
Reale, R. A.
,
Kawasaki, H.
,
Steinschneider, M.
, &
Howard, M. A.
 2009. Coding of repetitive transients by auditory cortex on Heschl's gyrus. Journal of Neurophysiology, 102(4), 2358–2374. 10.1152/jn.91346.2008 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Collura, T. F.
 1995. Human steady‐state visual and auditory evoked potential components during a selective discrimination task. Journal of Neurotherapy, 1(3), 1–9. 10.1300/J184v01n03_01 [ DOI ] [ Google Scholar ]

- Conway, A. R. A.
,
Kane, M. J.
,
Bunting, M. F.
,
Hambrick, D. Z.
,
Wilhelm, O.
, &
Engle, R. W.
 2005. Working memory span tasks: A methodological review and user’s guide. Psychonomic Bulletin & Review, 12(5), 769–786. 10.3758/bf03196772 [ DOI ] [ PubMed ] [ Google Scholar ]

- Corbetta, M.
,
Patel, G.
, &
Shulman, G. L.
 2008. The reorienting system of the human brain: From environment to theory of mind. Neuron, 58(3), 306–324. 10.1016/j.neuron.2008.04.017 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- de Jong, R.
,
Toffanin, P.
, &
Harbers, M.
 2010. Dynamic crossmodal links revealed by steady‐state responses in auditory–visual divided attention. International Journal of Psychophysiology, 75(1), 3–15. 10.1016/j.ijpsycho.2009.09.013 [ DOI ] [ PubMed ] [ Google Scholar ]

 2008. Understanding psychology as a science: An introduction to scientific and statistical inference. London, UK:
Macmillan International Higher Education. [ Google Scholar ]

 2014. Using Bayes to get the most out of non‐significant results. Frontiers in Psychology, 5, 781
10.3389/fpsyg.2014.00781 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

 2016. How Bayes factors change scientific practice. Journal of Mathematical Psychology, 72, 78–89. 10.1016/j.jmp.2015.10.003 [ DOI ] [ Google Scholar ]

, &
Mclatchie, N.
 2018. Four reasons to prefer Bayesian analyses over significance testing. Psychonomic Bulletin & Review, 25(1), 207–218. 10.3758/s13423-017-1266-z [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Dimitrijevic, A.
,
John, S. M.
,
Van Roon, P.
,
Purcell, D. W.
,
Adamonis, J.
,
Ostroff, J.
, …
 2002. Estimating the audiogram using multiple auditory steady‐state responses. Journal of the American Academy of Audiology, 13(4), 205–224. 10.1055/s-0040-1715964 [ DOI ] [ PubMed ] [ Google Scholar ]

- Driver, J.
, &
Noesselt, T.
 2008. Multisensory interplay reveals crossmodal influences on ‘sensory‐specific’ brain regions, neural responses, and judgments. Neuron, 57(1), 11–23. 10.1016/j.neuron.2007.12.013 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Engelien, A.
,
Schulz, M.
,
Ross, B.
,
Arolt, V.
, &
Pantev, C.
 2000. A combined functional in vivo measure for primary and secondary auditory cortices. Hearing Research, 148(1), 153–160. 10.1016/S0378-5955(00)00148-9 [ DOI ] [ PubMed ] [ Google Scholar ]

- Galambos, R.
,
Makeig, S.
, &
Talmachoff, P. J.
 1981. A 40‐Hz auditory potential recorded from the human scalp. Proceedings of the National Academy of Sciences of the United States of America, 78(4), 2643–2647. 10.1073/pnas.78.4.2643 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Giard, M. H.
,
Fort, A.
,
Mouchetant‐Rostaing, Y.
, &
Pernier, J.
 2000. Neurophysiological mechanisms of auditory selective attention in humans. Frontiers in Bioscience: A Journal and Virtual Library, 5, D84–D94. [ DOI ] [ PubMed ] [ Google Scholar ]

- Giraud, A.‐L.
,
Lorenzi, C.
,
Ashburner, J.
,
Wable, J.
,
Johnsrude, I.
,
Frackowiak, R.
, &
Kleinschmidt, A.
 2000. Representation of the temporal envelope of sounds in the human brain. Journal of Neurophysiology, 84(3), 1588–1598. 10.1152/jn.2000.84.3.1588 [ DOI ] [ PubMed ] [ Google Scholar ]

- Godey, B.
,
Schwartz, D.
,
de Graaf, J. B.
,
Chauvel, P.
, &
Liégeois‐Chauvel, C.
 2001. Neuromagnetic source localization of auditory evoked fields and intracerebral evoked potentials: A comparison of data in the same patients. Clinical Neurophysiology, 112(10), 1850–1859. 10.1016/S1388-2457(01)00636-8 [ DOI ] [ PubMed ] [ Google Scholar ]

- Gomarus, H. K.
,
Althaus, M.
,
Wijers, A. A.
, &
Minderaa, R. B.
 2006. The effects of memory load and stimulus relevance on the EEG during a visual selective memory search task: An ERP and ERD/ERS study. Clinical Neurophysiology, 117(4), 871–884. 10.1016/j.clinph.2005.12.008 [ DOI ] [ PubMed ] [ Google Scholar ]

- Gramfort, A.
,
Luessi, M.
,
Larson, E.
,
Engemann, D. A.
,
Strohmeier, D.
,
Brodbeck, C.
, …
Hämäläinen, M.
 2013. MEG and EEG data analysis with MNE‐Python. Frontiers in Neuroscience, 7, 267
10.3389/fnins.2013.00267 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Griskova‐Bulanova, I.
,
Ruksenas, O.
,
Dapsys, K.
,
Maciulis, V.
, &
Arnfred, S. M. H.
 2011. Distraction task rather than focal attention modulates gamma activity associated with auditory steady‐state responses (ASSRs). Clinical Neurophysiology, 122(8), 1541–1548. 10.1016/j.clinph.2011.02.005 [ DOI ] [ PubMed ] [ Google Scholar ]

- Gutschalk, A.
,
Mase, R.
,
Roth, R.
,
Ille, N.
,
Rupp, A.
,
Hähnel, S.
, …
Scherg, M.
 1999. Deconvolution of 40 Hz steady‐state fields reveals two overlapping source activities of the human auditory cortex. Clinical Neurophysiology, 110(5), 856–868. 10.1016/S1388-2457(99)00019-X [ DOI ] [ PubMed ] [ Google Scholar ]

- Hagen, G. F.
,
Gatherwright, J. R.
,
Lopez, B. A.
, &
Polich, J.
 2006. P3a from visual stimuli: Task difficulty effects. International Journal of Psychophysiology, 59(1), 8–14. 10.1016/j.ijpsycho.2005.08.003 [ DOI ] [ PubMed ] [ Google Scholar ]

- Halin, N.
,
Marsh, J. E.
, &
Sörqvist, P.
 2015. Central load reduces peripheral processing: Evidence from incidental memory of background speech. Scandinavian Journal of Psychology, 56(6), 607–612. 10.1111/sjop.12246 [ DOI ] [ PubMed ] [ Google Scholar ]

- Hall, J. W.
 2007. New handbook of auditory evoked responses. London, UK:
Pearson. [ Google Scholar ]

- Hari, R.
,
Hämäläinen, M.
, &
Joutsiniemi, S.
 1989. Neuromagnetic steady‐state responses to auditory stimuli. The Journal of the Acoustical Society of America, 86(3), 1033–1039. 10.1121/1.398093 [ DOI ] [ PubMed ] [ Google Scholar ]

- Hart, S. G.
, &
Staveland, L. E.
 1988. Development of NASA‐TLX (Task Load Index): Results of empirical and theoretical research In Hancock P. A. & Meshkati N. (Eds.), Advances in psychology (Vol. 52, 139–183). Amsterdam, Netherlands: North‐Holland;
10.1016/S0166-4115(08)62386-9 [ DOI ] [ Google Scholar ]

- Hellige, J. B.
, &
Webster, R.
 1981. Case effects in letter‐name matching: A qualitative visual field difference. Bulletin of the Psychonomic Society, 17(4), 179–182. 10.3758/BF03333705 [ DOI ] [ Google Scholar ]

- Henneman, R. H.
 1952. Vision and audition as sensory channels for communication. Quarterly Journal of Speech, 38(2), 161–166. 10.1080/00335635209381758 [ DOI ] [ Google Scholar ]

- Herdman, A. T.
,
Lins, O.
,
Roon, P. V.
,
Stapells, D. R.
,
Scherg, M.
, &
 2002. Intracerebral sources of human auditory steady‐state responses. Brain Topography, 15(2), 69–86. 10.1023/A:1021470822922 [ DOI ] [ PubMed ] [ Google Scholar ]

- Hunt, A. R.
, &
Kingstone, A.
 2004. Multisensory executive functioning. Brain and Cognition, 55(2), 325–327. 10.1016/j.bandc.2004.02.072 [ DOI ] [ PubMed ] [ Google Scholar ]

- IAC Acoustics
. 2020. Comparative examples of noise levels. Retrieved from IAC Acoustics Blog website: https://www.iacacoustics.com/blog‐full/comparative‐examples‐of‐noise‐levels.html [ Google Scholar ]

- Jacoby, O.
,
Hall, S. E.
, &
Mattingley, J. B.
 2012. A crossmodal crossover: Opposite effects of visual and auditory perceptual load on steady‐state evoked potentials to irrelevant visual stimuli. NeuroImage, 61(4), 1050–1058. 10.1016/j.neuroimage.2012.03.040 [ DOI ] [ PubMed ] [ Google Scholar ]

- John, L. K.
,
Loewenstein, G.
, &
Prelec, D.
 2012. Measuring the prevalence of questionable research practices with incentives for truth telling. Psychological Science, 23(5), 524–532. 10.1177/0956797611430953 [ DOI ] [ PubMed ] [ Google Scholar ]

- Kamke, M. R.
,
Hall, M. G.
,
Lye, H. F.
,
Sale, M. V.
,
Fenlon, L. R.
,
Carroll, T. J.
, …
Mattingley, J. B.
 2012. Visual attentional load influences plasticity in the human motor cortex. Journal of Neuroscience, 32(20), 7001–7008. 10.1523/JNEUROSCI.1028-12.2012 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Keil, A.
,
Debener, S.
,
Gratton, G.
,
Junghöfer, M.
,
Kappenman, E. S.
,
Luck, S. J.
, …
Yee, C. M.
 2014. Committee report: Publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. Psychophysiology, 51(1), 1–21. 10.1111/psyp.12147 [ DOI ] [ PubMed ] [ Google Scholar ]

- Kok, A.
 2001. On the utility of P3 amplitude as a measure of processing capacity. Psychophysiology, 38(3), 557–577. 10.1017/s0048577201990559 [ DOI ] [ PubMed ] [ Google Scholar ]

- Korczak, P.
,
Smart, J.
,
Delgado, R.
,
M. Strobel, T.
, &
Bradford, C.
2012. Auditory steady‐state responses. Journal of the American Academy of Audiology, 23(3), 146–170. 10.3766/jaaa.23.3.3 [ DOI ] [ PubMed ] [ Google Scholar ]

- Körner, U.
,
Röer, J. P.
,
Buchner, A.
, &
Bell, R.
 2017. Working memory capacity is equally unrelated to auditory distraction by changing‐state and deviant sounds. Journal of Memory and Language, 96, 122–137. 10.1016/j.jml.2017.05.005 [ DOI ] [ Google Scholar ]

- Kuriki, S.
,
Nogai, T.
, &
Hirata, Y.
 1995. Cortical sources of middle latency responses of auditory evoked magnetic field. Hearing Research, 92(1), 47–51. 10.1016/0378-5955(95)00195-6 [ DOI ] [ PubMed ] [ Google Scholar ]

- Kuwada, S.
,
Anderson, J. S.
,
Batra, R.
,
Fitzpatrick, D. C.
,
Teissier, N.
, &
D’Angelo, W. R.
 2002. Sources of the scalp‐recorded amplitude‐modulation following response. Journal of the American Academy of Audiology, 13(4), 188–204. 10.1055/s-0040-1715963 [ DOI ] [ PubMed ] [ Google Scholar ]

- Kuwada, S.
,
Batra, R.
, &
Maher, V. L.
 1986. Scalp potentials of normal and hearing‐impaired subjects in response to sinusoidally amplitude‐modulated tones. Hearing Research, 21(2), 179–192. 10.1016/0378-5955(86)90038-9 [ DOI ] [ PubMed ] [ Google Scholar ]

- Lavie, N.
 2005. Distracted and confused?: Selective attention under load. Trends in Cognitive Sciences, 9(2), 75–82. 10.1016/j.tics.2004.12.004 [ DOI ] [ PubMed ] [ Google Scholar ]

- Lins, O. G.
,
,
Boucher, B. L.
,
Durieux‐Smith, A.
,
Champagne, S. C.
,
Moran, L. M.
, …
Savio, G.
 1996. Frequency‐specific audiometry using steady‐state responses. Ear and Hearing, 17(2), 81–96. 10.1097/00003446-199604000-00001 [ DOI ] [ PubMed ] [ Google Scholar ]

- Liveson, J. A.
, &
Ma, D. M.
 1999. Auditory evoked responses In Laboratory reference for clinical neurophysiology. New York: Oxford University Press;
10.1093/acprof:oso/9780195129243.003.0013 [ DOI ] [ Google Scholar ]

- Luck, S. J.
, &
Gaspelin, N.
 2017. How to get statistically significant effects in any ERP experiment (and why you shouldn't). Psychophysiology, 54(1), 146–157. 10.1111/psyp.12639 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Luke, R.
,
De Vos, A.
, &
Wouters, J.
 2017. Source analysis of auditory steady‐state responses in acoustic and electric hearing. NeuroImage, 147, 568–576. 10.1016/j.neuroimage.2016.11.023 [ DOI ] [ PubMed ] [ Google Scholar ]

- Macaluso, E.
, &
Driver, J.
 2005. Multisensory spatial interactions: A window onto functional integration in the human brain. Trends in Neurosciences, 28(5), 264–271. 10.1016/j.tins.2005.03.008 [ DOI ] [ PubMed ] [ Google Scholar ]

- Marsh, J. E.
, &
Campbell, T. A.
 2016. Processing complex sounds passing through the rostral brainstem: The new early filter model. Frontiers in Neuroscience, 10, 136
10.3389/fnins.2016.00136 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- McDermott, A. F.
,
Bavelier, D.
, &
Green, C. S.
 2014. Memory abilities in action video game players. Computers in Human Behavior, 34, 69–78. 10.1016/j.chb.2014.01.018 [ DOI ] [ Google Scholar ]

- Møller, A. R.
, &
Jannetta, P. J.
 1983. Interpretation of brainstem auditory evoked potentials: Results from intracranial recordings in humans. Scandinavian Audiology, 12(2), 125–133. 10.3109/01050398309076235 [ DOI ] [ PubMed ] [ Google Scholar ]

- Molloy, K.
,
Lavie, N.
, &
Chait, M.
 2019. Auditory figure‐ground segregation is impaired by high visual load. Journal of Neuroscience, 39(9), 1699–1708. 10.1523/JNEUROSCI.2518-18.2018 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mossbridge, J. A.
,
Grabowecky, M.
, &
Suzuki, S.
 2013. Seeing the song: Left auditory structures may track auditory‐visual dynamic alignment. PLoS One, 8(10), e77201
10.1371/journal.pone.0077201 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Murray, M. M.
,
Santis, L. D.
,
Thut, G.
, &
Wylie, G. R.
 2009. The costs of crossing paths and switching tasks between audition and vision. Brain and Cognition, 69(1), 47–55. 10.1016/j.bandc.2008.05.004 [ DOI ] [ PubMed ] [ Google Scholar ]

- Nosek, B. A.
,
Ebersole, C. R.
,
DeHaven, A. C.
, &
Mellor, D. T.
 2018. The preregistration revolution. Proceedings of the National Academy of Sciences of the United States of America, 115(11), 2600–2606. 10.1073/pnas.1708274114 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Pantev, C.
,
Roberts, L. E.
,
Elbert, T.
,
Roβ, B.
, &
Wienbruch, C.
 1996. Tonotopic organization of the sources of human auditory steady‐state responses. Hearing Research, 101(1–2), 62–74. 10.1016/S0378-5955(96)00133-5 [ DOI ] [ PubMed ] [ Google Scholar ]

- Parks, N. A.
,
Hilimire, M. R.
, &
Corballis, P. M.
 2011. Steady‐state signatures of visual perceptual load, multimodal distractor filtering, and neural competition. Journal of Cognitive Neuroscience, 23(5), 1113–1124. 10.1162/jocn.2010.21460 [ DOI ] [ PubMed ] [ Google Scholar ]

- Picton, T. W.
,
John, M. S.
,
Dimitrijevic, A.
, &
Purcell, D.
 2003. Human auditory steady‐state responses: Respuestas auditivas de estado estable en humanos. International Journal of Audiology, 42(4), 177–219. 10.3109/14992020309101316 [ DOI ] [ PubMed ] [ Google Scholar ]

- Picton, T. W.
,
Skinner, C. R.
,
Champagne, S. C.
,
Kellett, A. J. C.
, &
Maiste, A. C.
 1987. Potentials evoked by the sinusoidal modulation of the amplitude or frequency of a tone. The Journal of the Acoustical Society of America, 82(1), 165–178. 10.1121/1.395560 [ DOI ] [ PubMed ] [ Google Scholar ]

- Plourde, G.
,
Stapells, D. R.
, &
 1991. The human auditory steady‐state evoked potentials. Acta Oto‐Laryngologica, 111(suppl. 491), 153–160. 10.3109/00016489109136793 [ DOI ] [ PubMed ] [ Google Scholar ]

- Polich, J.
 2007. Updating P300: An integrative theory of P3a and P3b. Clinical Neurophysiology, 118(10), 2128–2148. 10.1016/j.clinph.2007.04.019 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Posner, M. I.
, &
Mitchell, R. F.
 1967. Chronometric analysis of classification. Psychological Review, 74(5), 392–409. 10.1037/h0024913 [ DOI ] [ PubMed ] [ Google Scholar ]

- R Core Team
. 2020. R: A Language and environment for statistical computing. Retrieved from https://www.R‐project.org/ [ Google Scholar ]

- Roß, B.
,
Borgmann, C.
,
Draganova, R.
,
Roberts, L. E.
, &
Pantev, C.
 2000. A high‐precision magnetoencephalographic study of human auditory steady‐state responses to amplitude‐modulated tones. The Journal of the Acoustical Society of America, 108(2), 679–691. 10.1121/1.429600 [ DOI ] [ PubMed ] [ Google Scholar ]

- Ross, B.
,
Herdman, A. T.
, &
Pantev, C.
 2005. Stimulus induced desynchronization of human auditory 40‐Hz steady‐state responses. Journal of Neurophysiology, 94(6), 4082–4093. 10.1152/jn.00469.2005 [ DOI ] [ PubMed ] [ Google Scholar ]

- Ross, B.
,
Miyazaki, T.
,
Fujioka, T.
 2012. Interference in dichotic listening: the effect of contralateral noise on oscillatory brain networks. European Journal of Neuroscience, 35(1), 106–118. 10.1111/j.1460-9568.2011.07935.x [ DOI ] [ PubMed ] [ Google Scholar ]

- Ross, B.
,
,
Herdman, A. T.
, &
Pantev, C.
 2004. The effect of attention on the auditory steady‐state response. Neurology & Clinical Neurophysiology, 2004, 22. [ PubMed ] [ Google Scholar ]

- Roth, C.
,
Gupta, C. N.
,
Plis, S. M.
,
Damaraju, E.
,
Khullar, S.
,
Calhoun, V. D.
, &
Bridwell, D. A.
 2013. The influence of visuospatial attention on unattended auditory 40 Hz responses. Frontiers in Human Neuroscience, 7, 370
10.3389/fnhum.2013.00370 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- RStudio Team
. 2019. RStudio: Integrated development for R. (Version 1.2.5033). Retrieved from http://www.rstudio.com/ [ Google Scholar ]

- Sarter, M.
,
Gehring, W. J.
, &
Kozak, R.
 2006. More attention must be paid: The neurobiology of attentional effort. Brain Research Reviews, 51(2), 145–160. 10.1016/j.brainresrev.2005.11.002 [ DOI ] [ PubMed ] [ Google Scholar ]

- Saupe, K.
,
Widmann, A.
,
Bendixen, A.
,
Müller, M. M.
, &
Schröger, E.
 2009. Effects of intermodal attention on the auditory steady‐state response and the event‐related potential. Psychophysiology, 46(2), 321–327. 10.1111/j.1469-8986.2008.00765.x [ DOI ] [ PubMed ] [ Google Scholar ]

- Schwartz, S.
,
Vuilleumier, P.
,
Hutton, C.
,
Maravita, A.
,
Dolan, R. J.
, &
Driver, J.
 2005. Attentional load and sensory competition in human vision: Modulation of fMRI responses by load at fixation during task‐irrelevant stimulation in the peripheral visual field. Cerebral Cortex, 15(6), 770–786. 10.1093/cercor/bhh178 [ DOI ] [ PubMed ] [ Google Scholar ]

- Simmons, J. P.
,
Nelson, L. D.
, &
Simonsohn, U.
 2011. False‐positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant. Psychological Science, 22(11), 1359–1366. 10.1177/0956797611417632 [ DOI ] [ PubMed ] [ Google Scholar ]

- Sörqvist, P.
,
Stenfelt, S.
, &
Rönnberg, J.
 2012. Working memory capacity and visual–verbal cognitive load modulate auditory–sensory gating in the brainstem: Toward a unified view of attention. Journal of Cognitive Neuroscience, 24(11), 2147–2154. 10.1162/jocn_a_00275 [ DOI ] [ PubMed ] [ Google Scholar ]

- Tsuruhara, A.
,
Arake, M.
,
Ogawa, T.
,
Aiba, Y.
, &
Tomitsuka, Y.
 2015. A study on pilot mental workload under a flight task in a simulator—Assessment by ASSR. The Japanese Journal of Ergonomics, 51(Supplement), S342–S343. 10.5100/jje.51.S342 [ DOI ] [ Google Scholar ]

- Van Rossum, G.
, &
Drake, F. L.
 2009. Python 3 reference manual. Scotts Valley, CA:
CreateSpace. [ Google Scholar ]

- von der Malsburg, T.
 2015. Py‐Span‐task—A software for testing working memory span. Zenodo. 10.5281/zenodo.18238 [ DOI ]

- Wagenmakers, E.‐J.
,
Love, J.
,
Marsman, M.
,
Jamil, T.
,
Ly, A.
,
Verhagen, J.
, …
Morey, R. D.
 2018. Bayesian inference for psychology. Part II: Example applications with JASP. Psychonomic Bulletin & Review, 25(1), 58–76. 10.3758/s13423-017-1323-7 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Wagenmakers, E.‐J.
,
Marsman, M.
,
Jamil, T.
,
Ly, A.
,
Verhagen, J.
,
Love, J.
, …
Morey, R. D.
 2018. Bayesian inference for psychology. Part I: Theoretical advantages and practical ramifications. Psychonomic Bulletin & Review, 25(1), 35–57. 10.3758/s13423-017-1343-3 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Watter, S.
,
Geffen, G. M.
, &
Geffen, L. B.
 2001. The n‐back as a dual‐task: P300 morphology under divided attention. Psychophysiology, 38(6), 998–1003. 10.1111/1469-8986.3860998 [ DOI ] [ PubMed ] [ Google Scholar ]

- Wiens, S.
 2017, June 5. Aladins Bayes factor in R (version 3). Stockholm University;
10.17045/sthlmuni.4981154.v3 [ DOI ] [ Google Scholar ]

- Wiens, S.
, &
Nilsson, M. E.
 2017. Performing contrast analysis in factorial designs: From NHST to confidence intervals and beyond. Educational and Psychological Measurement, 77(4), 690–715. 10.1177/0013164416668950 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Wiens, S.
, &
Szychowska, M.
 2020. Open data: Visual load does not decrease the auditory steady‐state response (ASSR) to 40‐Hz amplitude‐modulated tones. Stockholm, Sweden:
Stockholm University;
10.17045/sthlmuni.7324898 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Yokota, Y.
, &
Naruse, Y.
 2015. Phase coherence of auditory steady‐state response reflects the amount of cognitive workload in a modified N‐back task. Neuroscience Research, 100(suppl. C), 39–45. 10.1016/j.neures.2015.06.010 [ DOI ] [ PubMed ] [ Google Scholar ]

- Yokota, Y.
,
Tanaka, S.
,
Miyamoto, A.
, &
Naruse, Y.
 2017. Estimation of human workload from the auditory steady‐state response recorded via a wearable electroencephalography system during walking. Frontiers in Human Neuroscience, 11, 314
10.3389/fnhum.2017.00314 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zhang, L.
,
Peng, W.
,
Zhang, Z.
, &
Hu, L.
 2013. Distinct features of auditory steady‐state responses as compared to transient event‐related potentials. PLoS One, 8(7), e69164
10.1371/journal.pone.0069164 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

## Bibliography

- {{cite key="Henneman_1952" text="Henneman, 1952"}}
- {{cite key="Shulman_2008" text="Shulman, 2008"}}
- {{cite key="Marsh_Campbell_2016" text="Marsh & Campbell, 2016"}}
- {{cite key="Kozak_2006" text="Kozak, 2006"}}
- {{cite key="Driver_Noesselt_2008" text="Driver & Noesselt, 2008"}}
- {{cite key="Macaluso_Driver_2005" text="Macaluso & Driver, 2005"}}
- {{cite key="Pernier_2000" text="Pernier, 2000"}}
- {{cite key="Talmachoff_1981" text="Talmachoff, 1981"}}
- {{cite key="Maiste_1987" text="Maiste, 1987"}}
- {{cite key="Purcell_2003" text="Purcell, 2003"}}
- {{cite key="Dimitrijevic_et_al__2002" text="Dimitrijevic et al., 2002"}}
- {{cite key="Maher_1986" text="Maher, 1986"}}
- {{cite key="Lins_et_al__1996" text="Lins et al., 1996"}}
- {{cite key="Picton_et_al__2003" text="Picton et al., 2003"}}
- {{cite key="Galambos_et_al__1981" text="Galambos et al., 1981"}}
- {{cite key="Collura_1995" text="Collura, 1995"}}
- {{cite key="Gutschalk_et_al__1999" text="Gutschalk et al., 1999"}}
- {{cite key="Herdman_et_al__2002" text="Herdman et al., 2002"}}
- {{cite key="Joutsiniemi_1989" text="Joutsiniemi, 1989"}}
- {{cite key="Picton_et_al__1987" text="Picton et al., 1987"}}
- {{cite key="Pantev_2000" text="Pantev, 2000"}}
- {{cite key="Hall_2007" text="Hall, 2007"}}
- {{cite key="Liveson_Ma_1999" text="Liveson & Ma, 1999"}}
- {{cite key="Jannetta_1983" text="Jannetta, 1983"}}
- {{cite key="Chauvel_2001" text="Chauvel, 2001"}}
- {{cite key="Hirata_1995" text="Hirata, 1995"}}
- {{cite key="Bradford_2012" text="Bradford, 2012"}}
- {{cite key="Wouters_2017" text="Wouters, 2017"}}
- {{cite key="Picton_1991" text="Picton, 1991"}}
- {{cite key="Azzena_et_al__1995" text="Azzena et al., 1995"}}
- {{cite key="Pantev_2005" text="Pantev, 2005"}}
- {{cite key="Hu_2013" text="Hu, 2013"}}
- {{cite key="Wienbruch_1996" text="Wienbruch, 1996"}}
- {{cite key="Ross_et_al__2005" text="Ross et al., 2005"}}
- {{cite key="Zhang_et_al__2013" text="Zhang et al., 2013"}}
- {{cite key="Pantev_2004" text="Pantev, 2004"}}
- {{cite key="Hunt_Kingstone_2004" text="Hunt & Kingstone, 2004"}}
- {{cite key="Wylie_2009" text="Wylie, 2009"}}
- {{cite key="Corballis_2011" text="Corballis, 2011"}}
- {{cite key="Harbers_2010" text="Harbers, 2010"}}
- {{cite key="Arnfred_2011" text="Arnfred, 2011"}}
- {{cite key="Roth_et_al__2013" text="Roth et al., 2013"}}
- {{cite key="Tomitsuka_2015" text="Tomitsuka, 2015"}}
- {{cite key="Yokota_Naruse_2015" text="Yokota & Naruse, 2015"}}
- {{cite key="Naruse_2017" text="Naruse, 2017"}}
- {{cite key="Tsuruhara_et_al__2015" text="Tsuruhara et al., 2015"}}
- {{cite key="Yokota_et_al__2017" text="Yokota et al., 2017"}}
- {{cite key="Bulanova_et_al__2011" text="Bulanova et al., 2011"}}
- {{cite key="Parks_et_al__2011" text="Parks et al., 2011"}}
- {{cite key="Suzuki_2013" text="Suzuki, 2013"}}
- {{cite key="Jong_et_al__2010" text="Jong et al., 2010"}}
- {{cite key="Prelec_2012" text="Prelec, 2012"}}
- {{cite key="Luck_Gaspelin_2017" text="Luck & Gaspelin, 2017"}}
- {{cite key="Simonsohn_2011" text="Simonsohn, 2011"}}
- {{cite key="Dienes_2008" text="Dienes, 2008"}}
- {{cite key="Wiens_Nilsson_2017" text="Wiens & Nilsson, 2017"}}
- {{cite key="Dienes_McLatchie_2018" text="Dienes & McLatchie, 2018"}}
- {{cite key="Lavie_2005" text="Lavie, 2005"}}
- {{cite key="Mellor_2018" text="Mellor, 2018"}}
- {{cite key="Dienes_2016" text="Dienes, 2016"}}
- {{cite key="Polich_2007" text="Polich, 2007"}}
- {{cite key="Minderaa_2006" text="Minderaa, 2006"}}
- {{cite key="Polich_2006" text="Polich, 2006"}}
- {{cite key="Kok_2001" text="Kok, 2001"}}
- {{cite key="Geffen_2001" text="Geffen, 2001"}}
- {{cite key="Hart_Staveland_1988" text="Hart & Staveland, 1988"}}
- {{cite key="Halin_et_al__2015" text="Halin et al., 2015"}}
- {{cite key="Wiens_Szychowska_2020" text="Wiens & Szychowska, 2020"}}
- {{cite key="10.17605/OSF.IO/UYJVA" doi="10.17605/OSF.IO/UYJVA" text="10.17605/OSF.IO/UYJVA"}}
- {{cite key="Gramfort_et_al__2013" text="Gramfort et al., 2013"}}
- {{cite key="Rossum_Drake_2009" text="Rossum & Drake, 2009"}}
- {{cite key="Team_2020" text="Team, 2020"}}
- {{cite key="Team_2019" text="Team, 2019"}}
- {{cite key="Conway_et_al__2005" text="Conway et al., 2005"}}
- {{cite key="Malsburg_2015" text="Malsburg, 2015"}}
- {{cite key="Keil_et_al__2014" text="Keil et al., 2014"}}
- {{cite key="Dienes_2014" text="Dienes, 2014"}}
- {{cite key="Wiens_2017" text="Wiens, 2017"}}
- {{cite key="10.17605/OSF.IO/JVMFD" doi="10.17605/OSF.IO/JVMFD" text="10.17605/OSF.IO/JVMFD"}}
- {{cite key="Borg_Borg_2002" text="Borg & Borg, 2002"}}
- {{cite key="Hellige_Webster_1981" text="Hellige & Webster, 1981"}}
- {{cite key="Green_2014" text="Green, 2014"}}
- {{cite key="Posner_Mitchell_1967" text="Posner & Mitchell, 1967"}}
- {{cite key="Mattingley_2012" text="Mattingley, 2012"}}
- {{cite key="Kamke_et_al__2012" text="Kamke et al., 2012"}}
- {{cite key="Schwartz_et_al__2005" text="Schwartz et al., 2005"}}
- {{cite key="Acoustics_2020" text="Acoustics, 2020"}}
- {{cite key="Giard_et_al__2000" text="Giard et al., 2000"}}
- {{cite key="Brugge_et_al__2009" text="Brugge et al., 2009"}}
- {{cite key="Engelien_2000" text="Engelien, 2000"}}
- {{cite key="Gutschalk_1999" text="Gutschalk, 1999"}}
- {{cite key="Herdman_2002" text="Herdman, 2002"}}
- {{cite key="Pantev_1996" text="Pantev, 1996"}}
- {{cite key="Fujioka_2012" text="Fujioka, 2012"}}
- {{cite key="Chait_2019" text="Chait, 2019"}}
- {{cite key="Giraud_et_al__2000" text="Giraud et al., 2000"}}
- {{cite key="Kuwada_et_al__2002" text="Kuwada et al., 2002"}}
- {{cite key="Luke_et_al__2017" text="Luke et al., 2017"}}
- {{cite key="Plourde_et_al__1991" text="Plourde et al., 1991"}}
- {{cite key="Bell_2017" text="Bell, 2017"}}
