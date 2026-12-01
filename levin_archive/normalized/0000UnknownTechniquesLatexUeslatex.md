---
title: "techniques"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownTechniquesLatex"
quality: "ok"
quality_reasons: ""
---

# techniques

Institito de F 'sica,
Universidad Aut 'onoma de San Luis Potos ', 'Alvaro Obreg 'on 64, Zona Centro, 78000 San Luis Potos ', M 'exico jurgen@ifisica.uaslp.mx, http://www.ifisica.uaslp.mx/ ,$ !$jurgen

## Abstract

In this course we will give examples for experimental techniques
used in particle physics experiments. After a short introduction,
we will discuss applications in silicon microstrip detectors, 
wire chambers, and single
photon detection in Ring Imaging Cherenkov (RICH) counters. A short discussion
of the relevant physics processes, mainly different forms of energy loss in 
matter, is enclosed.

 0 

## Introduction

In this course we will not try to reproduce standard text books about
detectors (see for example {{cite key="jurgen:fernow" text="jurgen:fernow"}} {{cite key="jurgen:kleinknecht" text="jurgen:kleinknecht"}}) and
descriptions of interaction with matter (a good summary can be found
in {{cite key="jurgen:pdg" text="jurgen:pdg"}}), 
covering in great details all aspects of experimental high energy physics.
Due to the time restrictions ($3 50 ,$ were assigned by
the organizers for this course) we will rather discuss examples on the
use of some detector families. The selection is highly biased, since
the author decided to use examples he knows best, e.g. he either worked on
some of the detectors directly, or they were part of an experiment he
participated in.

In a particle physics experiments detectors of various kinds are placed
downstream (some even upstream) of the fixed target or surrounding
a collision point of colliding beams. In general different detectors and 
electronic apparatus
are required to perform the different tasks most experiment require:
tracking, momentum analysis, particle identification, neutral particle 
detection, triggering, and data acquisition. Clearly a very important
part is also the analysis of data, which comes in two parts: the
event reconstruction, using all the detector information available (which 
requires for example a good alignment and calibration of all parts), and
the final physics analysis. All these pieces cannot live by them self,
to perform a successful experiment requires that all components, be it
hardware or software, work all together to reach the final goal: A good
and significant physics result.

Usually resources (both money and person-power) are limited when designing,
building and operating an experiment. Careful consideration is necessary
to decide, if some fancy or expensive detector is really necessary to
obtain the physics goals or if a simpler, less expensive version would be
sufficient, and the free resources can be applied to more essential parts
of the experiments. Sometimes there are also political constraints that
make a clear technical decision more complicated. All these arguments
hold for the hardware as well as for the software part of the experiment. 

In the following we will discuss generically MWPCs, 
the properties of a silicon microstrip
array used in the SELEX experiment, 
and a longer part about RICH detectors used in WA89, SELEX, and CKM.

## Multiwire Proportional and Drift Chambers

This section should be seen as an introduction to energy loss in matter
and its use for particle detection, with these devices as examples.

Long time ago Geiger invented his counter: A charged particle will ionize
gas, and the liberated electrons drift under the influence of an electric
field to a thin counting wire. Close to the wire the field is strong enough
to accelerate the electrons to ionize again further gas atoms or molecules
(gas multiplication).
In typical applications multiplication gains of $10^5$ or more can be obtained.
The electrons drift to the wire, producing there a fast signal which is
usually not resolved by the preamplifier, but the backwards drifting 
ions induce an additional, slower, signal, which can be easily detected.
 
=-1
Without any further consideration this will actually lead to a spark,
usually something not welcome (but in the 60's ``spark chambers'' where used
for particle detection), since in the multiplication avalanche not only 
ions, but also excited atoms or molecules are produced, which will de-excite
with the emission of a (UV)-photon, which can again ionize. Two tricks already
used by Geiger help to avoid this: 1) A sufficiently large resistor is included
in the HV line, so that the current drawn will lead to a voltage drop. 
2) The addition of so-called quencher gases, usually some alcohol, to the 
detector gas, who will absorb the UV-photons without being ionized.

In the 60's several groups, most famous the group around
Charpak at CERN, started to develop counters later known as MWPC: Instead
of one wire, a lot of wires are stretch parallel, with the electrons 
drifting to the nearest wire. This allows construction of larger
area detectors, something necessary in the time when people tried to develop
electronic detectors to replace the bubble chambers.
The resolution of the detector is given by the wire distance, and space
points can be obtained be putting MWPCs under different angles.
In practice the wire distance is limited to about $1 ,$ in small
size chambers, and even more in larger areas for two reasons: The wires
have to be stretched, supported by a strong frame, and, even stretched, 
electrostatic deflection has to be taken into account.

=-1
In the mid-60's, a new idea came up, first realized in Heidelberg by
Heintze and Walenta {{cite key="jurgen:Heintze" text="jurgen:Heintze"}}: 
If the time a particle passes the counting gas is known,
e.g. by using for example an scintillator somewhere in the experiment, 
the drift time of the electrons from the point of ionization to the wire
contains also space information. Putting the wires further apart, and
forming with cathodes a homogeneous electric field (with exception close
to the wire), a constant drift velocity in the order of several
$$ is observed. The resolution, limited by
the diffusion of the electrons, obtained with
drift chambers can be well below $100 ,$, even with drifts
of 10's of cm. The advantage is clearly the reduced number of wires and
readout channels, with the additional cost of the need of measuring the
drift time with some sort of TDC.

The energy loss of moderately charged particles (other than electrons)
in matter is primarily ionization. The mean rate of energy loss is given
by the Bethe-Bloch equation:

-dE = K z^2 Z 1 

Here $K$ is some constant, $ze$ the charge of the particle, $Z$ and $A$ 
the atomic number and charge of the medium, $T_ max$ the maximum 
energy of a free electron after one collision, $I$ the mean excitation
energy of the medium, and $$ is a correction factor; 
the other symbols have there usual obvious meaning. $dx$ is measured here in
units of $/ ,^2$.
The Bethe-Bloch formula only describes the mean energy loss; for finite
path lengths, there are significant fluctuations in the actual energy loss.
The distribution is skewed towards high values, described by the
Landau distribution. Only for a thick layer the distribution is nearly
Gaussian.
 
As seen from eq. , for $ 3$ the energy
loss has a so-called ``relativistic raise''. If the momentum of the particle
is known, this can be used to identify the particle. The problem is that
one has to sample the energy loss several times to be able to extract the
average loss (Landau!). This is explicitly done in so-called
``jet chambers''. An most up-to-date example is the OPAL central jet
chamber {{cite key="jurgen:opala" text="jurgen:opala"}} {{cite key="jurgen:opalb" text="jurgen:opalb"}} {{cite key="jurgen:opalc" text="jurgen:opalc"}}, 
where a normal track gets measured at 159 points, using 
$4 ,$ long wires spaced by $1 ,$. 
The 3-dim space information ($r$: wire number, $$: drift time,
$z$: charge division)
gets used to measure
the momentum (a magnetic field is present) and the total charge information
helps to identify the particle.
Another application is a TPC (Time Projection Chamber); the whole drift
volume contains only gas with parallel electrical and magnetic field 
(to reduce the diffusion), and the electrons drift to the end plates, where
wire or pads are used to obtain space information.

## Silicon Microstrip Detectors

In the 1980's, silicon microstrip detectors became used heavily in HEP.
They are absolutely necessary to measure properties of particles
containing charm and beauty quarks. Examples for very successful experiments
using this kind of detectors include E691 at Fermilab, WA82 at CERN,
and, in colliders, CDF, the 4 LEP experiments (Aleph, DELPHI, L3, OPAL), and
the HERA experiments. Today there are a lot of experiments using
silicon microstrips, with channel counts up to 1 million or more.

=-1
The detector allows to measure with a precision of down to a few $$
the one-dimensional position of a passing charged track. Newer devices,
the so-called pixel detectors, measure a two-dimensional position.
The detector uses as basic detection device a pn-junction, shown in 
fig. left,

a diode which is operated in blocking direction with a sufficiently high 
voltage so that the entire device is depleted, e.g. there are no free
electron-hole pairs (also called charge carriers). In one device several
(up to several thousand) of these pn-junctions are operated, arranged
in parallel strips. Should a charged particle pass through the detector
(see fig. right), new electron-hole pair are created
and one of the carrier types will drift towards the nearest strip. In 
Silicon, the energy loss $dE/dx 3.8 ,$, and the energy 
needed to create one electron-hole pair is 
$3.6 ,$The band gap in Silicon is only $1.1 ,$,
but Silicon is an indirect semiconductor., so in a
typically $300 ,$ thick detector about $310^4$ pairs will be
created. 

=-1
The construction of the detector itself seems to be under control today.
There are several companies available which will produce the silicon
detector with a well understood process. The smallest strip distance
used today is $10 ,$, so that the structure is actually much
simpler than the achieved sub-micron structures in todays semiconductor chips.
The real challenge in these detectors is the readout: Imagine a 
$5 ,5 ,$ detector with $10 ,$ strip 
distance: 5000 strips with there small signals have to be readout. Every
single strip needs a preamplifier, and some kind of signal detection like
a discriminator, otherwise noise will overwhelm the data acquisition.
To reduce the number of cables (anyway, how to have a cable 
every $10 ,$?) it would be nice to chain several channels 
together, at best even all 5000. The chips should then be clever enough only
to send a strip number to the data acquisition, e.g. the signal gets 
digitized and zero suppressed already at the detector.

=-1
A system like this, called SVX {{cite key="jurgen:lblsvx" text="jurgen:lblsvx"}}, 
was developed about 10 years ago by LBL for collider experiments (CDF),
and also used 
in WA89 {{cite key="jurgen:wa89silicon" text="jurgen:wa89silicon"}} and 
SELEX {{cite key="jurgen:prakash" text="jurgen:prakash"}} {{cite key="jurgen:selexsilicon" text="jurgen:selexsilicon"}}. 
The basic layout of the SVX system is shown in fig. .

The current is integrated onto a capacitor as long as $R_a$ is closed. The
charge is then transfered via a sequence of switch operations and compared
to a pre-stored charge. If the signal charge is bigger, the channel offers
its number to the readout. Up to 64 chips with 128 channels each can be
chained for readout. Since this chip was developed for collider, the fact
that the chip is integrating is not very important, since a clear cycle can
be performed before every collision. In fixed target operation it is not 
known when an interaction will happen, so in general the chip will integrate
several interactions until a clear cycle is performed, which has to be
closely coupled with the trigger of the experiment since during
a clear the detector is not sensitive. Depending on the beam rate, the
number of interactions and the sensitivity of the experiment to out-of-time
tracks, the
ratio of integration and clear time has to be optimized for the experiment.

=-1
The layout of a typical fixed target vertex detector is shown in 
fig. .

Tracks originating from the targets are transversing the silicon planes 
oriented in 4 different orientations (rotated by $45^$) to allow
the reconstruction of tracks in space. They eventually get fit to form
a vertex, and the obtained resolution is shown in
fig. .

At high momentum the resolution is limited by the strip distance, but at
lower momentum multiple scattering becomes more and more important.
Nevertheless, the fit takes all error contributions correctly into account,
as seen from a constant for all momenta. This is another lesson
to learn: more detectors is not always good.

Another nice example is the silicon drift detector. The device developed
for ALICE was presented in this workshop by E. Crescio {{cite key="jurgen:sildrift" text="jurgen:sildrift"}}.

## Ring Imaging Cherenkov Counters

### Introduction

Even though the basic idea of determining the velocity of charged particles
via measuring the Cherenkov angle was proposed in 1960 {{cite key="jurgen:ArtR" text="jurgen:ArtR"}},
and in 1977 a first prototype was successfully operated {{cite key="jurgen:desrich" text="jurgen:desrich"}},
it was only during the last decade that Ring Imaging Cherenkov (RICH) 
Detectors 
were successfully used in experiments. A very useful collection of 
review articles and detailed descriptions can be found in the proceedings
of three international workshops on this type of
detectors, which were held in 
1993 (Bari, Italy) {{cite key="jurgen:bari" text="jurgen:bari"}}, 
1995 (Uppsala, Sweden) {{cite key="jurgen:upsalla" text="jurgen:upsalla"}}, 
and 1998 (Ein Gedi, Israel) {{cite key="jurgen:israelproc" text="jurgen:israelproc"}}, respectively.

Charged particles with a velocity $v$ larger than the speed of light 
in a medium with refractive index $n$ will emit Cherenkov radiation under an
angle $$, given by {{cite key="jurgen:cherenkov" text="jurgen:cherenkov"}}

 = 1 

with $=v/c$, $c$ being the speed of light in vacuum.
The number of photons $N$ emitted per energy interval $dE$ and path length $dl$
is given by {{cite key="jurgen:franck" text="jurgen:franck"}}

d^2N = 
(1 - 1)
= ^2

or, expressed for a wavelength interval $d$,

d^2N
= 2 ^2 

By measuring the Cherenkov angle $$ one can in principle
determine the velocity
of the particle, which will, together with the momentum $p$ obtained via
a magnetic spectrometer, lead to the determination of the mass and therefor
to the identification of the 
particle.

Neglecting multiple scattering and energy loss in the medium, all the Cherenkov
light (in one plane) is parallel, and can therefor be focused (for small
$$) with a spherical mirror (radius $R$) onto a point, as shown in 
fig. . 

Since the emission is symmetrical in the azimuthal angle around the
particle trajectory, this leads to a ring of radius $r$ in the
focus, which is itself a sphere with radius $R/2$. The radius $r$ is given by 

r = R 

The dependence of the ring radius on the momentum for different particles
is shown in fig. 

Since the number of photons is , most of the light is
emitted in the VUV range. To fulfill equation ,
the refractive index has to be $n>1$, so there will be no Cherenkov radiation
in the x-ray region. Also it is very important to remember that $n$ is a 
function of the wavelength ($n=n()$, chromatic dispersion)
and most materials have a
absorption line in the VUV region, where $n$,
as shown in fig. , using Neon as example.

Since usually the
wavelength of the emitted photon is not measured, this leads to a smearing
of the measured ring radius, and one has to match carefully the wavelength
ranges which one wishes to use: Lower wavelengths gives more photons, but
larger chromatic dispersion.

A very useful formula is obtained by integrating eq. 
over $$ (or $E$),
taking into account all efficiencies etc., obtaining a formula for
the number of detected photons $N_ ph$ {{cite key="jurgen:desrich" text="jurgen:desrich"}}:

N_ ph = N_0 L ^2

where $N_0$ is an overall performance measure (quality factor) of the detector,
containing all the details (sensitive wavelength range, efficiencies), and
$L$ is the path length of the particle within the radiator. A `` very good''
RICH detector has $N_0=100 ,^-1$, which gives typically around
$10$ to $15$ detected photons ($N_ ph$) per $=1$ ring.

The usual construction of a RICH detector is to use a radiator length of
$L= R/2$, e.g. equal to the focal length; but any other configuration, like
folding the light path with additional (flat) mirrors is possible.

All the presented arguments and the drawing in fig. 
only work for small $$, which is always fulfilled in gases,
since $n$ only differs little from $1$. Also important is the fact, that,
should the particles not pass through 
the common center of curvature of mirror(s)
and focal spheres, the ring gets deformed to an ellipse or, in more extreme
cases, to a hyperbola. If the photon detector is able to resolve this, and the
resolution is needed for the measurement, these deviations from a perfect
circle have to be taken into account in determining the velocity $$.
In general this effect can be neglected, and all parallel particles (with
the same $$) will give the same ring in the focal surface, due to the
fact that all emitted Cherenkov light is parallel. The position of the 
ring center is determined by the angle of the tracks, not by their position.

In the following, we will describe two RICH detectors used in experiments,
and a new application for RICH detectors for a new, proposed experiment.
The author works or worked on all of them, so the selection is clearly biased.
Even so, we feel that they are good examples for the use of this kind
 of detectors.

### The CERN Omega-RICH

In the middle of the 1980's, first attempts were made to apply the
prototype results obtained by S 'eguinot and Ypsilantis {{cite key="jurgen:desrich" text="jurgen:desrich"}}
to experiments in a larger scale. One of these attempts was performed
at the CERN Omega facility in the West Hall. Experiments WA69 and WA82
tried to use this detector for there analysis, but only succeeded partly.
An overview about this history can be found in {{cite key="jurgen:wa89bari" text="jurgen:wa89bari"}}.
When in 1987 a new experiment, later named WA89, 
was proposed {{cite key="jurgen:wa89loi" text="jurgen:wa89loi"}} {{cite key="jurgen:wa89proposal" text="jurgen:wa89proposal"}}, an
important part was a necessary upgrade of this detector for the use by
this new experiment. Two main parts where changed: New photon detectors
using TMAE as photo sensitive component, and new mirrors to perform the
focusing. Details about the detector 

can be found 
in {{cite key="jurgen:wa89bari" text="jurgen:wa89bari"}} {{cite key="jurgen:doktorarbeit" text="jurgen:doktorarbeit"}} {{cite key="jurgen:wa89wire" text="jurgen:wa89wire"}} {{cite key="%
jurgen:wa89upsalla" text="jurgen:wa89upsalla"}} {{cite key="jurgen:wa89israel" text="jurgen:wa89israel"}}.

As seen in the overall layout of the detector (fig. ), a
RICH detector is basically a simple device: a big box, some mirrors at the
end, and photon-sensitive detectors at the entrance.

The real challenge is to combine all the parameters together to obtain 
a perfect match for the overall system.

=1
The size of the radiator box 
and the photon detector is given by the angular distribution of tracks which
have to be identified at the location of the detector. Since usually this
detector is placed behind a magnetic spectrometer, and the momentum spectrum
of the interesting tracks depends on the physics goals of the experiment,
the surfaces to cover have to be determined for every setup and experiment,
usually with Monte Carlo simulations during the design phase of the
experiment {{cite key="jurgen:doktorarbeit" text="jurgen:doktorarbeit"}}.
In the case of WA89, the mirror surface needed was
about $1 , 1.5 ,$, much smaller than the 
$4 , 6 ,$ covered by the original Omega-RICH. It was
therefor decided to replace only the central mirrors with smaller 
(as seen in fig. ),
higher surface quality mirrors to obtain better resolution.

The detector surface was calculated to be $1.6 ,0.8 ,$,
with a spatial resolution of a few millimeters for every detected photon.
The pixel size could therefor not be much bigger than also a few millimeters,
leading to about $100000$ pixels in the detector plane. The solution
was to build drift chamber (TPC) modules, 
shown in fig. , 

covering an area of
$35 , 80 ,$, and approximating the focal sphere
with a polygon of 5 modules. After passing a $3 ,$ thick quartz 
window (to reduce absorption), the photons hit TMAE
(see fig. ) molecules, 

converting via photo-effect into an single electron. TMAE is present
with a concentration of about $0.1 , is otherwise pure ethan. The use of a quartz window together with TMAE
as photo-sensitive gas leads that the detector is only sensitive in a small
wavelength range between $165 ,< <230 ,$, as
demonstrated in fig. .

TMAE has a very low vapor pressure, so that at ambient temperatures the
molecule is saturated within a gas. To obtain a short enough conversion
length of around $1 ,$ (otherwise the conversion would occur
to far away from the focal plane and lead to an addition contribution to
the resolution), the drift gas (ethane) is led through a bubbler, containing
TMAE liquid at $30^ ,$. 
This means that everything after the bubbler,
e.g. the whole detector including radiator box, had to be heated to
$40^ ,$ to avoid condensation. Other unpleasant properties
of TMAE include a high reactivity with Oxygen, producing highly 
electro-negative
oxides, which will attach an electron easily, change the drift velocity
by a factor of several thousand, leading to a loss of electrons. Since
the signal is a single electron (photo-effect!) this is catastrophic. The
counting gas had an Oxygen contents of $<1 ,$.

Mostly due to the presence of TMAE, the operation of this detector was 
not trivial. All parameters were monitored electronically, and
hardware limits on some critical
parameters (like temperature, Oxygen content of Ethane) lead to a automatic
shutdown of the detector, waiting for an expert to arrive in the experimental
hall.
 
Once the electron was released, it was drifting under the influence of an 
electric field of $1 ,$ 
(drift velocity $5.4 ,$) upwards or downwards 
over maximal $40 ,$ towards
$6 ,$ long counting wires (gold-coated tungsten, $15 ,$
diameter), spaced by $2.54 ,$. The two-dimensional 
spatial information about the
conversion point of the photon is obtained with the position of the wire and
the drift time of the electron. In total, 1280 wires were used in the
detector. An additional complication was that the charged particles itself
where passing through the chambers, leaving a $dE/dx$ signal of several
hundred electrons, which is to be compared to the single electron which is
our signal. This leads to increased requirements for the wire chambers
(sensitive, e.g. sufficient multiplication, to single electrons,
but no sparking with several hundred electrons) and to the preamplifier
electronic (not too much dead time after a big pulse).

The overall resolution allowed the separation of pions and kaons up to 
a momentum of about $100 ,c$, which was exactly the design goal.
This lead to a good number of physics 
results {{cite key="jurgen:wa94a" text="jurgen:wa94a"}} {{cite key="jurgen:wa89a" text="jurgen:wa89a"}} {{cite key="jurgen:wa89b" text="jurgen:wa89b"}} {{cite key="jurgen:wa89c" text="jurgen:wa89c"}} {{cite key="%
jurgen:wa94b" text="jurgen:wa94b"}} {{cite key="jurgen:wa89d" text="jurgen:wa89d"}} {{cite key="jurgen:wa89e" text="jurgen:wa89e"}} {{cite key="jurgen:wa89f" text="jurgen:wa89f"}} {{cite key="jurgen:wa89g" text="jurgen:wa89g"}} {{cite key="jurgen:wa89h" text="jurgen:wa89h"}},
which would not have been possible to obtain without the RICH detector.

### The SELEX Phototube RICH Detector

At Fermilab an new hyperon beam experiment, called SELEX, was proposed
in 1987 {{cite key="jurgen:selexproposal" text="jurgen:selexproposal"}}. The key elements to perform a successful
charmed-baryon experiments are 1) a high resolution silicon vertex detector
and 2) a extremely good particle identification system based on RICH.
During the following years, a prototype for the SELEX RICH was constructed and
tested successfully {{cite key="jurgen:protos" text="jurgen:protos"}}, 
based in some part on experience gained
by our Russian collaborators {{cite key="jurgen:sphinx" text="jurgen:sphinx"}} {{cite key="jurgen:sphinxnew" text="jurgen:sphinxnew"}}.
The real detector was constructed in 1993-1996, ready for the SELEX 
data taking period from July 1996 to September 1997.
First results for the final detector were reported in {{cite key="jurgen:elba" text="jurgen:elba"}},
and publications from this year contain all details and performance
descriptions of this detector {{cite key="jurgen:bigrichpaper" text="jurgen:bigrichpaper"}} {{cite key="jurgen:israel" text="jurgen:israel"}}.

A layout of the vessel is shown in fig. .

The radiator gas is Neon at atmospheric pressure and room
temperature (see fig. ), filled into the vessel with a
nice gas-system {{cite key="jurgen:gassystem" text="jurgen:gassystem"}}: 
First the vessel is flushed for about 1 day with 
$ CO_2$ (a cheap gas). After this 
the gas (mostly $ CO_2$ and little air) is pumped in a closed system
over a cold trap running at liquid Nitrogen temperature, freezing out
$ CO_2$ and the remaining water vapor. At the same time Neon gets filled
into the vessel to keep the pressure constant. This part of the procedure
takes about 1/2 day, and the vessel contains afterwards only Neon and 
about $100 ,$ of Oxygen which is removed by pumping the gas
over a filter of activated charcoal for a few hours, ending with an Oxygen
contents of $<10 ,$ in the radiator. After this all valves were
closed and the vessels sits there for the whole data taking of 
more than 1 year at a slight ($ 1 ,$)
overpressure.

=1
The mirror array at the end of the vessel is made of $11 ,$
low expansion glass, polished to an average radius of 
$R=(1982 5) ,$, coated with Aluminum and a thin overcoating
of $ MgF_2$, which gives $>85 , $155 ,$.
The quality of the mirrors was measured with the Ronchi
technique {{cite key="jurgen:ronchi" text="jurgen:ronchi"}} to assure a sufficient surface quality of the
mirrors. The total mirror array covers $2 , 1 ,$
and consists of 16 hexagonally shaped segments. The mirrors are fixed with
a 3-point mount consisting of a double-differential screw and a ball bearing
to a low mass honeycomb panel. The mirrors are mounted on one sphere, and
were aligned by sweeping a laser beam coming from the center of curvature
over the mirrors.

The photo detector is a hexagonally closed packed $89 32$ array of
2848 half-inch photomultipliers. A side view is shown in 
fig. .

In a $3 ,$ thick aluminum plate holes are drilled from both sides,
a $2 ,$ deep straight hole holds the photomultiplier, and 
a conical hole on the radiator side holds aluminized mylar Winston cones, 
which form on the radiator side hexagons, leading to a total coverage of the
surface. The 2848 holes are individually sealed with small quartz windows.
For the central region of the array, a mixture of Hamamatsu R760 and
FEU60 tubes were used, in the outside rows only FEU60 tubes are present.
The nearly 9000 cables (signal, hv, ground) are routed to the bottom (hv)
or top, where the signal cables are connected to 
preamp-discriminator-ecl-driver hybrid chips and finally readout via
standard latch modules.

A single event display of the detector is shown in 
fig. ,

demonstrating the clear multitrack capability and the low noise of this
detector. To analyze an event, the ring center is predicted via the known
track parameters, and a likelihood 
analysis {{cite key="jurgen:likeli" text="jurgen:likeli"}} for different hypothesis
(the momentum is known!) is performed to identify the particle. 
The final performance for this detector is shown in fig. .
The detector is nearly $100 , even below the proton threshold the efficiency is above $90 , In the SELEX offline analysis, the RICH is one of the first cuts applied
to extract physics results. SELEX presented already several results 
at conferences {{cite key="jurgen:selexa" text="jurgen:selexa"}} {{cite key="jurgen:selexb" text="jurgen:selexb"}} {{cite key="jurgen:selexc" text="jurgen:selexc"}} {{cite key="%
jurgen:selexd" text="jurgen:selexd"}} {{cite key="jurgen:selexe" text="jurgen:selexe"}} {{cite key="jurgen:selexf" text="jurgen:selexf"}}, and one paper is
submitted for publication {{cite key="jurgen:selexg" text="jurgen:selexg"}}.

### Two RICHes for the CKM Experiment

Last year a new experiment called CKM {{cite key="jurgen:ckmproposal" text="jurgen:ckmproposal"}} was proposed
at Fermilab.
The goal of the experiment is to measure the branching ratio for
$K^+ ^+ $ to an accuracy of $10 , is $10^-10$) to measure the CKM matrix element $V_td$.
To withstand the high expected physics background, the
experiment will use, in addition to a conventional magnetic spectrometer,
a velocity spectrometer consisting of two phototube RICH detectors, one
to measure the incoming $K^+$, the second the outgoing . The design
of the detectors is based on the SELEX RICH. The HEP group in San Luis
Potos ' is involved in the design, construction, and testing of
parts of these detectors.

## Acknowledgement

The author wishes to thank the organizers for the opportunity to present
this course. This work was partly financed by FAI-UASLP and CONACyT.
Figures , , and 
 
are reprinted from Nuclear Instruments and Methods A431, 
J. Engelfried et al., The SELEX Phototube RICH Detector, pages 53-69, 1999,
with permission from Elsevier Science.

R.C. Fernow, Introduction to experimental particle physics, Cambridge
University Press (1986).

K. Kleinknecht, Detectors for particle radiation, Cambridge University
Press, 2. english edition (1998).

C. Caso et al., Review of Particle Physics.
 Eur. Phys. J. C3 ,(1998) ,1-794. http://pdg.lbl.gov

A.H. Walenta, J. Heintze, B. Sch "urlein, 
 Nucl. Instr. Meth. 92 ,(1971) ,373.

H.M. Fischer et al., The OPAL Jet Chamber Full Scale Prototype.
 Nucl. Instr. Meth. A252 ,(1986) ,331-342.

H. Breuker et al.,
Particle Identification with the OPAL Jet Chamber in the Region of the 
Relativistic Rise.
 Nucl. Instr. Meth. A260 ,(1987) ,329.

R.D. Heuer, A. Wagner,
The OPAL Jet Chamber.
 Nucl. Instr. Meth. A265 ,(1988) ,11-19. 

P. Matthew, Construction and Evaluation of a high Resolution Silicon
Microstrip Tracking Detector and Utilization to determine Interaction
Vertices. Ph.D. Thesis, Carnegie-Mellon University, Pittsburg (1997). 

S.A. Kleinfelder et al., Lawrence Berkeley Laboratory Note.

W. Br "uckner et al., 
Silicon $$-strip detectors with SVX-chip readout.
 Nucl. Instr. Meth. A348 ,(1994) ,444-448.

J. Russ, et al., IEEE Trans. Nucl. Sci. NS36 ,(1989) ,471.

E. Crescio, The ALICE Silicon Drift Detector. These proceedings.

 A. Roberts, 
 Nucl. Instr. and Meth. 9 ,(1960) ,55.

 J. S 'eguinot and T. Ypsilantis,
 Nucl. Instr. and Meth. 142 ,(1977) ,377.

E. Nappi, T. Ypsilantis (Eds.), 
Proceedings of the First Workshop on Ring Imaging Cherenkov Detectors. 
 Nucl. Instr. and Meth. A343 ,(1994) ,no. ,1.

T. Ekel "of (Ed.), 
Proceedings of the Second International Workshop on 
Ring Imaging Cherenkov Detectors.
 Nucl. Instr. and Meth. A371 ,(1996) ,no. ,1/2.

A. Breskin, R. Chechik, T. Ypsilantis (Eds.), 
Proceedings of the Third International Workshop on 
Ring Imaging Cherenkov Detectors. 
 Nucl. Instr. and Meth. A433 ,(1999) ,no. ,1/2.

P.A. Cherenkov, Phys. Rev. 52 ,(1937) ,378.

I. Frank, I. Tamm, C. R. Acad. Sci. URSS 14 ,(1937) ,109.

 A. Bideau-Mehu et al., 
 J. Quant. Spectrosc. Radiat. Transfer 25 ,(1981) ,395.

H.-W. Siebert et al., 
 Nucl. Instr. and Meth. A343 ,(1994) ,60.

J. Engelfried et al., 
A high-statistics experiment on the U(3100) and on charmed-strange baryons.
 Letter of Intent CERN/SPSC/87-8, SPSC/I165 ,(1987).

A. Forino et al., 
Proposal for a new hyperon beam experiment at the CERN SPS using the 
Omega facility.
 CERN/SPSC/87-43, SPSC/P233 ,(1987).

J. Engelfried, Ph.D. Thesis, Heidelberg University (1992), unpublished.

W. Beusch et al., 
 Nucl. Instr. and Meth. A323 ,(1992) ,373.

U. M "uller et al., 
 Nucl. Instr. and Meth. A371 ,(1996) ,27.

U. M "uller et al., 
 Nucl. Instr. and Meth. A433 ,(1999) ,71.

R.A. Holroyd et al., 
 Nucl. Instr. and Meth. A261 ,(1987) ,440.

WA94 Collaboration, S. Abatzis et al., 
Strange Particle Production in Sulphur-Sulphur Interactions at 
$200 ,c$ per Nucleon.
 Nucl. Phys. A256 ,(1994) ,499c-502c.

WA89 Collaboration, M.I. Adamovich et al., 
Measurement of the polarization of , , ,
and produced in a beam of $330 ,c$.
 Z. Phys. A350 ,(1995) ,379-386.

WA89 Collaboration, M.I. Adamovich et al., 
Measurement of the $_c^0$ lifetime.
 Phys. Lett. B358 ,(1995) ,151-161. 

hep-ex/9507004. 

WA89 Collaboration, M.I. Adamovich et al., 
 production by , and neutrons in the 
hyperon beam experiment at CERN.
 Z. Phys. C76 ,(1997) ,35-44.

WA94 Collaboration, S. Abatzis et al.,
Charged Particle Production in $S$--$S$ Collisions at $200 ,$c per 
Nucleon.
 Phys. Lett. B412 ,(1997) ,148.

WA89 Collaboration, M.I. Adamovich et al., 
First observation of the decay mode of the 
hyperon.
 Eur. Phys. J. C5 ,(1998) ,621-624. 

hep-ex/9710024.

WA89 Collaboration, M.I. Adamovich et al., 
Charge asymmetries for $D$, $D_s$ and $_c$ production in 
--nucleus interactions at $340 ,c$.
 Eur. Phys. J. C8 ,(1999) ,593-601. 
 hep-ex/9803021. 

WA89 Collaboration, M.I. Adamovich et al., 
First Observation of --$e^-$ elastic scattering in the 
hyperon beam experiment WA89 at CERN.
 Eur. Phys. J. C8 ,(1999) ,59-66. 

WA89 Collaboration, M.I. Adamovich et al., 
Production of resonances in induced reactions at 
$345 ,c$.
Accepted in Eur. Phys. J. C.

hep-ex/9907021.

WA89 Collaboration, M.I. Adamovich et al., 
Determination of the Total $c$ Production Cross Section in 
$340 ,$c --Nucleus Interactions.
Submitted to Eur. Phys. J. C.

hep-ex/9908061.

J. Russ et al., A proposal to construct SELEX, Fermilab P781 ,(1987), 
unpublished. J. Russ, Nucl. Phys. A585 ,(1995) ,99.

 
M.P. Maia et al.,
 Nucl. Instr. and Meth. A326 ,(1993) ,496. 

V.A. Dorofeev et al., 
 Physics of Atomic Nuclei 57 ,(1994) ,227.

A. Kozhevnikov et al., 
 Nucl. Instr. and Meth. A433 ,(1999) ,164.

 J. Engelfried et al.,
 Nucl. Instr. and Meth. A409 ,(1998) ,439.

J. Engelfried et al.,
 Nucl. Instr. and Meth. A431 ,(1999) ,53-69.

hep-ex/9811001.

J. Engelfried et al., 
 Nucl. Instr. and Meth. A433 ,(1998) ,149.

R. Richardson and R. Schmitt, 
 Adv. in Cryo. Eng. 41B ,(1996) ,1907.

 
L. Stutte, J. Engelfried and J. Kilmer,
 Nucl. Instr. and Meth. A369 ,(1996) ,69.

 U. M "uller et al.,
 Nucl. Instr. and Meth. A343 ,(1994) ,279.

A. Kushnirenko, for the SELEX Collaboration,
Charm Physics Results from SELEX.
 Proceedings of Heavy Quark 98. 

SELEX Collaboration, I. Eschrich et al., 
Hyperon Physics Results from SELEX.
 Proceedings of Heavy Quark 98.
 hep-ex/9812019. 

SELEX Collaboration, V. Kubarovski et al., 
Radiative Width of the $a2$ Meson.
 Proceedings of ICHEP 98.
 hep-ex/9901014. 

SELEX Collaboration, J. Russ et al.: 
First Charm Hadroproduction Results from SELEX.
 Proceedings of ICHEP 98. hep-ex/9812031.

SELEX Collaboration, F.G. Garcia, S.Y. Jun et al.,
First Charm Baryon Physics from SELEX (E781).
 Proceedings of DPF99. hep-ex/9905003.

SELEX Collaboration, M. Iori et al.,
Charm hadroproduction results from Selex.
 Proceedings of EPS-HEP99. hep-ex/9910039.

SELEX Collaboration, S.Y. Jun et al., 
Observation of the Cabibbo-suppressed decay $_c^+ pK^-^+$.
Submitted to Phys. Rev. Lett. hep-ex/9907062.

R. Coleman et al., 
CKM -- Charged Kaons at the Main Injector -- 
A proposal for a Precision Measurement of the Decay 
$K^+ ^+ $ and
Other Rare $K^+$ Processes at Fermilab Using the Main Injector.
 FERMILAB-P-0905 (1998), unpublished.

## Bibliography

- {{cite key="jurgen:fernow" text="jurgen:fernow"}}  ().
- {{cite key="jurgen:kleinknecht" text="jurgen:kleinknecht"}}  ().
- {{cite key="jurgen:pdg" text="jurgen:pdg"}}  ().
- {{cite key="jurgen:Heintze" text="jurgen:Heintze"}}  ().
- {{cite key="jurgen:opala" text="jurgen:opala"}}  ().
- {{cite key="jurgen:opalb" text="jurgen:opalb"}}  ().
- {{cite key="jurgen:opalc" text="jurgen:opalc"}}  ().
- {{cite key="jurgen:lblsvx" text="jurgen:lblsvx"}}  ().
- {{cite key="jurgen:wa89silicon" text="jurgen:wa89silicon"}}  ().
- {{cite key="jurgen:prakash" text="jurgen:prakash"}}  ().
- {{cite key="jurgen:selexsilicon" text="jurgen:selexsilicon"}}  ().
- {{cite key="jurgen:sildrift" text="jurgen:sildrift"}}  ().
- {{cite key="jurgen:ArtR" text="jurgen:ArtR"}}  ().
- {{cite key="jurgen:desrich" text="jurgen:desrich"}}  ().
- {{cite key="jurgen:bari" text="jurgen:bari"}}  ().
- {{cite key="jurgen:upsalla" text="jurgen:upsalla"}}  ().
- {{cite key="jurgen:israelproc" text="jurgen:israelproc"}}  ().
- {{cite key="jurgen:cherenkov" text="jurgen:cherenkov"}}  ().
- {{cite key="jurgen:franck" text="jurgen:franck"}}  ().
- {{cite key="jurgen:wa89bari" text="jurgen:wa89bari"}}  ().
- {{cite key="jurgen:wa89loi" text="jurgen:wa89loi"}}  ().
- {{cite key="jurgen:wa89proposal" text="jurgen:wa89proposal"}}  ().
- {{cite key="jurgen:doktorarbeit" text="jurgen:doktorarbeit"}}  ().
- {{cite key="jurgen:wa89wire" text="jurgen:wa89wire"}}  ().
- {{cite key="%
jurgen:wa89upsalla" text="jurgen:wa89upsalla"}}  ().
- {{cite key="jurgen:wa89israel" text="jurgen:wa89israel"}}  ().
- {{cite key="jurgen:wa94a" text="jurgen:wa94a"}}  ().
- {{cite key="jurgen:wa89a" text="jurgen:wa89a"}}  ().
- {{cite key="jurgen:wa89b" text="jurgen:wa89b"}}  ().
- {{cite key="jurgen:wa89c" text="jurgen:wa89c"}}  ().
- {{cite key="%
jurgen:wa94b" text="jurgen:wa94b"}}  ().
- {{cite key="jurgen:wa89d" text="jurgen:wa89d"}}  ().
- {{cite key="jurgen:wa89e" text="jurgen:wa89e"}}  ().
- {{cite key="jurgen:wa89f" text="jurgen:wa89f"}}  ().
- {{cite key="jurgen:wa89g" text="jurgen:wa89g"}}  ().
- {{cite key="jurgen:wa89h" text="jurgen:wa89h"}}  ().
- {{cite key="jurgen:selexproposal" text="jurgen:selexproposal"}}  ().
- {{cite key="jurgen:protos" text="jurgen:protos"}}  ().
- {{cite key="jurgen:sphinx" text="jurgen:sphinx"}}  ().
- {{cite key="jurgen:sphinxnew" text="jurgen:sphinxnew"}}  ().
- {{cite key="jurgen:elba" text="jurgen:elba"}}  ().
- {{cite key="jurgen:bigrichpaper" text="jurgen:bigrichpaper"}}  ().
- {{cite key="jurgen:israel" text="jurgen:israel"}}  ().
- {{cite key="jurgen:gassystem" text="jurgen:gassystem"}}  ().
- {{cite key="jurgen:ronchi" text="jurgen:ronchi"}}  ().
- {{cite key="jurgen:likeli" text="jurgen:likeli"}}  ().
- {{cite key="jurgen:selexa" text="jurgen:selexa"}}  ().
- {{cite key="jurgen:selexb" text="jurgen:selexb"}}  ().
- {{cite key="jurgen:selexc" text="jurgen:selexc"}}  ().
- {{cite key="%
jurgen:selexd" text="jurgen:selexd"}}  ().
- {{cite key="jurgen:selexe" text="jurgen:selexe"}}  ().
- {{cite key="jurgen:selexf" text="jurgen:selexf"}}  ().
- {{cite key="jurgen:selexg" text="jurgen:selexg"}}  ().
- {{cite key="jurgen:ckmproposal" text="jurgen:ckmproposal"}}  ().
