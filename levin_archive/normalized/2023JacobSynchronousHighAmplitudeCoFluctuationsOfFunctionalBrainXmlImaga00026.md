---
title: "\\"Synchronous high-amplitude co-fluctuations of functional brain networks during"
year: "2023"
doi: "10.1162/imag_a_00026"
source_format: "xml"
source_path: "levin_archive/papers/2023JacobSynchronousHighAmplitudeCoFluctuationsOfFunctionalBrain.xml"
quality: "ok"
quality_reasons: ""
---

# \"Synchronous high-amplitude co-fluctuations of functional brain networks during
movie-watching

## Abstract

Recent studies have shown that functional connectivity can be decomposed into its exact
frame-wise contributions, revealing short-lived, infrequent, and high-amplitude time points
referred to as “events.” Events contribute disproportionately to the
time-averaged connectivity pattern, improve identifiability and brain-behavior associations,
and differences in their expression have been linked to endogenous hormonal fluctuations and
autism. Here, we explore the characteristics of events while subjects watch movies. Using two
independently-acquired imaging datasets in which participants passively watched movies, we find
that events synchronize across individuals and based on the level of synchronization, can be
categorized into three distinct classes: those that synchronize at the boundaries between
movies, those that synchronize during movies, and those that do not synchronize at all. We find
that boundary events, compared to the other categories, exhibit greater amplitude, distinct
co-fluctuation patterns, and temporal propagation. We show that underlying boundary
events1
is a specific mode of co-fluctuation involving the activation of control and salience systems
alongside the deactivation of visual systems. Events that synchronize during the movie, on the
other hand, display a pattern of co-fluctuation that is time-locked to the movie stimulus.
Finally, we found that subjects’ time-varying brain networks are most similar to one
another during these synchronous events.

## Introduction

The human brain is fundamentally a complex network comprising anatomically connected neural
elements ({{cite key="b6" doi="10.1038/nn.4502" pmid="28230844" text="b6"}}; {{cite key="b14" doi="10.1038/nrn2575" pmid="19190637" text="b14"}}; {{cite key="b67" doi="10.1126/science.1238411" pmid="24179229" text="b67"}}). This physical network constrains dynamical interactions between
brain regions, inducing statistical dependencies in the activity of distant brain regions, that
is, functional connectivity (FC) ({{cite key="b36" doi="10.1002/hbm.460020107" text="b36"}}; {{cite key="b46" doi="10.1016/s1053-8119(03)00112-5" pmid="12814595" text="b46"}}; {{cite key="b74" doi="10.1038/s41593-019-0510-4" pmid="31611705" text="b74"}}). A growing number of studies have focused on characterizing the architectural
features of FC ({{cite key="b70" doi="10.1016/j.neuron.2011.09.006" pmid="22099467" text="b70"}}, {{cite key="b71" doi="10.1016/j.neuron.2013.07.035" pmid="23972601" text="b71"}}) and linking inter-individual differences in these features to
cognition ({{cite key="b4" doi="10.1162/jocn_a_01487" pmid="31659926" text="b4"}}; {{cite key="b48" doi="10.1523/jneurosci.0779-20.2020" pmid="33257324" text="b48"}}; {{cite key="b77" doi="10.1038/nn.4179" pmid="26595653" text="b77"}}), disease ({{cite key="b35" doi="10.1038/nrn3901" pmid="25697159" text="b35"}}; {{cite key="b89" doi="10.1016/j.bpsc.2018.12.003" pmid="30691966" text="b89"}}), and development ({{cite key="b18" doi="10.1073/pnas.1415122111" pmid="25368199" text="b18"}}; {{cite key="b41" doi="10.1073/pnas.1502829112" pmid="26483477" text="b41"}}).

Recent methodological advances have made it possible to precisely decompose FC into its
framewise contributions ({{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}; {{cite key="b31" doi="10.1038/s41593-020-00719-y" pmid="33077948" text="b31"}}). This “edge-centric”
approach yields time-varying estimates of the co-fluctuation magnitude and valence for every
pair of brain regions (edge). Previous studies have shown that, collectively, edges exhibit
bursty behavior, such that long periods of quiescence are punctuated by brief, high-amplitude
“events” in which many edges simultaneously and strongly co-fluctuate with one
another ({{cite key="b10" doi="10.1016/j.neuroimage.2022.118993" pmid="35192942" text="b10"}}; {{cite key="b8" doi="10.1101/2022.03.06.483045" pmid="37781150" text="b8"}}; {{cite key="b23" doi="10.4279/pip.120003" text="b23"}}; {{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}; {{cite key="b40" doi="10.1101/2021.07.29.453892" pmid="37781152" text="b40"}}; {{cite key="b60" doi="10.1073/pnas.1216856110" pmid="23440216" text="b60"}}; {{cite key="b68" doi="10.1002/hbm.21513" pmid="22331588" text="b68"}}; {{cite key="b88" doi="10.3389/fphys.2012.00015" pmid="22347863" text="b88"}}). The whole-brain co-fluctuation
patterns expressed during events are closely related to the static (time-averaged) FC ({{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}), improve subject identification and
brain-behavior correlations ({{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}), are
individualized ({{cite key="b10" doi="10.1016/j.neuroimage.2022.118993" pmid="35192942" text="b10"}}), can be linked
to endogenous hormone fluctuations ({{cite key="b40" doi="10.1101/2021.07.29.453892" pmid="37781152" text="b40"}}), clinical status ({{cite key="b29" doi="10.1101/2021.07.01.450812" pmid="36031181" text="b29"}}),
and memory processes ({{cite key="b26" doi="10.1016/j.neuroimage.2021.118075" pmid="33910099" text="b26"}}), and are
shaped by the underlying anatomical connectivity ({{cite key="b69" doi="10.1073/pnas.2109380118" pmid="34750261" text="b69"}}).

However, the principles that determine the timing of events are undisclosed. The first
“edge-centric” study showed that the whole-brain co-fluctuation amplitude is
correlated during movie-watching but not at rest ({{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}), suggesting that audiovisual stimuli may induce correlations in the timing of
events. However, the spatiotemporal structure of events in naturalistic stimuli was not
investigated further.

Here, we characterize this synchronization in the timing of events in greater detail with the
aim of contributing a deeper understanding of the potential drivers of events. As in {{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}, we find that the timing of events
synchronizes across participants watching the same movie. We replicate this finding using two
independently acquired, -processed, and -parcellated datasets, representing eight separate
movies (each movie consisting of a small number of movie scenes, or trailers). We analyze events
further, grouping them into three distinct categories: events that synchronize at the boundaries
between movies, those that synchronize within the body of a movie, and those that are
asynchronous. We focus further on boundary events, showing that they exhibit distinct overall
co-fluctuation amplitudes, co-fluctuation pattern, and temporal structure. We show that boundary
events1 are also underpinned by a distinct pattern of activity that involves visual processing,
attentional, and control systems. Events that synchronize during movies, however, are
characterized by co-fluctuation patterns that are time-locked to the movie stimulus.
Additionally, we found that subjects’ time-varying brain networks are most similar to one
another during these synchronous events.

Taken together, these results suggest a potential driver of one class of events, and offer a
more in-depth analysis of the others. Furthermore, our results suggest that the synchronization
of events is more broadly related to the phenomenon of synchronization in subjects’
brains at two different scales: the whole-brain co-fluctuation amplitude, and the edge-wise
pattern of co-fluctuation. Overall, our work opens up the potential for future studies to
identify the psychological and biological origins of this phenomenon of event synchronization in
brains.

## Results

Previous studies have identified brief, high-amplitude co-fluctuations in resting-state fMRI
({{cite key="b7" doi="10.1101/2021.03.12.435168" pmid="35192942" text="b7"}}; {{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}; {{cite key="b69" doi="10.1073/pnas.2109380118" pmid="34750261" text="b69"}}). The
origins of these “events” are unclear. In this section, we explore the
characteristics of these events in more detail using naturalistic stimuli (movie-watching) data
from the Human Connectome Project ({{cite key="b90" doi="10.1016/j.neuroimage.2013.05.041" pmid="23684880" text="b90"}}) and a second, independently acquired dataset ({{cite key="b17" doi="10.1016/j.neuroimage.2017.12.082" pmid="29288128" text="b17"}}). In the following sections, we describe results of these
analyses. Specifically, we show that events synchronize across subjects at certain parts of the
movie. We provide a tripartite classification scheme for the events that occur while subjects
watch movies, as follows. Synchronous boundary events1 occur at the end of movie scenes (and beginning of rest blocks). Synchronous movie
events2
occur during the movie, and asynchronous events3
do not synchronize across subjects. We show that boundary events1
exhibit reproducible and distinct spatiotemporal characteristics, as well as a unique activation
pattern, and finally we observe a strong positive relationship between the similarity of
time-locked co-fluctuation patterns and the propensity for those time-locked frames to involve
synchronous events.

## Events occur at the end of movie scenes

We first aimed to determine whether events synchronize during movie watching and, if so, when
in the movies these synchronous events occurred. To investigate this, we estimated edge time
series for every subject in every movie, calculated the co-fluctuation amplitude (root sum
square of all edges at every time point; RSS), and used a previously described algorithm to
detect event frames whose RSS exceeded that of a null distribution ({{cite key="b7" doi="10.1101/2021.03.12.435168" pmid="35192942" text="b7"}}). This resulted in an “event time
series” (Fig. 1a). Two of the authors (J.T. and
R.B.), without reference to event time series, then manually coded and hemodynamically
convolved a time series to indicate the frames at which each movie scene ended and rest blocks
began (Fig. 1b; see Methods for details on the structure
of this naturalistic data, and our coding protocol). Authors were blinded to brain data during
the coding procedure. We then “stacked” event time series and discovered an
alignment between frames when many subjects had events and the indices of movie scene endings
(Fig. 1c).

To confirm this observation statistically, we then performed several complementary tests.
First, we correlated this “event time series” with the time series of
hemodynamically convolved indices of movie scene endings (Fig.
1d). We found that event time series were correlated with the movie-scene endings
(Fig. 1e; mean correlation per movie
r=0.17±0.07,
r=0.18±0.08,
r=0.18±0.07,
r=0.16±0.08
respectively). When we averaged event time series across subjects to obtain a group-level and
pseudo-continuous estimate of event time series, we found that the fraction of subjects
exhibiting an event at any given instance was maximally correlated with movie-scene endings at
a lag of 5 seconds (Fig. 1f; correlation at lag:
r=0.35,
r=0.39,
r=0.39,
r=0.40
respectively, all *p*-values p<10−15).
This effect is also evident in the raw and unthresholded co-fluctuation amplitude (Fig. 1f; correlation with mean RSS across subjects at lag:
r=0.40,
r=0.45,
r=0.45,
r=0.48
respectively, all *p*-values p<10−15).
Finally, we found that these effects resolved to an increased probability of having an event at
a lag of 5 seconds from movie-scene endings (Fig. 1g;
probability of having an event Pr(E)=0.41;
compared with probability at other nearby time points; two-sample *t*-test
p<10−15).

We note that in a supplemental analysis we found this same effect with data where no global
signal regression was performed. In addition, we showed that this same effect is observed
across three different similarity metrics (Pearson correlation, Spearman correlation, and
normalized mutual information; Fig.
S4).

Importantly, this result was replicated in an independently collected, processed, and
parcellated data set. Instead of movie scenes, this data set presented participants with movie
trailers. J.T. and R.B. again manually coded and hemodynamically convolved movie trailer
endings, and compared these with the stacked event time series (Fig. S1a). We then computed the number of
events within a window of 10 seconds on either side of each movie trailer ending and compared
this with a null model where this window was circularly shifted 100 times. We found that there
were more events near movie trailer endings than should be expected by chance (Fig. S1b,c; *p*-values for
each movie: p=4.40×10−3,
p=1.25×10−5,
p=2.30×10−2,
p=1.26×10−2).
Note that the 10-second window was selected to include the peak lag of 5 seconds, but also was
broad enough to account for inter-individual differences in timing.

Taken together, these results suggest that the endings of movie scenes (or trailers)
correspond to time points when events are likely to occur in many subjects.

## Events synchronize within movie scenes

In the previous section, we demonstrated that the ends of movie scenes coincide with
high-amplitude co-fluctuations and are often categorized as events. It is unclear, however, if
synchronized co-fluctuations also occur *within* individual movies. Here, we
develop a statistical test to determine whether there are other points in time, specifically
during the movies, when events occur coincidentally across subjects.

To address this question, we calculated the group-averaged event time series by summing
across participant-level event time series. Each frame of this group time series indicated the
number of subjects exhibiting an event at that instant. To identify temporally coincident
events, we compared the observed group-averaged event time series with a null distribution
estimated using resting-state scans rather than movie-watching (Fig. 2a). In the resting data, because subjects’ fMRI BOLD timecourses are not
temporally locked to a movie stimulus, any observed synchronization is due to chance
fluctuations. We also created a null model by circularly shifting event time series while
subjects watched movies in order to maintain event number and relative timing while breaking
alignment with the movie stimulus. However, we ultimately chose the rest null model after
determining it was more conservative. That is, while both null models exhibited significantly
fewer events than the intact (unshifted) movie data, we observed a greater number of
inter-subject events using the resting-state null model than in the circularly shifted
movie-watching data (Fig. S9;
two-sample *t*-test p<10−15).

Comparing the observed event time series with the null distribution of subjects at rest, we
found evidence of synchronous events occurring, as expected, at movie boundaries (we refer to
these as “synchronous boundary events1”
or simply “boundary events1”);
but also within movie scenes (we refer to these as “synchronous movie
events2”
or “movie events2”;
we controlled for multiple comparisons by fixing the false discovery rate to
q=0.05,
padj=0.03).
We also defined a third category of time point—those for which the number of observed
events across subjects was consistent with or less than that of the null distribution (referred
to as “asynchronous events3”;
Fig. 2b).

## Boundary events1
exhibit reproducible and distinct spatiotemporal characteristics

Given this tripartite classification scheme, we asked whether the three event types exhibited
distinguishable characteristics. First, we tested whether boundary
events1
exhibited dissimilar amplitudes than the other types. We found that, on average, boundary
events1
had greater RSS than both movie and asynchronous events3
(Fig. 2c; two-sample *t*-test
p<10−15).

Next, we asked whether the whole-brain co-fluctuation patterns expressed during events were
dissimilar across event types. To do this, we calculated the similarity (bivariate linear
correlation) between all pairs of detected events. Then, we averaged these scores by subject
and event type. For every pair of subjects, this yielded three similarity scores—one per
event type (Fig. 2d,e). For a given event type (indicated
by the blocks shown in Fig. 2d), we compared within- and
between-event type similarity. Intuitively, this corresponds to comparing elements in the
diagonal blocks with the off-diagonal blocks. We found that “boundary events”
were more similar to other boundary events1
than to other event types (Fig. 2e; two-sample
*t*-test p<10−15),
suggesting that boundary events1
represent a distinct category of events, dissimilar from the other two, which are largely
indistinguishable from one another.

Given that boundary events1
were found to be similar to one another, we took the mean across boundary
events1
to approximate the general edge-wise co-fluctuation pattern during boundary
events1
(Fig. 2f). Notably, boundary
events1
displayed stronger co-fluctuation within many systems, specifically interactions of the central
visual system with salience and control networks (spin test, false discovery rate fixed at
q=0.05,
padj=1.73×10−4;
Fig. S5g).

We then examined the local temporal structure around events. Briefly, this involved
temporally aligning every instance of all event types to their respective peaks (Fig. 2g). We found, in agreement with the previous RSS
analysis, that at their peaks, event types were stratified based on their amplitudes, with
boundary events1
exhibiting greater RSS than the other event types. Interestingly, we also found off-peak
effects. That is, the frames before and after peaks exhibited a similar relationship,
suggesting that the frames immediately before and after boundary
events1
also exhibited greater RSS than other event types (searched 10 frames on either side of event
peak, two-sample *t*-test Bonferroni corrected padj=4.76×10−5
for all 21 frames).

Critically, all of these effects were directly replicated in a second dataset (Fig. S2). In addition, we found that the
mean co-fluctuation pattern for each event type also replicated (Fig. S3). We also found that
time-averaged FC is mostly driven by synchronous movie events2
in the Human Connectome Project data, and that this effect is likely due to synchronous movie
events2
containing more frames per scan than other event types (Fig. S8; two-sample *t*-test p<10−15)
but this result did not replicate in the Indiana University data set (Fig. S8e-g).

We also found evidence that the different event types contained different amounts of
individualized information. Specifically, we found that in aggregate asynchronous
events3
contained the most individualized information (Fig. S6a paired-sample *t*-test p<3.37×10−13).
On the other hand, when we considered individual frames, we found that boundary
events1
carry the most individualized information (Fig. S7; two-sample *t*-test p<10−15;
see Fig. S6 & S7 for more
information).

Collectively, these results suggest that timing of events and their synchronicity across
individuals shape their amplitude, co-fluctuation pattern, identifiability, and temporal
evolution.

## Activation patterns during boundary events

To this point, we have analyzed co-fluctuations, which are defined at the level of edges
(pairs of brain regions). While the calculation of edge-time series from activations is
straightforward, obtaining the activation pattern underpinning a given co-fluctuation matrix is
not. This is because every co-fluctuation matrix could have been generated by two different
patterns of activity that differ in their sign at every node. For example, the product of two
positively valued nodal activations yields a positive co-fluctuation. However, had the
activation amplitude been identical but negatively valued (a deactivation) we would still
obtain an identical co-fluctuation. Here, we investigate the activation patterns that underlie
co-fluctuations during events, focusing specifically on their configuration at movie
boundaries.

First, we identified brain regions whose activity significantly increased or decreased during
boundary events1
compared to all other time points using Pearson correlation (Fig.
3a,b; as many as 227 scans significant per region, Bonferroni corrected for number of
scans tested padj=8.77×10−5).
Interestingly, we found that these correlations were highly system-specific, with increased
activation among control b and salience/ventral attention b nodes and decreased activation in
central visual (spin test; Bonferroni corrected padj=2.90×10−3;
Fig. 3b & Fig. S10). We also expanded our activation analysis to include subcortical
and cerebellar regions of interest ({{cite key="b13" doi="10.1152/jn.00339.2011" pmid="21795627" text="b13"}}; {{cite key="b21" doi="10.1152/jn.00270.2012" pmid="22832566" text="b21"}}; {{cite key="b34" doi="10.1016/j.neuroimage.2012.01.021" pmid="22248573" text="b34"}}; {{cite key="b91" doi="10.1152/jn.00338.2011" pmid="21653723" text="b91"}}).
We found decreased activation in thalamic regions that are associated, based on their
functional connectivity, with cortical control networks (Fig.
3c,e). We also found changes in activation patterns among cerebellar regions,
specifically those associated with default mode, control, and dorsal attention networks (Fig. 3c,e; as many as 151 time series significant per region;
Bonferroni corrected for number of scans tested padj=8.77×10−5).

Importantly, we found that these correlation patterns were highly stable across individuals,
both at the level of cortex as well as at the level of the subcortex and cerebellum (Fig. 3d,e; mean correlation r=0.51±0.18,
compared against correlation patterns found when using randomly permuted boundary event
indices; p<0.05).

In summary, these results suggest that, although co-fluctuation patterns could, in principle,
arise from a degenerate set of activity patterns, in the case of boundary events, they are
underpinned by a single mode of activation and deactivation, involving a specific constellation
of brain systems and regions.

## Time-locked movie events2
exhibit distinct co-fluctuation patterns

To this point we have shown that movie boundaries tend to elicit high-amplitude
co-fluctuations that are synchronous across individuals and exhibit distinct spatiotemporal
characteristics that distinguish them from other types of events. On one hand, perhaps this is
to be expected; movie boundaries correspond to periods during the movie with similar
audiovisual features, for example, black or darkened screen and the absence of auditory
stimuli. However, we have largely overlooked synchronous events that occur within the context
of a single movie segment—the so-called “synchronous movie events.” In
this section, we take advantage of the repeated presentation of the same movie scene across
multiple scans to characterize the stable properties of synchronous and time-locked events that
occur within the same movie.

To address this question, we first extracted frames corresponding to the same movie scene
presented across four independent scans (a total of 516 viewings; Fig. 4a). Using the previously described algorithm, we detected synchronous events.
Briefly, this involved creating a null distribution for the percentage of subjects/viewings we
should expect to have events at the same time point by chance (using resting-state data, Fig. S9). This null distribution allows
us to statistically test whether a given percentage of subjects/viewings with events are
synchronizing more than we should expect by chance. Given that we were focusing on fMRI data
where subjects watched the *same* movie scene, there were no boundaries between
movie scenes. This meant that any events that were shown to be significantly synchronized
across subjects/viewings occurred *during* the movie scene and should be
considered movie events2.

In the event time series, three peaks stood out. These peaks corresponded to points in time
when many subjects exhibited an event (Fig. 4b), and many
subjects’ co-fluctuation patterns were highly similar (Fig. 4k) and some individuals who watched the movie scene four times exhibited events
upon each viewing (Fig. 4c). These three peaks
corresponded to specific parts of the movie scene involving a couple getting married, a
subsequent viewing of a young girl (presumably the daughter of the previously married couple),
and an email message (accompanied by a ringing sound indicating a message alert; Fig. 4n; for more on the content of the movies, see Fig. S12). We also created a video that
shows this movie scene alongside both the mean co-fluctuation pattern (across
subjects/viewings) and a plot of these peaks (see Supplementary Movie).

Next, we examined the co-fluctuation patterns during these three peaks (Fig. 4d,e,f). Interestingly, we found that these co-fluctuation patterns were
dissimilar to one another, driven by system-specific differences involving the dorsal attention
and temporo-parietal networks (Fig. 4g,h). We further
analyzed these co-fluctuation patterns to see if they were meaningfully distinct across
subjects. We performed the same analysis that we used in a previous section (to identify the
similarity of boundary events2
to one another) in order to identify if different instantiations of the same peak (from
different subjects, or viewings) were highly similar (Fig.
4l). We found that the co-fluctuation patterns of these three peaks could be reliably
distinguished from one another based on which peak they corresponded to (Fig. 4l,m; p<10−15).

Upon reflection, this pattern—wherein peaks were dissociable from one another based on
co-fluctuation patterns and event status—represents the tail of a more general
phenomenon in which inter-subject similarity is positively associated with both the percentage
of subjects/viewings with an event and the mean across subject co-fluctuation amplitude
(r=0.47,
p=8.81×10−6;
r=0.53,
p=2.64×10−7,
respectively; Fig. 4i,j). In other words, when subjects
align in terms of the *global* feature of co-fluctuation amplitude (or events),
they are also more likely to align in more *local* features found in the
specific co-fluctuation pattern. For this reason, the local features of the co-fluctuation
patterns at these three peaks are more likely to be similar across subjects given that these
peaks involved synchronization at the global scale of events.

Finally, we also identified an additional peak in the event time series where many subjects
synchronized. This peak occurred at a part of the movie where a couple was embracing for a
kiss. Additionally, during this peak, co-fluctuation patterns were similar (Fig. 4k) across viewings. Interestingly however, subjects were
not as likely to have an event when watching this movie scene multiple times (Fig. 4c).

We note that although previous studies have shown that viewing movies multiple times can
result in an anticipation effect wherein regional neural signals temporally shift to earlier
time points (e.g. {{cite key="b55" doi="10.7554/elife.64972" pmid="33884953" text="b55"}}), we did not
find this same effect with global measures like RSS amplitude or events (Fig. S11).

In summary, these results posit a link between the similarity of co-fluctuation patterns
across subjects and the propensity for those patterns to occur synchronously across
individuals. Further, it reveals repeatable, fine-scale, and spatiotemporally dissociable event
structure within movie scenes.

## Discussion

Previous studies have shown that spontaneous resting-state fMRI data exhibited
“events”—brief, high-amplitude, and network-level co-fluctuations. The
drivers of events remain unclear. Here, we investigate this question using data acquired while
subjects passively viewed movie scenes (or trailers) in the scanner. We find evidence for three
types of events: boundary events1,
movie events2,
and asynchronous events3.
We show that boundary events1
are likely to occur across subjects during the boundaries between sequential movie scenes (or
trailers). Further, we show that these boundary events1
are of greater amplitude than non-boundary events, exhibit similar co-fluctuation patterns
across subjects, and follow distinct temporal trajectories. Interestingly, boundary
events1
also carry the most subject-specific information of any event type when considered individually
although asynchronous events3
carry more subject-specific information when sub-sampled to generate FC per event types (by
taking mean of a sample of events for each type). At the nodal level, boundary
events1
are underpinned by a distinct pattern of activity, corresponding to deactivation of visual areas
and the activation of control and ventral attention networks. In addition to showing that
boundary events1
are distinct from other event types in many of their features, we show that movie
events2
(synchronous events that occur during the movie) share features that are time-locked to the
movies that subjects are watching. That is, when a movie scene elicits an event in many
subjects, the whole-brain co-fluctuation patterns of these subjects tend to be similar.
Additionally, we found that this specific pattern is a feature of a more general phenomenon
wherein inter-subject synchrony in events is associated with higher inter-subject similarity in
co-fluctuation patterns.

## Movie boundaries reliably elicit high-amplitude co-fluctuations

Events explain a large fraction of variance in static FC and can improve subject
identification and brain-behavior correlations ({{cite key="b28" doi="10.1093/cercor/bhac214" pmid="35690591" text="b28"}}; {{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}). They are
individualized ({{cite key="b7" doi="10.1101/2021.03.12.435168" pmid="35192942" text="b7"}}), are correlated
with quotidian variability in hormones across the menstrual cycle ({{cite key="b40" doi="10.1101/2021.07.29.453892" pmid="37781152" text="b40"}}), can be used to distinguish healthy controls
from individuals with autism ({{cite key="b29" doi="10.1101/2021.07.01.450812" pmid="36031181" text="b29"}}),
and can arise spontaneously in networks whose underlying anatomical structure is modular ({{cite key="b69" doi="10.1073/pnas.2109380118" pmid="34750261" text="b69"}}). However, the timing of events—why
they occur when they do—is not understood. Resting-state datasets—the focus of
most previous edge time series papers—are poorly suited for addressing this question;
the unconstrained nature of rest and the absence of any temporal correlations across
participants makes it difficult to establish possible event drivers.

Here, we leverage naturalistic movie-watching data ({{cite key="b86" doi="10.1016/j.tics.2019.05.004" pmid="31257145" text="b86"}}), ({{cite key="b32" doi="10.1016/j.tics.2021.09.005" pmid="34625348" text="b32"}}; {{cite key="b62" doi="10.1016/j.neuroimage.2012.01.009" pmid="22245643" text="b62"}}) to begin addressing this question. We find evidence
that, while events occur at all times during movies, they reliably and synchronously occur at
the end of movie scenes. This observation is consistent with several recent studies, which link
activations and inter-subject synchronization at the boundaries of movies to memory ({{cite key="b42" doi="10.1101/2022.06.13.495935" pmid="37248340" text="b42"}}; {{cite key="b56" doi="10.7554/elife.73693" pmid="35635753" text="b56"}}; {{cite key="b63" doi="10.7554/elife.70445" pmid="35393941" text="b63"}}), attention processes ({{cite key="b58" doi="10.1101/2022.06.07.495088" pmid="37285265" text="b58"}}), general cognition ({{cite key="b73" doi="10.1101/2022.03.14.483878" pmid="39510071" text="b73"}}),
and narrative comprehension generally ({{cite key="b5" doi="10.1523/jneurosci.0251-18.2018" pmid="30249790" text="b5"}}; {{cite key="b37" doi="10.7554/elife.77430" pmid="36111671" text="b37"}}; {{cite key="b63" doi="10.7554/elife.70445" pmid="35393941" text="b63"}}; {{cite key="b82" doi="10.3758/bf03213801" pmid="10790977" text="b82"}}; {{cite key="b87" doi="10.1111/j.1467-9280.2007.01920.x" pmid="17576286" text="b87"}}).

Much of the relevant research here is related to the event segmentation theory ({{cite key="b51" doi="10.1016/j.tics.2007.11.004" pmid="18178125" text="b51"}}). It is especially important to
clarify the similarities and dissimilarities between our work and this research because the
term “events” means different things for edge-centric analyses like ours ({{cite key="b10" doi="10.1016/j.neuroimage.2022.118993" pmid="35192942" text="b10"}}; {{cite key="b8" doi="10.1101/2022.03.06.483045" pmid="37781150" text="b8"}}; {{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}})
than it does for the event segmentation theory. In edge-centric work like our own, the term
“events” refers to a set of moments when many regions of the brain co-fluctuate.
In contrast, in the event segmentation theory, the term “events” refers to
perceptually defined chunks of experience. This research often focuses on the moments when one
perceptually defined chunk of experience transitions to another perceptually defined chunk of
experience.

Why these edge-centric events reliably occur at the boundaries of movie scenes remains
unclear. One possibility is that boundary events1
serve as brain-based markers for the discretization of experience ({{cite key="b53" doi="10.1080/15298868.2017.1308878" text="b53"}}; {{cite key="b64" doi="10.1037/h0043158" pmid="13310704" text="b64"}}). That is, that boundary events1
signify the ending of one subjectively and perceptually defined segment and the beginning of
another ({{cite key="b51" doi="10.1016/j.tics.2007.11.004" pmid="18178125" text="b51"}}; {{cite key="b79" doi="10.1016/j.cognition.2013.07.002" pmid="23942350" text="b79"}}; {{cite key="b83" doi="10.1111/tops.12505" pmid="32459391" text="b83"}}). In this way, and purely by coincidence, edge-centric
“events” and the “events” of the event segmentation theory might be
related. If so, this adds to the literature on the event segmentation theory by showing that
these boundaries between perceptually defined events might also share features of edge-centric
events, for example, accounting for more of the variance in static functional connectivity.

Indeed, the replication of our main results might support this connection. In the main
dataset, movie boundaries occur with a 20 second block of rest, but in the replication dataset
the boundaries do not contain a resting block. Interestingly, we find that the events
associated with the boundaries with the resting block occur at a 5 second offset from the end
of the movie scene, whereas the events associated with the instantaneous boundaries (with no
rest block) do not display this offset. This might suggest that when there is not an immediate
change in the subject of the perceptually defined segment, these events are slightly delayed
because the perceptual boundary can be defined more loosely. Although appealing, directly
testing this hypothesis necessitates the collection of additional data to confirm that movie
boundaries align with participants’ subjectively defined segment boundaries ({{cite key="b47" doi="10.1016/j.isci.2022.103902" pmid="35252809" text="b47"}}).

Another possibility is that synchronous events arise from perturbations to a dynamical
system. Many studies have shown that the temporal evolution of brain activity can be modeled as
a dynamical system. If these systems are broadly similar across individuals, we might expect
that driving them with the same time-varying inputs (audiovisual stimuli) will yield similar
response profiles. This partially explains inter-subject correlations during naturalistic
paradigms. We can speculate that the ends of movies, which are often typified by lower levels
of luminance and sound volume, represent particularly evocative or arousing stimuli so that the
shared response is brain-wide and initiates an event. Indeed, previous studies have shown that
state of arousal is a powerful modulator of brain activity ({{cite key="b19" doi="10.1073/pnas.1520613113" pmid="27051064" text="b19"}}; {{cite key="b39" doi="10.1016/j.neuroimage.2022.119424" pmid="35781079" text="b39"}}) and connectivity ({{cite key="b2" doi="10.1093/cercor/bhs352" pmid="23146964" text="b2"}}; {{cite key="b57" doi="10.1016/j.neuron.2022.03.034" pmid="35443153" text="b57"}}), suggesting that it may also play a
role in event induction and should be investigated further in future studies.

We note that these hypotheses—experience segmentation and perturbations to dynamical
systems—represent only two possible explanations for boundary
events1
and are, themselves, not mutually exclusive. Additionally, we note that while movie scene
boundaries are factors that explain some synchronous high-amplitude co-fluctuations, we also
observe synchronous events at other points within movies. The underlying mechanisms that
support “movie events” may be similar to boundary events, although stimuli during
the movie are much richer and complex ({{cite key="b44" doi="10.1016/j.tics.2009.10.011" pmid="20004608" text="b44"}}). Future studies should focus on linking this second category of events with other
features, for example, movie annotations or eye-tracking data as a proxy for arousal.

Finally, the co-fluctuation patterns during these synchronous boundary
events1
were found to exhibit similarity to one another both within the main dataset (Fig. 2d) as well as between the main dataset and the
replication dataset (Fig. S2e,f
& Fig. S3). The main features
of these co-fluctuation patterns involved increased edge strength between the central visual
system and control systems (a & b). We found that underlying this co-fluctuation pattern
was a distinct pattern of activation involving the activation of control systems and the
de-activation of visual systems (Fig.
S10a,b) as well as the de-activation of thalamic regions alongside the activation and
de-activation of different cerebellar regions (Fig. 3c).

The de-activation of visual systems at the end of movie scenes is easy to explain by changes
in the luminance accompanying many of the movie scene/trailer endings where the screen would
often darken. However, the consistent activation of control systems and cerebellar systems,
alongside de-activation of thalamic and other cerebellar regions, is less easy to explain by
low-level sensory features of the movie stimuli. Perhaps these regions are involved in the
discretization of experience into distinct segments theorized by the event segmentation theory
({{cite key="b51" doi="10.1016/j.tics.2007.11.004" pmid="18178125" text="b51"}}). Indeed, past studies have
shown increased activation in the posterior cingulate and precuneus at perceived event
boundaries ({{cite key="b87" doi="10.1111/j.1467-9280.2007.01920.x" pmid="17576286" text="b87"}}), and both of these
regions are members of the control system that were activated in response to these boundaries
in our data. Although subcortical systems like the locus coeruleus have been implicated in the
reset of these perceptual segments ({{cite key="b92" doi="10.1037/0033-2909.133.2.273" pmid="17338600" text="b92"}}),
the implication of thalamic and cerebellar contributions to this process is less well explored.
Future studies should explore the role of thalamic and cerebellar contributions to this process
more directly.

## Inter-subject synchronization and events

Numerous previous studies have utilized inter-subject synchronization in brain activity to
examine the roles of various brain regions in comprehending movies ({{cite key="b20" doi="10.1093/cercor/bhn003" pmid="18267952" text="b20"}}; {{cite key="b44" doi="10.1016/j.tics.2009.10.011" pmid="20004608" text="b44"}}, {{cite key="b45" doi="10.1126/science.1089506" pmid="15016991" text="b45"}}; {{cite key="b84" doi="10.1038/ncomms12141" pmid="27424918" text="b84"}}). In this research, we employ an innovative edge-centric method
({{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}) that maintains the native
temporal resolution of any time series to detect time-varying brain networks during
movie-watching. This technique is known to emphasize “events,” or high-amplitude
co-fluctuations, which manifest as spikes in brain-wide edge amplitude. Consequently, these
instances may signify substantial communication events throughout the brain.

Although these events are determined by the statistical properties of an individual
subject’s brain, we discovered that all subjects’ brain networks exhibit the
greatest similarity during *events* while viewing movies. In consequence,
subjects not only synchronize in terms of their coarsely defined whole-brain edge amplitude,
but they also synchronize in the fluctuating strength of inter-regional connectivity.
Importantly, this synchronized pattern of inter-regional connectivity (co-fluctuation pattern)
is time-locked to the movie-stimulus, suggesting that these patterns reflect brain processing
of the ongoing movie. Taken together, these results suggest that the phenomenon of brain
synchronization at the whole-brain level during naturalistic viewing is generally connected to
the occurrence of events.

## Event timing is not explained by sampling variability

Several studies have suggested that events arise not from any neurocognitively meaningful
mechanism, but simply from sampling variability around a fixed correlation structure ({{cite key="b52" doi="10.1016/j.neuroimage.2022.119476" pmid="35842100" text="b52"}}; {{cite key="b65" doi="10.1038/s41467-022-29775-7" pmid="35577769" text="b65"}}). That is, given a static FC matrix, nodal and edge time series
must have a specific set of properties, including events. This is an important concern, and one
that echoes other ongoing and unresolved debates in the network and cognitive neuroscience
literature ({{cite key="b54" doi="10.1093/cercor/bhw265" pmid="27591147" text="b54"}}; {{cite key="b59" doi="10.1016/j.neuroimage.2017.09.012" pmid="28916180" text="b59"}}; {{cite key="b61" doi="10.1162/netn_a_00116" pmid="32043043" text="b61"}}).

Our results speak directly to this controversy. Specifically, if events arise only due to
stochastic fluctuations, then their occurrences should be independent and uncorrelated across
individuals. However, we find that this is not the case and that, in line with previous studies
({{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}), the timing of events within a
scan session is correlated across individuals. These events cannot obviously be attributed to
“rest blocks” that are interspersed between movie scenes, as we also find
evidence of correlated events within movies.

These observations contribute to and enrich the ongoing dialogue surrounding exactly what
features of brain networks are stationary *versus* non-stationary. Future
studies—both empirical and *in silico*—should continue to
investigate these and related questions.

## Future directions

There are several ways that the results of this study could be extended in the future. For
instance, we examined naturalistic stimuli (passive movie-watching). We found robust evidence
of inter-subject correlations, specifically the timing of events, both during and at the end of
movie scenes. While it is clear that subjects synchronize events, the precise causes remain
unclear. One way to gain insight into these causes involves leveraging the movie annotations
that accompany the imaging data. That is, to link the timing of events, synchronized or
otherwise, to the timing of particularly salient features (e.g. objects and actions) occurring
in the movie ({{cite key="b43" doi="10.1038/sdata.2014.3" pmid="25977761" text="b43"}}). Additionally, future
studies with more specified and explicit task design could also be performed to adjudicate
between competing hypotheses about the origins of events. For example, online experience
sampling during acquisition could be used to better understand the subjective experiences that
co-occur with events ({{cite key="b50" doi="10.1038/s41467-021-22027-0" pmid="33741956" text="b50"}}).

Another way to extend these results would be to examine multi-modal recordings made at,
potentially, faster timescales, for example, scalp or intracranial EEG or MEG ({{cite key="b11" doi="10.1038/s41551-019-0404-5" pmid="31133741" text="b11"}}; {{cite key="b22" doi="10.1523/jneurosci.5669-11.2012" pmid="22357854" text="b22"}}; {{cite key="b81" doi="10.1073/pnas.2006436118" pmid="33495341" text="b81"}}). Our work here, and
related studies, has focused almost exclusively on fMRI data. However, fMRI has a number of
known limitations, most notably it exhibits relatively poor temporal resolution, which may
obscure rapidly occurring neural processes, for example, fine-grained temporal structure that
occurs just prior to or following an event ({{cite key="b1" doi="10.1016/j.neuroimage.2019.01.076" pmid="30753928" text="b1"}}; {{cite key="b33" doi="10.1016/j.neuron.2009.11.001" pmid="19945397" text="b33"}}; {{cite key="b49" doi="10.1101/2021.06.04.446948" pmid="36724223" text="b49"}}). Future studies should investigate inter-synchrony
of events using imaging modalities that are acquired at faster rates.

Here, we focus on empirical recordings. However, recent studies have shown that events can be
observed in synthetic data generated by dynamic models ({{cite key="b69" doi="10.1073/pnas.2109380118" pmid="34750261" text="b69"}}). This opens up several avenues for future work, including artificially
“stimulating” *in silico* brains to induce events and, if we have
two independent simulations, assessing whether simultaneous stimulation leads them to
synchronize ({{cite key="b75" doi="10.1089/brain.2012.0120" pmid="23442172" text="b75"}}). The simulation-based
analyses also make it possible to investigate and test related hypotheses using data from
non-human subjects, for example, macaque ({{cite key="b66" doi="10.1073/pnas.1305062110" pmid="23924609" text="b66"}}).

One of our key findings was that events are temporally coincident during movie-watching and
especially near the boundaries between movie trailers. However, participants consistently
exhibit events throughout the scan, even if the timing is not coincident with other
individuals. What are the origins of these “asynchronous events?” One possibility
is that they reflect an intrinsic mode of rest that is decoupled from the ongoing task/movie
stimuli ({{cite key="b24" doi="10.1016/j.neuron.2014.05.014" pmid="24991964" text="b24"}}). Future studies, likely with
dedicated experimentation, are needed to clarify the distinction between asynchronous and
synchronous events.

Another noteworthy point concerns how events were defined. Here, a time point was considered
an event if global—that is, whole-brain—co-fluctuations exceeded a statistical
criterion. We found that these global events reliably occurred during movie boundaries, which
correspond to large shifts in movie content. Future studies should investigate locally defined
events—for example, at the level of brain systems—which may be linked to more
subtle variation in movie features.

Finally, while we find evidence of synchronous events, we note that synchronization does not
imply that all subjects experienced an event at the same moment (just that a sufficiently large
number did). An important open question is whether those subjects that did not experience an
event are distinguished from their peers along other dimensions as well, for example,
cognitive, clinical, demographic profiles. For example, perhaps subjects that experienced an
event have better recall of related movie scenes than subjects that did not.

## Limitations

There are several limitations of the current study. One notable issue is the use of fMRI data
to infer brain activity. Functional imaging data are fundamentally an indirect (and slow)
measure of the hemodynamic response to population-level activity. Follow-up studies should aim
to reproduce these results using more direct assessments of activity, for example, intracranial
EEG.

Additionally, there are several limitations associated with the movie data themselves. The
first concerns the subjectivity with which individuals experience the movie stimuli. While the
stimuli are identical across individuals, their experiences may not be, for example,
participants may attend to different movie features at the same time point or draw on their
personal history, leading to dissimilar experience. Without subjective post-scan reports or
incorporation of additional data modalities, for example, eye-tracking, it remains challenging
to uncover the drivers of synchronized events.

Furthermore, it is important to clarify that while previous studies have primarily focused on
events during the resting-state, we focus here on events detected during passive
movie-watching. While the statistical approach used to detect periods of high-amplitude
co-fluctuations is identical, it remains unclear whether resting and movie events2
share common neurocognitive underpinnings. Future studies should investigate their differences
and commonalities in more detail.

For instance, while past studies have shown that events during the resting-state can be
divided into distinct clusters based on the spatial similarity of their co-fluctuation patterns
({{cite key="b10" doi="10.1016/j.neuroimage.2022.118993" pmid="35192942" text="b10"}}; {{cite key="b8" doi="10.1101/2022.03.06.483045" pmid="37781150" text="b8"}}; {{cite key="b40" doi="10.1101/2021.07.29.453892" pmid="37781152" text="b40"}}; {{cite key="b72" doi="10.1101/2023.05.17.538593" pmid="38267534" text="b72"}}), here we cluster
events into types based on their timing during movie-watching and show that this partitioning
divides the events into types that show a moderate within-type preference in the spatial
similarity of their co-fluctuation patterns. However, if we were to cluster events during
movie-watching based on spatial similarity and not when they occurred in the movie, it might be
the case that we could uncover greater diversity in terms of their spatial similarity. Future
work should explore this possibility directly.

We also note that although we found a strong positive correlation between global
synchronization in events (or RSS amplitude) and local synchronization in co-fluctuation
patterns, there were notably exceptions to this pattern. For example, although the percentage
of viewings where a subject had an event during the kiss (Fig.
4b, 35%) is less than when the email message comes (Fig.
4b, 50%), the inter-viewing similarity of co-fluctuation patterns is higher for the
kiss (Fig. 4k, mean *r* = 0.15) than for
the email message (Fig. 4k, mean *r* =
0.1). However, it is unclear whether or not this variability in the linear relationship between
the global synchronization (events) and local synchronization (co-fluctuation patterns) is
meaningful or is primarily driven by noise.

Lastly, there remain challenges related to data processing and analysis. Specifically, the
procedures for disambiguating activations (first-order effects) from co-fluctuations
(second-order effects) during movie-watching are not well defined. In blocked or event-related
task design, regressors can be constructed to orthogonalize time series with respect to
activations ({{cite key="b25" doi="10.1016/j.neuroimage.2018.12.054" pmid="30597260" text="b25"}}), making it possible to
effectively remove activations as confounds prior to estimating connectivity or
co-fluctuations. However, with movie-watching data, stimuli are presented in a naturalistic
way, meaning that many stimuli overlap and co-occur, for example, the presence of a face is
often correlated with speech, making it difficult to control for all possible stimuli.
Moreover, the stimuli are presented in a continuous stream, similarly making it difficult to
construct appropriate regressors. This remains an active and contentious area of research.
Future methodological studies will address this potential issue. One particular concern unique
to our findings is the presence of “rest blocks” in the HCP dataset. An
alternative interpretation of our results is that because the transition from a “movie
state” to “rest state” is accompanied by a short pause, it is the pause
itself that induces a non-stationarity in the activations, yielding a boundary event.

## Conclusion

In conclusion, this study represents an analysis of the synchronization of high-amplitude
co-fluctuations, or “events,” while participants are watching the same movie in
two separately collected, processed, and parcellated data sets. Our analysis suggests that
events during movie-watching can be divided into three categories based upon their
synchronization. Synchronous boundary events1
occur at the end of movie scenes, or trailers, and are distinct from the other event types in
overall co-fluctuation pattern, amplitude, and temporal structure, as well as carrying the most
subject-specific information at the level of individual frames. Synchronous movie
events2
occur during the movie and their time-locked co-fluctuation patterns are highly similar across
subjects. In fact, we found a general relationship between the degree of event synchronization
across subjects and the across-subject similarity in co-fluctuation pattern. These two types of
synchronous events suggest that events can be elicited by environmental stimuli in a similar
manner across subjects. Asynchronous events3
also occur throughout the movie, suggesting an individualized element to the inducement of
events by movies. Indeed, when considered together, asynchronous events3
also carry the most individualized information about subjects.

## Materials and Methods

## Human Connectome Project data

The Human Connectome Project (HCP) 7 T dataset ({{cite key="b90" doi="10.1016/j.neuroimage.2013.05.041" pmid="23684880" text="b90"}}) consists of structural magnetic resonance imaging (T1w), resting state
functional magnetic resonance imaging (rsfMRI) data, and movie watching functional magnetic
resonance imaging (mwfMRI) from 184 adult subjects. These subjects are a subset of a larger
cohort of approximately 1200 subjects additionally scanned at 3 T. Subjects’ 7 T fMRI
data were collected during four scan sessions over the course of two or three days at the
Center for Magnetic Resonance Research at the University of Minnesota. Subjects’ 3 T T1w
data were collected at Washington University in St. Louis. The study was approved by the
Washington University Institutional Review Board, and informed consent was obtained from all
subjects.

## Demographics

We analyzed MRI data collected from Ns=129
subjects (77 female, 52 male), after excluding subjects with poor-quality data. Upon defining
each spike as relative framewise displacement of at least 0.25 mm, we excluded subjects who
fulfill at least 1 of the following criteria: greater than 15% of
time points spike, average framewise displacement greater than 0.2 mm; contains any spikes
larger than 5 mm. Following this filter, subjects who contained all four scans were retained.
At the time of their first scan, the average subject age was 29.36±3.36
years, with a range from 22−36.
70 of these subjects were monozygotic twins, 57 where non-monozygotic twins, and 2 were not
twins.

## MRI acquisition and processing

A comprehensive description of the imaging parameters and image preprocessing can be found in
{{cite key="b38" doi="10.1016/j.neuroimage.2013.04.127" pmid="23668970" text="b38"}} and in HCP’s online
documentation (https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release).
T1w were collected on a 3 T Siemens Connectome Skyra scanner with a 32-channel head coil.
Subjects underwent two T1-weighted structural scans, which were averaged for each subject (TR =
2400 ms, TE = 2.14 ms, flip angle = 8°, 0.7 mm isotropic voxel resolution). fMRI were
collected on a 7 T Siemens Magnetom scanner with a 32-channel head coil. All 7 T fMRI data was
acquired with a gradient-echo planar imaging sequence (TR = 1000 ms, TE = 22.2 ms, flip angle =
45∘, 1.6 mm isotropic voxel
resolution, multi-band factor = 5, image acceleration factor = 2, partial Fourier sample = 7/8,
echo spacing = 0.64 ms, bandwidth = 1924 Hz/Px). Four resting-state data runs were collected,
each lasting 15 minutes (frames = 900), with eyes open and instructions to fixate on a cross.
Four movie-watching data runs were collected, each lasting approximately 15 minutes (frames =
921, 918, 915, 901), with subjects passively viewing visual and audio presentations of movie
scenes. Movies consisted of both freely available independent films covered by Creative Commons
licensing and Hollywood movies prepared for analysis ({{cite key="b27" doi="10.1037/a0027737" pmid="22449126" text="b27"}}). For both resting-state and movie-watching data, two runs were acquired
with posterior-to-anterior phase encoding direction and two runs were acquired with
anterior-to-posterior phase encoding direction.

Structural and functional images were minimally preprocessed according to the description
provided in {{cite key="b38" doi="10.1016/j.neuroimage.2013.04.127" pmid="23668970" text="b38"}}. 7 T fMRI images were
downloaded after correction and reprocessing announced by the HCP consortium in April, 2018.
Briefly, T1w images were aligned to MNI space before undergoing FreeSurfer’s (version
5.3) cortical reconstruction workflow. fMRI images were corrected for gradient distortion,
susceptibility distortion, and motion, and then aligned to the corresponding T1w with one
spline interpolation step. This volume was further corrected for intensity bias and normalized
to a mean of 10000. This volume was then projected to the 2 mm *32k_fs_LR* mesh,
excluding outliers, and aligned to a common space using a multi-modal surface registration
({{cite key="b76" doi="10.1016/j.neuroimage.2014.05.069" pmid="24939340" text="b76"}}). The resultant cifti
file for each HCP subject used in this study followed the file naming pattern:

*_Atlas_MSMAll_hp2000_clean.dtseries.nii. Resting-state and moving-watching fMRI images were
nuisance regressed in the same manner. Each minimally preprocessed fMRI was linearly detrended,
band-pass filtered (0.008–0.25 Hz), confound regressed, and standardized using
Nilearn’s signal.clean function, which removes confounds orthogonally to the temporal
filters. The confound regression strategy included six motion estimates, mean signal from a
white matter, cerebrospinal fluid, and whole-brain mask, derivatives of these previous nine
regressors, and squares of these 18 terms. Spike regressors were not applied. Following these
preprocessing operations, the mean signal was taken at each time frame for each node, as
defined by the Schaefer 400 parcellation ({{cite key="b80" doi="10.1093/cercor/bhx179" pmid="28981612" text="b80"}}) in *32k_fs_LR* space.

## Indiana University data

## Demographics

We analyzed MRI data collected from Ns=29
subjects (5 female, 24 male; 25 were right-handed). This cohort was male-dominant, as subjects
were intended to serve as controls for a study in autism spectrum disorder, which is more
common in men than women. At the time of their first scan, the average subject age was
24.9±4.7
years.

## MRI acquisition and processing

MRI images were acquired using a 3 T whole-body MRI system (Magnetom Tim Trio, Siemens
Medical Solutions, Natick, MA) with a 32-channel head receive array. Both raw and
prescan-normalized images were acquired; raw images were used at all preprocessing stages and
in all analyses unless specifically noted. During functional scans, T2*-weighted multiband
echo planar imaging (EPI) data were acquired using the following parameters: TR/TE = 813/28
ms; 1200 vol; flip angle = 60°; 3.4 mm isotropic voxels; 42 slices acquired with
interleaved order covering the whole brain; multi-band acceleration factor of 3. Preceding the
first functional scan, gradient-echo EPI images were acquired in opposite phase-encoding
directions (10 images each with P-A and A-P phase encoding) with identical geometry to the EPI
data (TR/TE = 1175/39.2 ms, flip angle = 60°) to be used to generate a fieldmap to
correct EPI distortions, similar to the approach used by the Human Connectome Project ({{cite key="b85" doi="10.1016/j.neuroimage.2013.05.039" pmid="23702415" text="b85"}}). High-resolution T1-weighted images of
the whole brain (MPRAGE, 0.7 mm isotropic voxel size; TR/TE/TI = 2499/2.3/1000 ms) were
acquired as anatomical references.

All functional data were processed according to an in-house pipeline using FEAT (v6.00) and
MELODIC (v3.14) within FSL (v. 5.0.9; FMRIB’s Software Library, www.fmrib.ox.ac.uk/fsl), Advanced
Normalization Tools (ANTs; v2.1.0) ({{cite key="b3" doi="10.1016/j.neuroimage.2010.09.025" pmid="20851191" text="b3"}}), and Matlab_R2014b. This pipeline was identical to the **GLM + MGTR**
procedure described in {{cite key="b17" doi="10.1016/j.neuroimage.2017.12.082" pmid="29288128" text="b17"}}.

In more detail, individual anatomical images were bias-corrected and skull-stripped using
ANTs, and segmented into gray matter, white matter, and CSF partial volume estimates using FSL
FAST. A midspace template was constructed using ANTs’
*buildtemplateparallel* and subsequently skull-stripped. Composite (affine and
diffeomorphic) transforms warping each individual anatomical image to this midspace template,
and warping the midspace template to the Montreal Neurological Institute MNI152 1 mm reference
template, were obtained using ANTs.

For each functional run, the first five volumes (≈4 seconds) were discarded to minimize
magnetization equilibration effects. Framewise displacement traces for this raw (trimmed) data
were computed using *fsl_motion_outliers*. Following ({{cite key="b15" doi="10.1089/brain.2016.0435" pmid="27571276" text="b15"}}; {{cite key="b17" doi="10.1016/j.neuroimage.2017.12.082" pmid="29288128" text="b17"}}), we performed FIX followed by mean cortical signal regression. This
procedure included rigid-body motion correction, fieldmap-based geometric distortion
correction, and non-brain removal (but not slice-timing correction due to fast TR ({{cite key="b85" doi="10.1016/j.neuroimage.2013.05.039" pmid="23702415" text="b85"}})). Preprocessing included weak high-pass
temporal filtering (>2000 seconds FWHM) to remove slow drifts
({{cite key="b85" doi="10.1016/j.neuroimage.2013.05.039" pmid="23702415" text="b85"}}) and no spatial smoothing.
Off-resonance geometric distortions in EPI data were corrected using a fieldmap derived from
two gradient-echo EPI images collected in opposite phase-encoding directions
(posterior-anterior and anterior-posterior) using FSL topup.

We then used FSL-FIX ({{cite key="b78" doi="10.1016/j.neuroimage.2013.11.046" pmid="24389422" text="b78"}})
to regress out independent components classified as noise using a classifier trained on
independent but similar data and validated on hand-classified functional runs. The residuals
were regarded as “cleaned” data. Finally, we regressed out the mean cortical
signal (mean BOLD signal across gray matter partial volume estimate obtained from FSL FAST).
All analyses were carried out on these data, which were registered to subjects’
skull-stripped T1-weighted anatomical imaging using Boundary-Based Registration (BBR) with
*epi_reg* within FSL. Subjects’ functional images were then transformed
to the MNI152 reference in a single step, using ANTS to apply a concatenation of the affine
transformation matrix with the composite (affine + diffeomorphic) transforms between a
subject’s anatomical image, the midspace template, and the MNI152 reference. Prior to
network analysis, we extracted mean regional time series from regions of interest defined as
sub-divisions of the 17-system parcellation reported in {{cite key="b91" doi="10.1152/jn.00338.2011" pmid="21653723" text="b91"}} and used previously ({{cite key="b9" doi="10.1016/j.neuroimage.2014.07.067" pmid="25109530" text="b9"}}, {{cite key="b12" doi="10.48550/arXiv.1510.08045" text="b12"}}; {{cite key="b16" doi="10.1523/jneurosci.5182-14.2015" pmid="25855192" text="b16"}}). Wakefulness during movie and rest scans was monitored in real
time using an eye tracking camera (Eyelink 1000).

## Naturalistic stimuli and coding boundaries

## Human Connectome Project data

Movies consisted of concatenated movie scenes with 20 second blocks of rest between them.
The movies scenes were sourced from both freely available independent films covered by
Creative Commons licensing and Hollywood movies prepared for analysis ({{cite key="b27" doi="10.1037/a0027737" pmid="22449126" text="b27"}}).

Both J.C.T. and R.F.B. manually coded the boundaries between the end of movie scenes and
the beginning of rest blocks and confirmed consistency across codings. Additionally, J.C.T.
confirmed that these codings aligned with the end of movie scenes and the beginning of rest
blocks using the RGB values from a digitized version of the movies. The movie screen during
rest blocks, on average, contains more black pixels (See Fig.
1b, e.g.). By indexing the number of black pixels and overlaying the coded
boundaries, J.C.T. found an alignment between the beginning of rest blocks (where the number
of black pixels increased) and coded boundaries.

## Indiana University data

All movies were obtained from Vimeo (https://vimeo.com). They were selected based on multiple criteria. First, to ensure
that movie trailers represented novel stimuli, we excluded any movie that had a wide
theatrical release. Secondly, we excluded movies with potentially objectionable content
including nudity, swearing, drug use, etc. Lastly, we excluded movies with intentionally
startling events that could lead to excessive in-scanner movement.

Each trailer lasted between 45 and 285 seconds (approximately 1 to 5 minutes). Each movie
scan comprised between four and six trailers with genres that included documentaries, dramas,
comedies, sports, mystery, and adventure (see Table S1 for more details). Both J.C.T. and R.F.B. manually coded the
boundaries between trailers and confirmed consistency across codings.

## Functional connectivity

Functional connectivity (FC) measures the statistical dependence between the activity of
distinct neural elements. In the modeling of macroscale brain networks with fMRI data, this
usually means computing the Pearson correlation of brain regions’ activity time series.
To calculate FC for regions i and j, then, we first standardize their time
series and represent them as z-scores. We denote the z-scored time series of region
i as
zi=[zi(1),…,zi(T)],
where T is
the number of samples. The Pearson correlation is then calculated as:

(1)rij=1T−1∑t=1Tzi(t)⋅zj(t).In other words, the correlation is equal to the temporal average of two regions’
co-fluctuation.

## Edge time series

We analyzed edge time series data. Edge time series can be viewed as a temporal
decomposition of a correlation (functional connection) into its framewise contributions. Note
that Pearson correlation is calculated as rx,y=1T−1∑tzx(t)⋅zy(t),
where T is
the number of samples and zx(t)=x−μxσx
is the z-scored transformation of the time series x=[x(1),…,x(T)].
If we omit the summation in our calculation of rx,y,
we obtain a time series rx,y(t)=zx(t)⋅zy(t),
whose elements index the instantaneous co-fluctuation between variates
x and
y. Here, we
estimated the edge time series for all pairs of brain regions {i,j}.

We analyzed edge time series using two distinct approaches.

## Edge time series amplitude (RSS)

First, we calculated the amplitude at each frame as the root sum of squared
co-fluctuations. That is, the amplitude at time t was given by:

(2)RSS(t)=∑i,j>iri,j(t)2

## Whole-brain co-fluctuation patterns

The section way in which we analyzed edge time series was by considering the whole-brain
co-fluctuation pattern at a given time point. That is, we focused on the co-fluctuation
matrices, C(t)∈ℝN×N.
The element {i,j}
in this matrix denoted the co-fluctuation magnitude between regions i and j at time t, that is,
ri,j(t).
Although co-fluctuation matrices are not correlation matrices, they can nonetheless be
analyzed using similar network science tools.

## Global similarity matrix

We assessed the similarity of events between subjects and types (boundary, movie, and
asynchronous). The procedure for doing so involved two steps. First, for a given pair of
subjects, r
and s, with
nr
and ns
events, respectively, we calculated the R∈ℝ[nr×ns]
similarity matrix between all pairs of events. The elements of this matrix could be further
aggregated and averaged based on the category to which events were assigned, reducing
R to an
asymmetric, [3×3]
matrix (rows and columns correspond to the three event types).

This first step was repeated for all pairs of subjects, each time yielding an analogous
[3×3]
matrix. At its completion this, second step yielded a 387×387
similarity matrix, whose rows and columns could be reordered by event types. We show this
matrix in Fig. 2d.

## Co-fluctuation matrix differences

In the main text, we described differences in the co-fluctuation matrices associated with
different event types. To assess these differences, we performed the following set of
calculations. For a given pair of event types, we identified all instances of each type and
calculated, at the level of edges, the differences in their co-fluctuation magnitude and the
mean sign of those differences. We then retained the sign of these differences. The result is
a n×n
matrix for each subject whose elements are {−1,1}.
Note that this calculation was performed within subjects.

Next, we examined whether, across subjects, edges exhibited concordant behavior using a
paired-samples *t*-test. That is, we assessed whether, across subjects, an
edge’s co-fluctuation magnitude under one event type was consistently greater than or
less than that of another event type. This procedure was repeated for every pair of event
types.

## Supplementary Material

Supplementary MaterialSupplementary Movie

## Acknowledgments

Data were provided [in part] by the Human Connectome Project, WU-Minn Consortium (Principal
Investigators: David Van Essen and Kamil Ugurbil; 1U54MH091657) funded by the 16 NIH Institutes
and Centers that support the NIH Blueprint for Neuroscience Research; and by the McDonnell
Center for Systems Neuroscience at Washington University. This material is based on work
supported by NSF Grant IIS-2023985 (R.F.B., O.S.), NSF Grant 1735095, Interdisciplinary Training
in Complex Networks (J.C.T.), and Indiana University Office of the Vice President for Research
Emerging Area of Research Initiative, Learning: Brains, Machines and Children (R.F.B.). This
research was supported in part by Lilly Endowment, Inc., through its support for the Indiana
University Pervasive Technology Institute.

## Data and Code Availability

Code for event detection as well as the detection of *synchronous* events can
be found at: https://github.com/JacobColbyTanner/find-synchronous-events. The main data used in this
project are already publicly available. For more information on how to access, visit: db.humanconnectome.org. The data collected at
Indiana University are available upon request.

## Author Contributions

J.C.T., O.S., and R.F.B. conceived of experiments, designed analyses, wrote the initial
versions of the manuscript, and edited the manuscript. J.C.T. performed all analyses. J.F.,
L.B., and D.P.K. contributed data. All authors helped edit the manuscript.

## Declaration of Competing Interests

The authors declare that they have no known competing financial interests or personal
relationships that could have appeared to influence the work reported in this paper.

## Supplementary Materials

Supplementary material for this article is available with the online version here: https://doi.org/10.1162/imag_a_00026.

## References

Abbas, A.,
Belloy, M.,
Kashyap, A.,
Billings, J.,
Nezafati, M.,
Schumacher, E. H.,
& Keilholz,
S. (2019).
Quasi-periodic patterns contribute to functional connectivity in the
brain. Neuroimage, 191,
193–204. 10.1016/j.neuroimage.2019.01.076Allen, E. A.,
Damaraju, E.,
Plis, S. M.,
Erhardt, E. B.,
Eichele, T.,
& Calhoun, V.
D. (2014). Tracking
wholebrain connectivity dynamics in the resting state. Cerebral
Cortex, 24, 663–676. 10.1093/cercor/bhs352Avants, B. B.,
Tustison, N. J.,
Song, G.,
Cook, P. A.,
Klein, A., &
Gee, J.
C. (2011). A
reproducible evaluation of ants similarity metric performance in brain image
registration. Neuroimage, 54,
2033–2044. 10.1016/j.neuroimage.2010.09.025Avery, E. W.,
Yoo, K.,
Rosenberg, M. D.,
Greene, A. S.,
Gao, S.,
Na, D. L.,
Scheinost, D.,
Constable, T. R.,
& Chun, M.
M. (2020). Distributed
patterns of functional connectivity predict working memory performance in novel healthy and
memory-impaired individuals. Journal of Cognitive
Neuroscience, 32, 241–255. 10.1162/jocn_a_01487Baldassano, C.,
Hasson, U.,
& Norman, K.
A. (2018).
Representation of real-world event schemas during narrative
perception. Journal of Neuroscience, 38,
9689–9699. 10.1523/jneurosci.0251-18.2018Bassett, D. S., &
Sporns,
O. (2017).
Network neuroscience. Nature Neuroscience,
20, 353–364. 10.1038/nn.4502Betzel, R.,
Cutts, S.,
Greenwell, S.,
& Sporns,
O. (2021).
Individualized event structure drives individual differences in whole-brain
functional connectivity. bioRxiv. 10.1101/2021.03.12.435168Betzel, R.,
Cutts, S.,
Tanner, J.,
Greenwell, S.,
Varley, T.,
Faskowitz, J.,
& Sporns,
O. (2022).
Hierarchical organization of spontaneous co-fluctuations in denselysampled
individuals using fMRI. bioRxiv. 10.1101/2022.03.06.483045Betzel, R. F.,
Byrge, L.,
He, Y.,
Goñi, J.,
Zuo, X.-N.,
& Sporns,
O. (2014).
Changes in structural and functional connectivity among resting-state networks
across the human lifespan. Neuroimage, 102,
345–357. 10.1016/j.neuroimage.2014.07.067Betzel, R. F.,
Cutts, S. A.,
Greenwell, S.,
Faskowitz, J.,
& Sporns,
O. (2022).
Individualized event structure drives individual differences in whole-brain
functional connectivity. Neuroimage, 252,
118993. 10.1016/j.neuroimage.2022.118993Betzel, R. F.,
Medaglia, J. D.,
Kahn, A. E.,
Soffer, J.,
Schonhaut, D. R.,
& Bassett, D.
S. (2019). Structural,
geometric and genetic factors predict interregional brain connectivity patterns probed by
electrocorticography. Nature Biomedical Engineering,
3, 902–916. 10.1038/s41551-019-0404-5Betzel, R. F.,
Mišić,
B., He,
Y., Rumschlag,
J., Zuo,
X.-N., &
Sporns,
O. (2015).
Functional brain modules reconfigure at multiple scales across the human
lifespan. arXiv, preprint arXiv:1510.08045. 10.48550/arXiv.1510.08045Buckner, R. L.,
Krienen, F. M.,
Castellanos, A.,
Diaz, J. C.,
& Yeo, B. T.
T. (2011). The
organization of the human cerebellum estimated by intrinsic functional
connectivity. Journal of Neurophysiology,
106, 2322–2345. 10.1152/jn.00339.2011Bullmore, E., &
Sporns,
O. (2009).
Complex brain networks: Graph theoretical analysis of structural and functional
systems. Nature Reviews Neuroscience, 10,
186–198. 10.1038/nrn2575Burgess, G. C.,
Kandala, S.,
Nolan, D.,
Laumann, T. O.,
Power, J. D.,
Adeyemo, B.,
Harms, M. P.,
Petersen, S. E.,
& Barch, D.
M. (2016). Evaluation
of denoising strategies to address motioncorrelated artifacts in resting-state functional
magnetic resonance imaging data from the human connectome project.
Brain Connectivity, 6,
669–680. 10.1089/brain.2016.0435Byrge, L.,
Dubois, J.,
Tyszka, J. M.,
Adolphs, R.,
& Kennedy, D.
P. (2015).
Idiosyncratic brain activation patterns are associated with poor social
comprehension in autism. Journal of Neuroscience,
35, 5837–5850. 10.1523/jneurosci.5182-14.2015Byrge, L., &
Kennedy, D.
P. (2018). Identifying
and characterizing systematic temporally-lagged BOLD artifacts.
Neuroimage, 171,
376–392. 10.1016/j.neuroimage.2017.12.082Chan, M. Y.,
Park, D. C.,
Savalia, N. K.,
Petersen, S. E.,
& Wig, G.
S. (2014). Decreased
segregation of brain systems across the healthy adult lifespan.
Proceedings of the National Academy of Sciences, 111,
E4997–E5006. 10.1073/pnas.1415122111Chang, C.,
Leopold, D. A.,
Schölvinck, M.
L., Mandelkow,
H., Picchioni,
D., Liu,
X., Ye,
F. Q., Turchi,
J. N., &
Duyn, J.
H. (2016). Tracking
brain arousal fluctuations with fMRI. Proceedings of the National
Academy of Sciences, 113,
4518–4523. 10.1073/pnas.1520613113Chen, Z. J.,
He, Y.,
Rosa-Neto, P.,
Germann, J.,
& Evans, A.
C. (2008). Revealing
modular architecture of human brain structural networks by using cortical thickness from
MRI. Cerebral Cortex, 18,
2374–2381. 10.1093/cercor/bhn003Choi, E. Y.,
Yeo, B. T. T.,
& Buckner, R.
L. (2012). The
organization of the human striatum estimated by intrinsic functional
connectivity. Journal of Neurophysiology,
108, 2242–2263. 10.1152/jn.00270.2012Chu, C. J.,
Kramer, M. A.,
Pathmanathan, J.,
Bianchi, M. T.,
Westover, M. B.,
Wizon, L., &
Cash, S.
S. (2012). Emergence of
stable functional networks in long-term human electroencephalography.
Journal of Neuroscience, 32,
2703–2713. 10.1523/jneurosci.5669-11.2012Cifre, I.,
Zarepour, M.,
Horovitz, S. G.,
Cannas, S. A.,
& Chialvo, D.
R. (2020). Further
results on why a point process is effective for estimating correlation between brain
regions. Papers in Physics, 12,
120003. 10.4279/pip.120003Cole, M. W.,
Bassett, D. S.,
Power, J. D.,
Braver, T. S.,
& Petersen, S.
E. (2014). Intrinsic
and taskevoked network architectures of the human brain.
Neuron, 83, 238–251.
10.1016/j.neuron.2014.05.014Cole, M. W.,
Ito, T.,
Schultz, D.,
Mill, R.,
Chen, R., &
Cocuzza,
C. (2019).
Task activations produce spurious but systematic inflation of task functional
connectivity estimates. Neuroimage, 189,
1–18. 10.1016/j.neuroimage.2018.12.054Cooper, R. A.,
Kurkela, K. A.,
Davis, S. W.,
& Ritchey,
M. (2021).
Mapping the organization and dynamics of the posterior medial network during
movie watching. Neuroimage, 236,
118075. 10.1016/j.neuroimage.2021.118075Cutting, J. E.,
Brunick, K. L.,
& Candan,
A. (2012).
Perceiving event dynamics and parsing hollywood films.
Journal of Experimental Psychology: Human Perception and Performance,
38, 1476–1490. 10.1037/a0027737Cutts, S. A.,
Faskowitz, J.,
Betzel, R. F.,
& Sporns,
O. (2022).
Uncovering individual differences in fine-scale dynamics of functional
connectivity. Cerebral Cortex,
33(5), 2375–2394. 10.1093/cercor/bhac214Esfahlani, F. Z.,
Byrge, L.,
Tanner, J.,
Sporns, O.,
Kennedy, D.,
& Betzel,
R. (2021).
Edge-centric analysis of time-varying functional brain networks with
applications in autism spectrum disorder. bioRxiv. 10.1101/2021.07.01.450812Esfahlani, F. Z.,
Jo, Y.,
Faskowitz, J.,
Byrge, L.,
Kennedy, D.,
Sporns, O.,
& Betzel,
R. (2020).
High-amplitude co-fluctuations in cortical activity drive functional
connectivity. Proceedings of the National Academy of
Sciences, 117(45),
28393–28401. 10.1073/pnas.200553111Faskowitz, J.,
Esfahlani, F. Z.,
Jo, Y.,
Sporns, O.,
& Betzel, R.
F. (2020).
Edge-centric functional network representations of human cerebral cortex reveal
overlapping system-level architecture. Nature Neuroscience,
23, 1644–1654. 10.1038/s41593-020-00719-yFinn, E. S. (2021). Is it time to put rest to
rest? Trends in Cognitive Sciences, 25,
1021–1032. 10.1016/j.tics.2021.09.005Fisch, L, Privman, E.,
Ramot, M.,
Harel, M.,
Nir, Y.,
Kipervasser, S.,
Andelman, F.,
Neufeld, M. Y.,
Kramer, U.,
Fried, I., &
Malach,
R. (2009).
Neural “ignition”: Enhanced activation linked to perceptual
awareness in human ventral stream visual cortex. Neuron,
64, 562–574. 10.1016/j.neuron.2009.11.001Fischl, B. (2012). Freesurfer.
Neuroimage, 62,
774–781. 10.1016/j.neuroimage.2012.01.021Fornito, A.,
Zalesky, A.,
& Breakspear,
M. (2015).
The connectomics of brain disorders. Nature Reviews
Neuroscience, 16, 159–172. 10.1038/nrn3901Friston, K. J. (1994). Functional and effective connectivity in
neuroimaging: A synthesis. Human Brain Mapping,
2, 56–78. 10.1002/hbm.460020107Geerligs, L.,
Gözükara,
D., Oetringer,
D., Campbell,
K. L., van Gerven,
M., &
Güçlü,
U. (2022).
A partially nested cortical hierarchy of neural states underlies event
segmentation in the human brain. ELife, 11,
e77430. 10.7554/elife.77430Glasser, M. F.,
Sotiropoulos, S.
N., Wilson, J.
A., Coalson, T.
S., Fischl,
B., Andersson,
J. L., Xu,
J., Jbabdi,
S., Webster,
M., Polimeni,
J. R., Van Essen,
D. C., Jenkinson,
M., & for the WU-Minn
HCP Consortium. (2013). The minimal preprocessing
pipelines for the human connectome project. Neuroimage,
80, 105–124. 10.1016/j.neuroimage.2013.04.127Gonzalez-Castillo, J.,
Fernandez, I. S.,
Handwerker, D. A.,
& Bandettini, P.
A. (2022). Ultra-slow
fMRI fluctuations in the fourth ventricle as a marker of drowsiness.
NeuroImage, 259, 119424. 10.1016/j.neuroimage.2022.119424Greenwell, S.,
Faskowitz, J.,
Pritschet, L.,
Santander, T.,
Jacobs, E. G.,
& Betzel, R.
F. (2021).
High-amplitude network co-fluctuations linked to variation in hormone
concentrations over menstrual cycle. bioRxiv. 10.1101/2021.07.29.453892Gu, S.,
Satterthwaite, T.
D., Medaglia, J.
D., Yang,
M., Gur,
R. E., Gur,
R. C., &
Bassett, D.
S. (2015). Emergence of
system roles in normative neurodevelopment. Proceedings of the
National Academy of Sciences, 112,
13681–13686. 10.1073/pnas.1502829112Hahamy, A.,
Dubossarsky, H.,
& Behrens, T. E.
J. (2022). The human
brain reactivates context-specific past information at event boundaries of naturalistic
experiences. bioRxiv. 10.1101/2022.06.13.495935Hanke, M.,
Baumgartner, F. J.,
Ibe, P.,
Kaule, F. R.,
Pollmann, S.,
Speck, O.,
Zinke, W., &
Stadler,
J. (2014).
A high-resolution 7-tesla fMRI dataset from complex natural stimulation with an
audio movie. Scientific Data, 1,
140003. 10.1038/sdata.2014.3Hasson, U.,
Malach, R.,
& Heeger, D.
J. (2010). Reliability
of cortical activity during natural stimulation. Trends in Cognitive
Sciences, 14, 40–48. 10.1016/j.tics.2009.10.011Hasson, U.,
Nir, Y.,
Levy, I.,
Fuhrmann, G.,
& Malach,
R. (2004).
Intersubject synchronization of cortical activity during natural
vision. Science, 303,
1634–1640. 10.1126/science.1089506Horwitz, B. (2003). The elusive concept of brain
connectivity. Neuroimage, 19,
466–470. 10.1016/s1053-8119(03)00112-5Jafarpour, A.,
Buffalo, E. A.,
Knight, R. T.,
& Collins, A. G.
E. (2022). Event
segmentation reveals working memory forgetting rate.
Iscience, 25, 103902. 10.1016/j.isci.2022.103902King, L. S.,
Camacho, M. C.,
Montez, D. F.,
Humphreys, K. L.,
& Gotlib, I.
H. (2021).
Naturalistic language input is associated with resting-state functional
connectivity in infancy. Journal of Neuroscience,
41, 424–434. 10.1523/jneurosci.0779-20.2020Krohn, S.,
von Schwanenflug,
N., Waschke,
L., Romanello,
A., Gell,
M., Garrett,
D. D., &
Finke,
C. (2021).
A spatiotemporal complexity architecture of human brain
activity. bioRxiv. 10.1101/2021.06.04.446948Kucyi, A.,
Esterman, M.,
Capella, J.,
Green, A.,
Uchida, M.,
Biederman, J.,
Gabrieli, J. D. E.,
Valera, E. M.,
& Whitfield-Gabrieli,
S. (2021).
Prediction of stimulus-independent and task-unrelated thought from functional
brain networks. Nature Communications, 12,
1793. 10.1038/s41467-021-22027-0Kurby, C. A., &
Zacks, J.
M. (2008). Segmentation
in the perception and memory of events. Trends in Cognitive
Sciences, 12, 72–79. 10.1016/j.tics.2007.11.004Ladwig, Z.,
Seitzman, B. A.,
Dworetsky, A.,
Yu, Y.,
Adeyemo, B.,
Smith, D. M.,
Petersen, S. E.,
& Gratton,
C. (2022).
BOLD cofluctuation ‘events’ are predicted from static functional
connectivity. Neuroimage, 260,
119476. 10.1016/j.neuroimage.2022.119476Landau, M. J.,
Arndt, J.,
Swanson, T. J.,
& Bultmann, M.
N. (2018). Why life
speeds up: Chunking and the passage of autobiographical time. Self and
Identity, 17, 294–309. 10.1080/15298868.2017.1308878Laumann, T. O.,
Snyder, A. Z.,
Mitra, A.,
Gordon, E. M.,
Gratton, C.,
Adeyemo, B.,
Gilmore, A. W.,
Nelson, S. M.,
Berg, J. J.,
Greene, D. J.,
McCarthy, J. E.,
Tagliazucchi, E.,
Laufs, H.,
Schlaggar, B. L.,
Dosenbach, N. U.
F., & Petersen,
S. E. (2017).
On the stability of BOLD fMRI correlations. Cerebral
Cortex, 27, 4719–4732. 10.1093/cercor/bhw265Lee, C. S.,
Aly, M., &
Baldassano,
C. (2021).
Anticipation of temporally structured events in the brain.
Elife, 10, e64972. 10.7554/elife.64972Lee, H., &
Chen,
J. (2021).
A generalized cortical activity pattern at internally-generated mental context
boundaries during unguided narrative recall. bioRxiv. 10.7554/elife.73693βLevakov, G.,
Sporns, O.,
& Avidan,
G. (2022).
Fine-scale dynamics of functional connectivity in the face processing network
during movie watching. bioRxiv. 10.1101/2022.06.07.495088Liegeois, R.,
Laumann, T. O.,
Snyder, A. Z.,
Zhou, J., &
Yeo, B. T.
T. (2017). Interpreting
temporal fluctuations in resting-state functional connectivity MRI.
Neuroimage, 163,
437–455. 10.1016/j.neuroimage.2017.09.012Liu, X., &
Duyn, J.
H. (2013). Time-varying
functional network information extracted from brief instances of spontaneous brain
activity. Proceedings of the National Academy of Sciences,
110, 4392–4397. 10.1073/pnas.1216856110Lurie, D. J.,
Kessler, D.,
Bassett, D. S.,
Betzel, R. F.,
Breakspear, M.,
Kheilholz, S.,
Kucyi, A.,
Liégeois, R.,
Lindquist, M. A.,
McIntosh, A. R.,
Poldrack, R. A.,
Shine, J. M.,
Hedley Thompson,
W., Bielczyk,
N. Z., Douw,
L., Kraft,
D., Miller,
R. L., Muthuraman,
M., Pasquini,
L.,…
Calhoun, V.
D. (2020). Questions
and controversies in the study of time-varying functional connectivity in resting
fMRI. Network Neuroscience, 4,
30–69. 10.1162/netn_a_00116Maguire, E. A. (2012). Studying the freely-behaving brain with
fMRI. Neuroimage, 62,
1170–1176. 10.1016/j.neuroimage.2012.01.009Masís-Obando, R.,
Norman, K. A.,
& Baldassano,
C. (2022).
Schema representations in distinct brain networks support narrative memory
during encoding and retrieval. Elife, 11,
e70445. 10.7554/elife.70445Miller, G. A. (1956). The magical number seven, plus or minus
two: Some limits on our capacity for processing information.
Psychological Review, 63, 81. 10.1037/h0043158Novelli, L., &
Razi,
A. (2021).
A mathematical perspective on edge-centric functional
connectivity. arXiv, preprint arXiv:2106.10631. 10.1038/s41467-022-29775-7O’Reilly, J. X.,
Croxson, P. L.,
Jbabdi, S.,
Sallet, J.,
Noonan, M. P.,
Mars, R. B.,
Browning, P. G. F.,
Wilson, C. R. E.,
Mitchell, A. S.,
Miller, K. L.,
Rushworth, M. F.
S., & Baxter,
M. G. (2013).
Causal effect of disconnection lesions on interhemispheric functional
connectivity in rhesus monkeys. Proceedings of the National Academy of
Sciences, 110, 13982–13987.
10.1073/pnas.1305062110Park, H.-J., &
Friston,
K. (2013).
Structural and functional brain networks: From connections to
cognition. Science, 342. 10.1126/science.1238411Petridou, N.,
Gaudes, C. C.,
Dryden, I. L.,
Francis, S. T.,
& Gowland, P.
A. (2013). Periods of
rest in fMRI contain individual spontaneous events which are related to slowly fluctuating
spontaneous activity. Human Brain Mapping,
34, 1319–1329. 10.1002/hbm.21513Pope, M.,
Fukushima, M.,
Betzel, R. F.,
& Sporns,
O. (2021).
Modular origins of high-amplitude cofluctuations in fine-scale functional
connectivity dynamics. Proceedings of the National Academy of
Sciences, 118(46), e2109380118. 10.1073/pnas.2109380118Power, J. D.,
Cohen, A. L.,
Nelson, S. M.,
Wig, G. S.,
Barnes, K. A.,
Church, J. A.,
Vogel, A. C.,
Laumann, T. O.,
Miezin, F. M.,
Schlaggar, B. L.,
& Petersen, S.
E. (2011). Functional
network organization of the human brain. Neuron,
72, 665–678. 10.1016/j.neuron.2011.09.006Power, J. D.,
Schlaggar, B. L.,
Lessov-Schlaggar, C.
N., & Petersen,
S. E. (2013).
Evidence for hubs in human functional brain networks.
Neuron, 79, 798–813.
10.1016/j.neuron.2013.07.035Ragone, E.,
Tanner, J.,
Jo, Y.,
Esfahlani, F. Z.,
Faskowitz, J.,
Pope, M.,
Coletta, L.,
Gozzi, A., &
Betzel,
R. (2023).
Modular subgraphs in large-scale connectomes underpin spontaneous cofluctuation
“events” in mouse and human brains. bioRxiv.
10.1101/2023.05.17.538593Rajimehr, R.,
Xu, H.,
Farahani, A.,
Kornblith, S.,
Duncan, J.,
& Desimone,
R. (2022).
Functional architecture of cerebral cortex during naturalistic
movie-watching. bioRxiv. 10.1101/2022.03.14.483878Reid, A. T.,
Headley, D. B.,
Mill, R. D.,
Sanchez-Romero, R.,
Uddin, L. Q.,
Marinazzo, D.,
Lurie, D. J.,
Valdés-Sosa, P.
A., Hanson, S.
J., Biswal, B.
B., Calhoun,
V., Poldrack,
R. A., &
Cole, M.
W. (2019). Advancing
functional connectivity research from association to causation. Nature
Neuroscience, 22, 1751–1760.
10.1038/s41593-019-0510-4Ritter, P.,
Schirner, M.,
McIntosh, A. R.,
& Jirsa, V.
K. (2013). The virtual
brain integrates computational modeling and multimodal neuroimaging.
Brain Connectivity, 3,
121–145. 10.1089/brain.2012.0120Robinson, E. C.,
Jbabdi, S.,
Glasser, M. F.,
Andersson, J.,
Burgess, G. C.,
Harms, M. P.,
Smith, S. M.,
Van Essen, D. C.,
& Jenkinson,
M. (2014).
MSM: A new flexible framework for multimodal surface matching.
Neuroimage, 100,
414–426. 10.1016/j.neuroimage.2014.05.069Rosenberg, M. D.,
Finn, E. S.,
Scheinost, D.,
Papademetris, X.,
Shen, X.,
Constable, R. T.,
& Chun, M.
M. (2016). A
neuromarker of sustained attention from whole-brain functional connectivity.
Nature Neuroscience, 19,
165–171. 10.1038/nn.4179Salimi-Khorshidi, G.,
Douaud, G.,
Beckmann, C. F.,
Glasser, M. F.,
Griffanti, L.,
& Smith, S.
M. (2014). Automatic
denoising of functional MRI data: Combining independent component analysis and hierarchical
fusion of classifiers. Neuroimage, 90,
449–468. 10.1016/j.neuroimage.2013.11.046Sargent, J. Q.,
Zacks, J. M.,
Hambrick, D. Z.,
Zacks, R. T.,
Kurby, C. A.,
Bailey, H. R.,
Eisenberg, M. L.,
& Beck, T.
M. (2013). Event
segmentation ability uniquely predicts event memory.
Cognition, 129,
241–255. 10.1016/j.cognition.2013.07.002Schaefer, A.,
Kong, R.,
Gordon, E. M.,
Laumann, T. O.,
Zuo, X.-N.,
Holmes, A. J.,
Eickhoff, S. B.,
& Yeo, B. T.
T. (2018).
Local-global parcellation of the human cerebral cortex from intrinsic
functional connectivity MRI. Cerebral Cortex,
28, 3095–3114. 10.1093/cercor/bhx179Scheid, B. H.,
Ashourvan, A.,
Stiso, J.,
Davis, K. A.,
Mikhail, F.,
Pasqualetti, F.,
Litt, B., &
Bassett, D.
S. (2021).
Time-evolving controllability of effective connectivity networks during seizure
progression. Proceedings of the National Academy of Sciences,
118, e2006436118. 10.1073/pnas.2006436118Schwan, S.,
Garsoffky, B.,
& Hesse, F.
W. (2000). Do film cuts
facilitate the perceptual and cognitive organization of activity sequences?
Memory & Cognition, 28,
214–223. 10.3758/bf03213801Shin, Y. S., &
DuBrow,
S. (2021).
Structuring memory through inference-based event segmentation.
Topics in Cognitive Science, 13,
106–127. 10.1111/tops.12505Simony, E.,
Honey, C. J.,
Chen, J.,
Lositsky, O.,
Yeshurun, Y.,
Wiesel, A.,
& Hasson,
U. (2016).
Dynamic reconfiguration of the default mode network during narrative
comprehension. Nature Communications, 7,
1–13. 10.1038/ncomms12141Smith, S. M.,
Beckmann, C. F.,
Andersson, J.,
Auerbach, E. J.,
Bijsterbosch, J.,
Douaud, G.,
Duff, E.,
Feinberg, D. A.,
Griffanti, L.,
Harms, M. P.,
Kelly, M.,
Laumann, T.,
Miller, K. L.,
Moeller, S.,
Petersen, S.,
Power, J.,
Salimi-Khorshidi,
G., Snyder,
A. Z., Vu,
A. T. & WU-Minn HCP
Consortium (2013). Resting-state fMRI in the human
connectome project. Neuroimage, 80,
144–168. 10.1016/j.neuroimage.2013.05.039Sonkusare, S.,
Breakspear, M.,
& Guo,
C. (2019).
Naturalistic stimuli in neuroscience: Critically acclaimed.
Trends in Cognitive Sciences, 23,
699–714. 10.1016/j.tics.2019.05.004Speer, N. K.,
Zacks, J. M.,
& Reynolds, J.
R. (2007). Human brain
activity time-locked to narrative event boundaries. Psychological
Science, 18, 449–455. 10.1111/j.1467-9280.2007.01920.xTagliazucchi, E.,
Balenzuela, P.,
Fraiman, D.,
& Chialvo, D.
R. (2012). Criticality
in large-scale brain FMRI dynamics unveiled by a novel point process analysis.
Frontiers in Physiology, 3, 15. 10.3389/fphys.2012.00015Tian, Y.,
Zalesky, A.,
Bousman, C.,
Everall, I.,
& Pantelis,
C. (2019).
Insula functional connectivity in schizophrenia: Subregions, gradients, and
symptoms. Biological Psychiatry: Cognitive Neuroscience and
Neuroimaging, 4, 399–408. 10.1016/j.bpsc.2018.12.003Van Essen, D. C.,
Smith, S.
M.Barch, D.
M., Behrens, T. E.
J., Yacoub,
E., Ugurbil,
K., & WU-Minn HCP Consortium.
(2013). The WU-Minn Human Connectome project: An
overview. Neuroimage, 80,
62–79. 10.1016/j.neuroimage.2013.05.041Yeo, B. T. T.,
Krienen, F. M.,
Sepulcre, J.,
Sabuncu, M. R.,
Lashkari, D.,
Hollinshead, M.,
Roffman, J. L.,
Smoller, J. W.,
Zöllei, L.,
Polimeni, J. R.,
Fischl, B.,
Liu, H., &
Buckner, R.
L. (2011). The
organization of the human cerebral cortex estimated by intrinsic functional
connectivity. Journal of Neurophysiology,
106(3), 1125–1165. 10.1152/jn.00338.2011Zacks, J. M.,
Speer, N. K.,
Swallow, K. M.,
Braver, T. S.,
& Reynolds, J.
R. (2007). Event
perception: A mindbrain perspective. Psychological Bulletin,
133, 273. 10.1037/0033-2909.133.2.273

## Associated Data

## Supplementary Materials

Supplementary MaterialSupplementary Movie

## Data Availability Statement

Code for event detection as well as the detection of *synchronous* events can
be found at: https://github.com/JacobColbyTanner/find-synchronous-events. The main data used in this
project are already publicly available. For more information on how to access, visit: db.humanconnectome.org. The data collected at
Indiana University are available upon request.

## Bibliography

- {{cite key="b1" doi="10.1016/j.neuroimage.2019.01.076" pmid="30753928" text="b1"}}  (2019). Abbas, A.,
Belloy, M.,
Kashyap, A.,
Billings, J.,
Nezafati, M.,
Schumacher, E. H.,
& Keilholz,
S. (2019).
Quasi-periodic patterns contribute to functional connectivity in the
brain. Neuroimage, 191,
193–204. 10.1016/j.neuroimage.2019.01.076
- {{cite key="b2" doi="10.1093/cercor/bhs352" pmid="23146964" text="b2"}}  (2014). Allen, E. A.,
Damaraju, E.,
Plis, S. M.,
Erhardt, E. B.,
Eichele, T.,
& Calhoun, V.
D. (2014). Tracking
wholebrain connectivity dynamics in the resting state. Cerebral
Cortex, 24, 663–676. 10.1093/cercor/bhs352
- {{cite key="b3" doi="10.1016/j.neuroimage.2010.09.025" pmid="20851191" text="b3"}}  (2011). Avants, B. B.,
Tustison, N. J.,
Song, G.,
Cook, P. A.,
Klein, A., &
Gee, J.
C. (2011). A
reproducible evaluation of ants similarity metric performance in brain image
registration. Neuroimage, 54,
2033–2044. 10.1016/j.neuroimage.2010.09.025
- {{cite key="b4" doi="10.1162/jocn_a_01487" pmid="31659926" text="b4"}}  (2020). Avery, E. W.,
Yoo, K.,
Rosenberg, M. D.,
Greene, A. S.,
Gao, S.,
Na, D. L.,
Scheinost, D.,
Constable, T. R.,
& Chun, M.
M. (2020). Distributed
patterns of functional connectivity predict working memory performance in novel healthy and
memor
- {{cite key="b5" doi="10.1523/jneurosci.0251-18.2018" pmid="30249790" text="b5"}}  (2018). Baldassano, C.,
Hasson, U.,
& Norman, K.
A. (2018).
Representation of real-world event schemas during narrative
perception. Journal of Neuroscience, 38,
9689–9699. 10.1523/jneurosci.0251-18.2018
- {{cite key="b6" doi="10.1038/nn.4502" pmid="28230844" text="b6"}}  (2017). Bassett, D. S., &
Sporns,
O. (2017).
Network neuroscience. Nature Neuroscience,
20, 353–364. 10.1038/nn.4502
- {{cite key="b7" doi="10.1101/2021.03.12.435168" pmid="35192942" text="b7"}}  (2021). Betzel, R.,
Cutts, S.,
Greenwell, S.,
& Sporns,
O. (2021).
Individualized event structure drives individual differences in whole-brain
functional connectivity. bioRxiv. 10.1101/2021.03.12.435168
- {{cite key="b8" doi="10.1101/2022.03.06.483045" pmid="37781150" text="b8"}}  (2022). Betzel, R.,
Cutts, S.,
Tanner, J.,
Greenwell, S.,
Varley, T.,
Faskowitz, J.,
& Sporns,
O. (2022).
Hierarchical organization of spontaneous co-fluctuations in denselysampled
individuals using fMRI. bioRxiv. 10.1101/2022.03.06.483045
- {{cite key="b9" doi="10.1016/j.neuroimage.2014.07.067" pmid="25109530" text="b9"}}  (2014). Betzel, R. F.,
Byrge, L.,
He, Y.,
Goñi, J.,
Zuo, X.-N.,
& Sporns,
O. (2014).
Changes in structural and functional connectivity among resting-state networks
across the human lifespan. Neuroimage, 102,
345–357. 10.1016/j.neuroimage.2014.07.06
- {{cite key="b10" doi="10.1016/j.neuroimage.2022.118993" pmid="35192942" text="b10"}}  (2022). Betzel, R. F.,
Cutts, S. A.,
Greenwell, S.,
Faskowitz, J.,
& Sporns,
O. (2022).
Individualized event structure drives individual differences in whole-brain
functional connectivity. Neuroimage, 252,
118993. 10.1016/j.neuroimage.2022.118993
- {{cite key="b11" doi="10.1038/s41551-019-0404-5" pmid="31133741" text="b11"}}  (2019). Betzel, R. F.,
Medaglia, J. D.,
Kahn, A. E.,
Soffer, J.,
Schonhaut, D. R.,
& Bassett, D.
S. (2019). Structural,
geometric and genetic factors predict interregional brain connectivity patterns probed by
electrocorticography. Nature Biomedica
- {{cite key="b12" doi="10.48550/arXiv.1510.08045" text="b12"}}  (2015). Betzel, R. F.,
Mišić,
B., He,
Y., Rumschlag,
J., Zuo,
X.-N., &
Sporns,
O. (2015).
Functional brain modules reconfigure at multiple scales across the human
lifespan. arXiv, preprint arXiv:1510.08045. 10.48550/arXiv.1510.08045
- {{cite key="b13" doi="10.1152/jn.00339.2011" pmid="21795627" text="b13"}}  (2011). Buckner, R. L.,
Krienen, F. M.,
Castellanos, A.,
Diaz, J. C.,
& Yeo, B. T.
T. (2011). The
organization of the human cerebellum estimated by intrinsic functional
connectivity. Journal of Neurophysiology,
106, 2322–2345. 10.1152/jn.00339.2011
- {{cite key="b14" doi="10.1038/nrn2575" pmid="19190637" text="b14"}}  (2009). Bullmore, E., &
Sporns,
O. (2009).
Complex brain networks: Graph theoretical analysis of structural and functional
systems. Nature Reviews Neuroscience, 10,
186–198. 10.1038/nrn2575
- {{cite key="b15" doi="10.1089/brain.2016.0435" pmid="27571276" text="b15"}}  (2016). Burgess, G. C.,
Kandala, S.,
Nolan, D.,
Laumann, T. O.,
Power, J. D.,
Adeyemo, B.,
Harms, M. P.,
Petersen, S. E.,
& Barch, D.
M. (2016). Evaluation
of denoising strategies to address motioncorrelated artifacts in resting-state functional
ma
- {{cite key="b16" doi="10.1523/jneurosci.5182-14.2015" pmid="25855192" text="b16"}}  (2015). Byrge, L.,
Dubois, J.,
Tyszka, J. M.,
Adolphs, R.,
& Kennedy, D.
P. (2015).
Idiosyncratic brain activation patterns are associated with poor social
comprehension in autism. Journal of Neuroscience,
35, 5837–5850. 10.1523/jneurosci.5182-14.2
- {{cite key="b17" doi="10.1016/j.neuroimage.2017.12.082" pmid="29288128" text="b17"}}  (2018). Byrge, L., &
Kennedy, D.
P. (2018). Identifying
and characterizing systematic temporally-lagged BOLD artifacts.
Neuroimage, 171,
376–392. 10.1016/j.neuroimage.2017.12.082
- {{cite key="b18" doi="10.1073/pnas.1415122111" pmid="25368199" text="b18"}}  (2014). Chan, M. Y.,
Park, D. C.,
Savalia, N. K.,
Petersen, S. E.,
& Wig, G.
S. (2014). Decreased
segregation of brain systems across the healthy adult lifespan.
Proceedings of the National Academy of Sciences, 111,
E4997–E5006. 10.1073/pnas.141512
- {{cite key="b19" doi="10.1073/pnas.1520613113" pmid="27051064" text="b19"}}  (2016). Chang, C.,
Leopold, D. A.,
Schölvinck, M.
L., Mandelkow,
H., Picchioni,
D., Liu,
X., Ye,
F. Q., Turchi,
J. N., &
Duyn, J.
H. (2016). Tracking
brain arousal fluctuations with fMRI. Proceedings of the National
Academy of Sciences, 113,
4518–4
- {{cite key="b20" doi="10.1093/cercor/bhn003" pmid="18267952" text="b20"}}  (2008). Chen, Z. J.,
He, Y.,
Rosa-Neto, P.,
Germann, J.,
& Evans, A.
C. (2008). Revealing
modular architecture of human brain structural networks by using cortical thickness from
MRI. Cerebral Cortex, 18,
2374–2381. 10.1093/cercor/bhn003
- {{cite key="b21" doi="10.1152/jn.00270.2012" pmid="22832566" text="b21"}}  (2012). Choi, E. Y.,
Yeo, B. T. T.,
& Buckner, R.
L. (2012). The
organization of the human striatum estimated by intrinsic functional
connectivity. Journal of Neurophysiology,
108, 2242–2263. 10.1152/jn.00270.2012
- {{cite key="b22" doi="10.1523/jneurosci.5669-11.2012" pmid="22357854" text="b22"}}  (2012). Chu, C. J.,
Kramer, M. A.,
Pathmanathan, J.,
Bianchi, M. T.,
Westover, M. B.,
Wizon, L., &
Cash, S.
S. (2012). Emergence of
stable functional networks in long-term human electroencephalography.
Journal of Neuroscience, 32,
2703–2713. 10.152
- {{cite key="b23" doi="10.4279/pip.120003" text="b23"}}  (2020). Cifre, I.,
Zarepour, M.,
Horovitz, S. G.,
Cannas, S. A.,
& Chialvo, D.
R. (2020). Further
results on why a point process is effective for estimating correlation between brain
regions. Papers in Physics, 12,
120003. 10.4279/pip.120003
- {{cite key="b24" doi="10.1016/j.neuron.2014.05.014" pmid="24991964" text="b24"}}  (2014). Cole, M. W.,
Bassett, D. S.,
Power, J. D.,
Braver, T. S.,
& Petersen, S.
E. (2014). Intrinsic
and taskevoked network architectures of the human brain.
Neuron, 83, 238–251.
10.1016/j.neuron.2014.05.014
- {{cite key="b25" doi="10.1016/j.neuroimage.2018.12.054" pmid="30597260" text="b25"}}  (2019). Cole, M. W.,
Ito, T.,
Schultz, D.,
Mill, R.,
Chen, R., &
Cocuzza,
C. (2019).
Task activations produce spurious but systematic inflation of task functional
connectivity estimates. Neuroimage, 189,
1–18. 10.1016/j.neuroimage.2018.12.054
- {{cite key="b26" doi="10.1016/j.neuroimage.2021.118075" pmid="33910099" text="b26"}}  (2021). Cooper, R. A.,
Kurkela, K. A.,
Davis, S. W.,
& Ritchey,
M. (2021).
Mapping the organization and dynamics of the posterior medial network during
movie watching. Neuroimage, 236,
118075. 10.1016/j.neuroimage.2021.118075
- {{cite key="b27" doi="10.1037/a0027737" pmid="22449126" text="b27"}}  (2012). Cutting, J. E.,
Brunick, K. L.,
& Candan,
A. (2012).
Perceiving event dynamics and parsing hollywood films.
Journal of Experimental Psychology: Human Perception and Performance,
38, 1476–1490. 10.1037/a0027737
- {{cite key="b28" doi="10.1093/cercor/bhac214" pmid="35690591" text="b28"}}  (2022). Cutts, S. A.,
Faskowitz, J.,
Betzel, R. F.,
& Sporns,
O. (2022).
Uncovering individual differences in fine-scale dynamics of functional
connectivity. Cerebral Cortex,
33(5), 2375–2394. 10.1093/cercor/bhac214
- {{cite key="b29" doi="10.1101/2021.07.01.450812" pmid="36031181" text="b29"}}  (2021). Esfahlani, F. Z.,
Byrge, L.,
Tanner, J.,
Sporns, O.,
Kennedy, D.,
& Betzel,
R. (2021).
Edge-centric analysis of time-varying functional brain networks with
applications in autism spectrum disorder. bioRxiv. 10.1101/2021.07.01.450812
- {{cite key="b30" doi="10.1073/pnas.200553111" pmid="33093200" text="b30"}}  (2020). Esfahlani, F. Z.,
Jo, Y.,
Faskowitz, J.,
Byrge, L.,
Kennedy, D.,
Sporns, O.,
& Betzel,
R. (2020).
High-amplitude co-fluctuations in cortical activity drive functional
connectivity. Proceedings of the National Academy of
Sciences, 117(45),
2
- {{cite key="b31" doi="10.1038/s41593-020-00719-y" pmid="33077948" text="b31"}}  (2020). Faskowitz, J.,
Esfahlani, F. Z.,
Jo, Y.,
Sporns, O.,
& Betzel, R.
F. (2020).
Edge-centric functional network representations of human cerebral cortex reveal
overlapping system-level architecture. Nature Neuroscience,
23, 1644–1654. 10.1038/
- {{cite key="b32" doi="10.1016/j.tics.2021.09.005" pmid="34625348" text="b32"}}  (2021). Finn, E. S. (2021). Is it time to put rest to
rest? Trends in Cognitive Sciences, 25,
1021–1032. 10.1016/j.tics.2021.09.005
- {{cite key="b33" doi="10.1016/j.neuron.2009.11.001" pmid="19945397" text="b33"}}  (2009). Fisch, L, Privman, E.,
Ramot, M.,
Harel, M.,
Nir, Y.,
Kipervasser, S.,
Andelman, F.,
Neufeld, M. Y.,
Kramer, U.,
Fried, I., &
Malach,
R. (2009).
Neural “ignition”: Enhanced activation linked to perceptual
awareness in human ventral stream v
- {{cite key="b34" doi="10.1016/j.neuroimage.2012.01.021" pmid="22248573" text="b34"}}  (2012). Fischl, B. (2012). Freesurfer.
Neuroimage, 62,
774–781. 10.1016/j.neuroimage.2012.01.021
- {{cite key="b35" doi="10.1038/nrn3901" pmid="25697159" text="b35"}}  (2015). Fornito, A.,
Zalesky, A.,
& Breakspear,
M. (2015).
The connectomics of brain disorders. Nature Reviews
Neuroscience, 16, 159–172. 10.1038/nrn3901
- {{cite key="b36" doi="10.1002/hbm.460020107" text="b36"}}  (1994). Friston, K. J. (1994). Functional and effective connectivity in
neuroimaging: A synthesis. Human Brain Mapping,
2, 56–78. 10.1002/hbm.460020107
- {{cite key="b37" doi="10.7554/elife.77430" pmid="36111671" text="b37"}}  (2022). Geerligs, L.,
Gözükara,
D., Oetringer,
D., Campbell,
K. L., van Gerven,
M., &
Güçlü,
U. (2022).
A partially nested cortical hierarchy of neural states underlies event
segmentation in the human brain. ELife, 11,
e77430. 10.7554/elife.77430
- {{cite key="b38" doi="10.1016/j.neuroimage.2013.04.127" pmid="23668970" text="b38"}}  (2013). Glasser, M. F.,
Sotiropoulos, S.
N., Wilson, J.
A., Coalson, T.
S., Fischl,
B., Andersson,
J. L., Xu,
J., Jbabdi,
S., Webster,
M., Polimeni,
J. R., Van Essen,
D. C., Jenkinson,
M., & for the WU-Minn
HCP Consortium. (2013). The minimal prepr
- {{cite key="b39" doi="10.1016/j.neuroimage.2022.119424" pmid="35781079" text="b39"}}  (2022). Gonzalez-Castillo, J.,
Fernandez, I. S.,
Handwerker, D. A.,
& Bandettini, P.
A. (2022). Ultra-slow
fMRI fluctuations in the fourth ventricle as a marker of drowsiness.
NeuroImage, 259, 119424. 10.1016/j.neuroimage.2022.119424
- {{cite key="b40" doi="10.1101/2021.07.29.453892" pmid="37781152" text="b40"}}  (2021). Greenwell, S.,
Faskowitz, J.,
Pritschet, L.,
Santander, T.,
Jacobs, E. G.,
& Betzel, R.
F. (2021).
High-amplitude network co-fluctuations linked to variation in hormone
concentrations over menstrual cycle. bioRxiv. 10.1101/2021.07.29.453892
- {{cite key="b41" doi="10.1073/pnas.1502829112" pmid="26483477" text="b41"}}  (2015). Gu, S.,
Satterthwaite, T.
D., Medaglia, J.
D., Yang,
M., Gur,
R. E., Gur,
R. C., &
Bassett, D.
S. (2015). Emergence of
system roles in normative neurodevelopment. Proceedings of the
National Academy of Sciences, 112,
13681–13686. 10.1073/pn
- {{cite key="b42" doi="10.1101/2022.06.13.495935" pmid="37248340" text="b42"}}  (2022). Hahamy, A.,
Dubossarsky, H.,
& Behrens, T. E.
J. (2022). The human
brain reactivates context-specific past information at event boundaries of naturalistic
experiences. bioRxiv. 10.1101/2022.06.13.495935
- {{cite key="b43" doi="10.1038/sdata.2014.3" pmid="25977761" text="b43"}}  (2014). Hanke, M.,
Baumgartner, F. J.,
Ibe, P.,
Kaule, F. R.,
Pollmann, S.,
Speck, O.,
Zinke, W., &
Stadler,
J. (2014).
A high-resolution 7-tesla fMRI dataset from complex natural stimulation with an
audio movie. Scientific Data, 1,
140003. 10.1038
- {{cite key="b44" doi="10.1016/j.tics.2009.10.011" pmid="20004608" text="b44"}}  (2010). Hasson, U.,
Malach, R.,
& Heeger, D.
J. (2010). Reliability
of cortical activity during natural stimulation. Trends in Cognitive
Sciences, 14, 40–48. 10.1016/j.tics.2009.10.011
- {{cite key="b45" doi="10.1126/science.1089506" pmid="15016991" text="b45"}}  (2004). Hasson, U.,
Nir, Y.,
Levy, I.,
Fuhrmann, G.,
& Malach,
R. (2004).
Intersubject synchronization of cortical activity during natural
vision. Science, 303,
1634–1640. 10.1126/science.1089506
- {{cite key="b46" doi="10.1016/s1053-8119(03)00112-5" pmid="12814595" text="b46"}}  (2003). Horwitz, B. (2003). The elusive concept of brain
connectivity. Neuroimage, 19,
466–470. 10.1016/s1053-8119(03)00112-5
- {{cite key="b47" doi="10.1016/j.isci.2022.103902" pmid="35252809" text="b47"}}  (2022). Jafarpour, A.,
Buffalo, E. A.,
Knight, R. T.,
& Collins, A. G.
E. (2022). Event
segmentation reveals working memory forgetting rate.
Iscience, 25, 103902. 10.1016/j.isci.2022.103902
- {{cite key="b48" doi="10.1523/jneurosci.0779-20.2020" pmid="33257324" text="b48"}}  (2021). King, L. S.,
Camacho, M. C.,
Montez, D. F.,
Humphreys, K. L.,
& Gotlib, I.
H. (2021).
Naturalistic language input is associated with resting-state functional
connectivity in infancy. Journal of Neuroscience,
41, 424–434. 10.1523/jneurosci.0
- {{cite key="b49" doi="10.1101/2021.06.04.446948" pmid="36724223" text="b49"}}  (2021). Krohn, S.,
von Schwanenflug,
N., Waschke,
L., Romanello,
A., Gell,
M., Garrett,
D. D., &
Finke,
C. (2021).
A spatiotemporal complexity architecture of human brain
activity. bioRxiv. 10.1101/2021.06.04.446948
- {{cite key="b50" doi="10.1038/s41467-021-22027-0" pmid="33741956" text="b50"}}  (2021). Kucyi, A.,
Esterman, M.,
Capella, J.,
Green, A.,
Uchida, M.,
Biederman, J.,
Gabrieli, J. D. E.,
Valera, E. M.,
& Whitfield-Gabrieli,
S. (2021).
Prediction of stimulus-independent and task-unrelated thought from functional
brain networks. Na
- {{cite key="b51" doi="10.1016/j.tics.2007.11.004" pmid="18178125" text="b51"}}  (2008). Kurby, C. A., &
Zacks, J.
M. (2008). Segmentation
in the perception and memory of events. Trends in Cognitive
Sciences, 12, 72–79. 10.1016/j.tics.2007.11.004
- {{cite key="b52" doi="10.1016/j.neuroimage.2022.119476" pmid="35842100" text="b52"}}  (2022). Ladwig, Z.,
Seitzman, B. A.,
Dworetsky, A.,
Yu, Y.,
Adeyemo, B.,
Smith, D. M.,
Petersen, S. E.,
& Gratton,
C. (2022).
BOLD cofluctuation ‘events’ are predicted from static functional
connectivity. Neuroimage, 260,
119476. 10.1016/j.neuroima
- {{cite key="b53" doi="10.1080/15298868.2017.1308878" text="b53"}}  (2018). Landau, M. J.,
Arndt, J.,
Swanson, T. J.,
& Bultmann, M.
N. (2018). Why life
speeds up: Chunking and the passage of autobiographical time. Self and
Identity, 17, 294–309. 10.1080/15298868.2017.1308878
- {{cite key="b54" doi="10.1093/cercor/bhw265" pmid="27591147" text="b54"}}  (2017). Laumann, T. O.,
Snyder, A. Z.,
Mitra, A.,
Gordon, E. M.,
Gratton, C.,
Adeyemo, B.,
Gilmore, A. W.,
Nelson, S. M.,
Berg, J. J.,
Greene, D. J.,
McCarthy, J. E.,
Tagliazucchi, E.,
Laufs, H.,
Schlaggar, B. L.,
Dosenbach, N. U.
F., & Petersen,
S
- {{cite key="b55" doi="10.7554/elife.64972" pmid="33884953" text="b55"}}  (2021). Lee, C. S.,
Aly, M., &
Baldassano,
C. (2021).
Anticipation of temporally structured events in the brain.
Elife, 10, e64972. 10.7554/elife.64972
- {{cite key="b56" doi="10.7554/elife.73693" pmid="35635753" text="b56"}}  (2021). Lee, H., &
Chen,
J. (2021).
A generalized cortical activity pattern at internally-generated mental context
boundaries during unguided narrative recall. bioRxiv. 10.7554/elife.73693
- {{cite key="b57" doi="10.1016/j.neuron.2022.03.034" pmid="35443153" text="b57"}}  (2022). Lee, W. J.,
Brown, J. A.,
Kim, H. R.,
La Joie, R.,
Cho, H.,
Lyoo, C. H.,
Rabinovici, G. D.,
Seong, J.-K.,
Seeley, W.
W., & Alzheimer’s Disease
Neuroimaging Initiative. (2022). Regional
aβ-tau interactions promote onset and acceleration of
A
- {{cite key="b58" doi="10.1101/2022.06.07.495088" pmid="37285265" text="b58"}}  (2022). Levakov, G.,
Sporns, O.,
& Avidan,
G. (2022).
Fine-scale dynamics of functional connectivity in the face processing network
during movie watching. bioRxiv. 10.1101/2022.06.07.495088
- {{cite key="b59" doi="10.1016/j.neuroimage.2017.09.012" pmid="28916180" text="b59"}}  (2017). Liegeois, R.,
Laumann, T. O.,
Snyder, A. Z.,
Zhou, J., &
Yeo, B. T.
T. (2017). Interpreting
temporal fluctuations in resting-state functional connectivity MRI.
Neuroimage, 163,
437–455. 10.1016/j.neuroimage.2017.09.012
- {{cite key="b60" doi="10.1073/pnas.1216856110" pmid="23440216" text="b60"}}  (2013). Liu, X., &
Duyn, J.
H. (2013). Time-varying
functional network information extracted from brief instances of spontaneous brain
activity. Proceedings of the National Academy of Sciences,
110, 4392–4397. 10.1073/pnas.1216856110
- {{cite key="b61" doi="10.1162/netn_a_00116" pmid="32043043" text="b61"}}  (2020). Lurie, D. J.,
Kessler, D.,
Bassett, D. S.,
Betzel, R. F.,
Breakspear, M.,
Kheilholz, S.,
Kucyi, A.,
Liégeois, R.,
Lindquist, M. A.,
McIntosh, A. R.,
Poldrack, R. A.,
Shine, J. M.,
Hedley Thompson,
W., Bielczyk,
N. Z., Douw,
L., Kraft,
D., M
- {{cite key="b62" doi="10.1016/j.neuroimage.2012.01.009" pmid="22245643" text="b62"}}  (2012). Maguire, E. A. (2012). Studying the freely-behaving brain with
fMRI. Neuroimage, 62,
1170–1176. 10.1016/j.neuroimage.2012.01.009
- {{cite key="b63" doi="10.7554/elife.70445" pmid="35393941" text="b63"}}  (2022). Masís-Obando, R.,
Norman, K. A.,
& Baldassano,
C. (2022).
Schema representations in distinct brain networks support narrative memory
during encoding and retrieval. Elife, 11,
e70445. 10.7554/elife.70445
- {{cite key="b64" doi="10.1037/h0043158" pmid="13310704" text="b64"}}  (1956). Miller, G. A. (1956). The magical number seven, plus or minus
two: Some limits on our capacity for processing information.
Psychological Review, 63, 81. 10.1037/h0043158
- {{cite key="b65" doi="10.1038/s41467-022-29775-7" pmid="35577769" text="b65"}}  (2021). Novelli, L., &
Razi,
A. (2021).
A mathematical perspective on edge-centric functional
connectivity. arXiv, preprint arXiv:2106.10631. 10.1038/s41467-022-29775-7
- {{cite key="b66" doi="10.1073/pnas.1305062110" pmid="23924609" text="b66"}}  (2013). O’Reilly, J. X.,
Croxson, P. L.,
Jbabdi, S.,
Sallet, J.,
Noonan, M. P.,
Mars, R. B.,
Browning, P. G. F.,
Wilson, C. R. E.,
Mitchell, A. S.,
Miller, K. L.,
Rushworth, M. F.
S., & Baxter,
M. G. (2013).
Causal effect of disconnection lesions o
- {{cite key="b67" doi="10.1126/science.1238411" pmid="24179229" text="b67"}}  (2013). Park, H.-J., &
Friston,
K. (2013).
Structural and functional brain networks: From connections to
cognition. Science, 342. 10.1126/science.1238411
- {{cite key="b68" doi="10.1002/hbm.21513" pmid="22331588" text="b68"}}  (2013). Petridou, N.,
Gaudes, C. C.,
Dryden, I. L.,
Francis, S. T.,
& Gowland, P.
A. (2013). Periods of
rest in fMRI contain individual spontaneous events which are related to slowly fluctuating
spontaneous activity. Human Brain Mapping,
34, 1319–1
- {{cite key="b69" doi="10.1073/pnas.2109380118" pmid="34750261" text="b69"}}  (2021). Pope, M.,
Fukushima, M.,
Betzel, R. F.,
& Sporns,
O. (2021).
Modular origins of high-amplitude cofluctuations in fine-scale functional
connectivity dynamics. Proceedings of the National Academy of
Sciences, 118(46), e2109380118. 10.1073/pna
- {{cite key="b70" doi="10.1016/j.neuron.2011.09.006" pmid="22099467" text="b70"}}  (2011). Power, J. D.,
Cohen, A. L.,
Nelson, S. M.,
Wig, G. S.,
Barnes, K. A.,
Church, J. A.,
Vogel, A. C.,
Laumann, T. O.,
Miezin, F. M.,
Schlaggar, B. L.,
& Petersen, S.
E. (2011). Functional
network organization of the human brain. Neuron,
72, 66
- {{cite key="b71" doi="10.1016/j.neuron.2013.07.035" pmid="23972601" text="b71"}}  (2013). Power, J. D.,
Schlaggar, B. L.,
Lessov-Schlaggar, C.
N., & Petersen,
S. E. (2013).
Evidence for hubs in human functional brain networks.
Neuron, 79, 798–813.
10.1016/j.neuron.2013.07.035
- {{cite key="b72" doi="10.1101/2023.05.17.538593" pmid="38267534" text="b72"}}  (2023). Ragone, E.,
Tanner, J.,
Jo, Y.,
Esfahlani, F. Z.,
Faskowitz, J.,
Pope, M.,
Coletta, L.,
Gozzi, A., &
Betzel,
R. (2023).
Modular subgraphs in large-scale connectomes underpin spontaneous cofluctuation
“events” in mouse and human brains. bioR
- {{cite key="b73" doi="10.1101/2022.03.14.483878" pmid="39510071" text="b73"}}  (2022). Rajimehr, R.,
Xu, H.,
Farahani, A.,
Kornblith, S.,
Duncan, J.,
& Desimone,
R. (2022).
Functional architecture of cerebral cortex during naturalistic
movie-watching. bioRxiv. 10.1101/2022.03.14.483878
- {{cite key="b74" doi="10.1038/s41593-019-0510-4" pmid="31611705" text="b74"}}  (2019). Reid, A. T.,
Headley, D. B.,
Mill, R. D.,
Sanchez-Romero, R.,
Uddin, L. Q.,
Marinazzo, D.,
Lurie, D. J.,
Valdés-Sosa, P.
A., Hanson, S.
J., Biswal, B.
B., Calhoun,
V., Poldrack,
R. A., &
Cole, M.
W. (2019). Advancing
functional connectivity
- {{cite key="b75" doi="10.1089/brain.2012.0120" pmid="23442172" text="b75"}}  (2013). Ritter, P.,
Schirner, M.,
McIntosh, A. R.,
& Jirsa, V.
K. (2013). The virtual
brain integrates computational modeling and multimodal neuroimaging.
Brain Connectivity, 3,
121–145. 10.1089/brain.2012.0120
- {{cite key="b76" doi="10.1016/j.neuroimage.2014.05.069" pmid="24939340" text="b76"}}  (2014). Robinson, E. C.,
Jbabdi, S.,
Glasser, M. F.,
Andersson, J.,
Burgess, G. C.,
Harms, M. P.,
Smith, S. M.,
Van Essen, D. C.,
& Jenkinson,
M. (2014).
MSM: A new flexible framework for multimodal surface matching.
Neuroimage, 100,
414–426. 10.10
- {{cite key="b77" doi="10.1038/nn.4179" pmid="26595653" text="b77"}}  (2016). Rosenberg, M. D.,
Finn, E. S.,
Scheinost, D.,
Papademetris, X.,
Shen, X.,
Constable, R. T.,
& Chun, M.
M. (2016). A
neuromarker of sustained attention from whole-brain functional connectivity.
Nature Neuroscience, 19,
165–171. 10.1038/nn.41
- {{cite key="b78" doi="10.1016/j.neuroimage.2013.11.046" pmid="24389422" text="b78"}}  (2014). Salimi-Khorshidi, G.,
Douaud, G.,
Beckmann, C. F.,
Glasser, M. F.,
Griffanti, L.,
& Smith, S.
M. (2014). Automatic
denoising of functional MRI data: Combining independent component analysis and hierarchical
fusion of classifiers. Neuroimage
- {{cite key="b79" doi="10.1016/j.cognition.2013.07.002" pmid="23942350" text="b79"}}  (2013). Sargent, J. Q.,
Zacks, J. M.,
Hambrick, D. Z.,
Zacks, R. T.,
Kurby, C. A.,
Bailey, H. R.,
Eisenberg, M. L.,
& Beck, T.
M. (2013). Event
segmentation ability uniquely predicts event memory.
Cognition, 129,
241–255. 10.1016/j.cognition.2013.0
- {{cite key="b80" doi="10.1093/cercor/bhx179" pmid="28981612" text="b80"}}  (2018). Schaefer, A.,
Kong, R.,
Gordon, E. M.,
Laumann, T. O.,
Zuo, X.-N.,
Holmes, A. J.,
Eickhoff, S. B.,
& Yeo, B. T.
T. (2018).
Local-global parcellation of the human cerebral cortex from intrinsic
functional connectivity MRI. Cerebral Cortex,
2
- {{cite key="b81" doi="10.1073/pnas.2006436118" pmid="33495341" text="b81"}}  (2021). Scheid, B. H.,
Ashourvan, A.,
Stiso, J.,
Davis, K. A.,
Mikhail, F.,
Pasqualetti, F.,
Litt, B., &
Bassett, D.
S. (2021).
Time-evolving controllability of effective connectivity networks during seizure
progression. Proceedings of the National
- {{cite key="b82" doi="10.3758/bf03213801" pmid="10790977" text="b82"}}  (2000). Schwan, S.,
Garsoffky, B.,
& Hesse, F.
W. (2000). Do film cuts
facilitate the perceptual and cognitive organization of activity sequences?
Memory & Cognition, 28,
214–223. 10.3758/bf03213801
- {{cite key="b83" doi="10.1111/tops.12505" pmid="32459391" text="b83"}}  (2021). Shin, Y. S., &
DuBrow,
S. (2021).
Structuring memory through inference-based event segmentation.
Topics in Cognitive Science, 13,
106–127. 10.1111/tops.12505
- {{cite key="b84" doi="10.1038/ncomms12141" pmid="27424918" text="b84"}}  (2016). Simony, E.,
Honey, C. J.,
Chen, J.,
Lositsky, O.,
Yeshurun, Y.,
Wiesel, A.,
& Hasson,
U. (2016).
Dynamic reconfiguration of the default mode network during narrative
comprehension. Nature Communications, 7,
1–13. 10.1038/ncomms12141
- {{cite key="b85" doi="10.1016/j.neuroimage.2013.05.039" pmid="23702415" text="b85"}}  (2013). Smith, S. M.,
Beckmann, C. F.,
Andersson, J.,
Auerbach, E. J.,
Bijsterbosch, J.,
Douaud, G.,
Duff, E.,
Feinberg, D. A.,
Griffanti, L.,
Harms, M. P.,
Kelly, M.,
Laumann, T.,
Miller, K. L.,
Moeller, S.,
Petersen, S.,
Power, J.,
Salimi-Khorshi
- {{cite key="b86" doi="10.1016/j.tics.2019.05.004" pmid="31257145" text="b86"}}  (2019). Sonkusare, S.,
Breakspear, M.,
& Guo,
C. (2019).
Naturalistic stimuli in neuroscience: Critically acclaimed.
Trends in Cognitive Sciences, 23,
699–714. 10.1016/j.tics.2019.05.004
- {{cite key="b87" doi="10.1111/j.1467-9280.2007.01920.x" pmid="17576286" text="b87"}}  (2007). Speer, N. K.,
Zacks, J. M.,
& Reynolds, J.
R. (2007). Human brain
activity time-locked to narrative event boundaries. Psychological
Science, 18, 449–455. 10.1111/j.1467-9280.2007.01920.x
- {{cite key="b88" doi="10.3389/fphys.2012.00015" pmid="22347863" text="b88"}}  (2012). Tagliazucchi, E.,
Balenzuela, P.,
Fraiman, D.,
& Chialvo, D.
R. (2012). Criticality
in large-scale brain FMRI dynamics unveiled by a novel point process analysis.
Frontiers in Physiology, 3, 15. 10.3389/fphys.2012.00015
- {{cite key="b89" doi="10.1016/j.bpsc.2018.12.003" pmid="30691966" text="b89"}}  (2019). Tian, Y.,
Zalesky, A.,
Bousman, C.,
Everall, I.,
& Pantelis,
C. (2019).
Insula functional connectivity in schizophrenia: Subregions, gradients, and
symptoms. Biological Psychiatry: Cognitive Neuroscience and
Neuroimaging, 4, 399–408. 10.101
- {{cite key="b90" doi="10.1016/j.neuroimage.2013.05.041" pmid="23684880" text="b90"}}  (2013). Van Essen, D. C.,
Smith, S.
M.Barch, D.
M., Behrens, T. E.
J., Yacoub,
E., Ugurbil,
K., & WU-Minn HCP Consortium.
(2013). The WU-Minn Human Connectome project: An
overview. Neuroimage, 80,
62–79. 10.1016/j.neuroimage.2013.05.041
- {{cite key="b91" doi="10.1152/jn.00338.2011" pmid="21653723" text="b91"}}  (2011). Yeo, B. T. T.,
Krienen, F. M.,
Sepulcre, J.,
Sabuncu, M. R.,
Lashkari, D.,
Hollinshead, M.,
Roffman, J. L.,
Smoller, J. W.,
Zöllei, L.,
Polimeni, J. R.,
Fischl, B.,
Liu, H., &
Buckner, R.
L. (2011). The
organization of the human cerebral co
- {{cite key="b92" doi="10.1037/0033-2909.133.2.273" pmid="17338600" text="b92"}}  (2007). Zacks, J. M.,
Speer, N. K.,
Swallow, K. M.,
Braver, T. S.,
& Reynolds, J.
R. (2007). Event
perception: A mindbrain perspective. Psychological Bulletin,
133, 273. 10.1037/0033-2909.133.2.273
