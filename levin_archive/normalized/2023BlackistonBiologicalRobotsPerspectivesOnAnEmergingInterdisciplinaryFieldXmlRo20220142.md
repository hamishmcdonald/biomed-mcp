---
title: "Biological Robots: Perspectives on an Emerging Interdisciplinary Field"
year: "2023"
doi: "10.1089/soro.2022.0142"
source_format: "xml"
source_path: "levin_archive\papers\2023BlackistonBiologicalRobotsPerspectivesOnAnEmergingInterdisciplin.xml"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "hybrid"
---

# Biological Robots: Perspectives on an Emerging Interdisciplinary Field

## Abstract

Advances in science and engineering often reveal the limitations of classical approaches initially used to understand, predict, and control phenomena. With progress, conceptual categories must often be re-evaluated to better track recently discovered invariants across disciplines. It is essential to refine frameworks and resolve conflicting boundaries between disciplines such that they better facilitate, not restrict, experimental approaches and capabilities. In this essay, we address specific questions and critiques which have arisen in response to our research program, which lies at the intersection of developmental biology, computer science, and robotics. In the context of biological machines and robots, we explore changes across concepts and previously distinct fields that are driven by recent advances in materials, information, and life sciences. Herein, each author provides their own perspective on the subject, framed by their own disciplinary training. We argue that as with computation, certain aspects of developmental biology and robotics are not tied to specific materials; rather, the consilience of these fields can help to shed light on issues of multiscale control, self-assembly, and relationships between form and function. We hope new fields can emerge as boundaries arising from technological limitations are overcome, furthering practical applications from regenerative medicine to useful synthetic living machines.

## Introduction

Multidisciplinary research programs have the potential to generate important advances both within and between established fields; the integration of existing ideas and techniques among researchers with diverse backgrounds often leads to new approaches and new questions. This can be seen in biological robotics, where living materials are being used to build new kinds of robotic devices. Progress in this nascent field will depend on the development of a shared lexicon, as many terms central to biology and robotics lack operational definitions and can have multiple, sometimes incompatible, interpretations when referenced by different fields. For example, what at its essence is a robot? Machine? Organoid? Organism? How these terms are used is contingent upon many factors, including disciplinary training, journal readership, reviewers, classical terminology, and the target audience.

Debates surrounding biological robotics and its nomenclature can be observed in articles, at conferences, in the popular press, and increasingly on social media. Here, we provide individual perspectives on specific questions and critiques raised across disciplines with respect to our recent work on biological robots. This essay is not meant to serve as a review of biological robots, biorobotics, or artificial intelligence (AI)-designed biology at large, but rather to provide our perspectives on specific key issues that have been raised with regard to our research program and related forthcoming technologies. The individual viewpoints of our interdisciplinary team are sometimes nonoverlapping, yet are integrated toward the overarching goal of improving frameworks for future research, and identifying areas in which dichotomous thinking creates artificial boundaries in understanding.

## Dovetailing Developmental Biology and Robotics (Blackiston Commentary)

Biorobotics and materials synthetic biology are relatively young disciplines, with both witnessing a surge in progress across the preceding decade.{{cite key="B1" label="1." text="1."}} Approaches, model systems, and goals are myriad, combining elements of bioengineering, stem cell biology, molecular biology, computer science, engineering, neuroscience, and robotics. My work lies at the intersection of these fascinating disciplines, building self-motile biological machines from the ground up from both user and AI-inspired anatomies, engineered for a specific purpose.{{cite key="B7" doi="10.1126/scirobotics.abf1571" pmid="34043553" label="7." text="7."}} While these results have engendered broad support from the scientific community and general public, several pointed critiques have been raised by members of the developmental biology community across social media platforms,{{cite key="B10" label="10." text="10."}} which are important when framing the work both within the discipline and to those outside the field. As several of these points are valid, the current author offers here their view on the respective topics, which does not necessarily reflect the view of the other co-authors.

The most common point of discussion is that the system is not a robot nor engineered, it is what developmental biologists traditionally define as an animal cap,{{cite key="B11" doi="10.1385/1-59259-678-9:1" pmid="10503220" label="11." text="11."}} a region of developing frog embryo that gives rise to epidermis and neural tissue in the native system. This position has merit, yet indicates a narrow view of the work and fails to acknowledge the diverse biological machines produced by the design pipeline. The initial research study was comparable to several biohybrid robots, which use a combination of synthetic scaffolds and cardiac muscle-based actuation to generate forward locomotion.{{cite key="B18" label="18." text="18."}} Using these same muscle-based actuators, my designs replaced the synthetic scaffolds with living materials, creating a combination of modified animal cap- and muscle-derived tissues.{{cite key="B8" doi="10.1073/pnas.1910837117" pmid="31932426" label="8." text="8."}}

In the follow-up work, the team explored the use of motile cilia-based actuation, small hairlike structures naturally present on the surface of tadpole epidermis.{{cite key="B7" doi="10.1126/scirobotics.abf1571" pmid="34043553" label="7." text="7."}},{{cite key="B9" doi="10.1073/pnas.2112672118" pmid="34845026" label="9." text="9."}} The simplest of these designs are indeed spherical animal caps, a point acknowledged in the article, which were used to quantify metrics of velocity and life span of ciliated tissues and further advance several computational models. However, the author's view is that this approach represents an advance in materials synthetic biology rather than developmental biology. Tissues and cells were leveraged as materials to create a sliding scale of design, from fully muscle actuated to fully cilia actuated, as well as combinations of the two, and from non-shaped spheroids to carefully designed anatomies with multiple tissue types placed at specific locations (Fig. 1).

Related to this first point is the idea that the locomotive behavior of animal cap-derived tissue is a known phenomenon, a position with which I am in agreement. The fact that ciliated tissues generate sufficient flow to create motion has been reported in the literature for decades,{{cite key="B23" doi="10.1093/nar/gky771" pmid="30165493" label="23." text="23."}} and the current author would not claim to have discovered something new or unexpected in the system. To the contrary, the results indicate that the cilia and muscle actuators behave like windup toys in a predictable and stereotyped manner, a feature which was leveraged with modeling to simulate how individual, and groups, of biological machines will behave *in vitro*.

It is precisely through manipulation of these known and stereotyped behaviors that we were able to generate kinematic self-replication,{{cite key="B9" doi="10.1073/pnas.2112672118" pmid="34845026" label="9." text="9."}} a fragile process requiring careful titration of several input variables from the investigator. Thus, the innovation comes not from novel developmental insight, but rather using these known systems as living materials, enhancing, or changing movement and behavior through anatomical design by placing actuators at specific locations, or by manually layering tissues into novel configurations. A future goal remains better control of the design process to generate motion and behaviors, which would not be predicted in traditional animal caps.

Similarly, there has been controversy when using the name xenobots to describe the biological machines, as it represents a rebranding of the established animal cap nomenclature. This author avoids the term xenobot as it is a nontechnical descriptor, and one that was not used in the first article, nor the third following community feedback. However, an umbrella term remains necessary to capture the full design space of the research program, which includes cilia and muscle-based actuation, various tissue geometries, sizes, and in the future, cells derived from diverse taxa. Internally, team members disagree regarding the correct vocabulary to describe the system. These terms include: reconfigurable organisms, computer-designed organisms, biobots, xenobots, engineered living systems, biological robots, and biomachines, with the latter being the present author's preferred term as it captures the full range of design space.

Additionally, this term should only be applied to the system where motility is rationally designed or used to complete human specified work, and an unmodified animal cap, or the differentiated mucociliary organoid,{{cite key="B24" doi="10.3791/61604" pmid="32804169" label="24." text="24."}},{{cite key="B26" doi="10.1016/B978-0-12-397944-5.00010-9" pmid="23522471" label="26." text="26."}} should be labeled as such where applicable. Finally, while reconfigurable organism is the specific nomenclature used in the articles, this term is also problematic as biologists currently have no operational definition of the word organism,{{cite key="B30" doi="10.1111/j.1469-185X.2008.00057.x" pmid="18947335" label="30." text="30."}},{{cite key="B31" doi="10.1086/656905" pmid="21243964" label="31." text="31."}} with some arguing the term is without technical meaning (the current author does not consider the designs organisms by any definition).{{cite key="B32" label="32." text="32."}}

There has also been dispute when using the terms “machine” and “robot” to describe the designs. Here, I must respectfully disagree with some members of the developmental biology community. Across this multidisciplinary research process, the author has come to appreciate that robots are defined by their rational design, autonomy, and ability to do human specified work, rather than by the fabrication materials. Indeed, many robots are constructed from nonintuitive components including cardiac powered biohybrid designs,{{cite key="B20" doi="10.1039/c2lc40338b" pmid="22976544" label="20." text="20."}},{{cite key="B22" doi="10.1073/pnas.1401577111" pmid="24982152" label="22." text="22."}},{{cite key="B33" doi="10.1126/scirobotics.aat4440" pmid="33141706" label="33." text="33."}} pinecone and oat seed robots driven by hygromorphic actuators,{{cite key="B36" doi="10.1162/artl_a_00310" pmid="32027530" label="36." text="36."}},{{cite key="B37" label="37." text="37."}} liquid droplets,{{cite key="B38" doi="10.1162/ARTL_a_00243" pmid="28985113" label="38." text="38."}} and a light-driven *Caenorhabditis elegans* RoboWorm,{{cite key="B42" doi="10.1126/scirobotics.abe3950" pmid="34193562" label="42." text="42."}} to name but a few.

In this framing, there is little difference between a biohybrid robot constructed from a synthetic soft-scaffold and muscle tissue and one constructed from a living soft-scaffold and muscle tissue. Both are designed for a human purpose, fabricated, and evaluated for performance, and both function through predictable open-loop control systems. As progress continues toward allowing our designs to sense and respond to their environment, their definition will begin to skew from biomachine toward biobot proper. These principles and continued exposure to the robotics field have been rewarding and inspiring for the author, who hopes members of other communities will likewise have an open mind when discussing the discipline.

Beyond the immediate science, an important point of discourse surrounding this research relates to the larger issue of science communication, in its many forms and venues.{{cite key="B43" doi="10.1038/nbt0609-514" pmid="19513051" label="43." text="43."}} How, and where, should one promote one's own findings to both the scientific community and general public in an increasingly digital age? Our current research has been fortunate to receive significant visibility from the popular press, in both written and video formats. Engaging with these venues remains up to the investigator and there exists potential for both scientific benefit and risk with either course of action. Sensationalism, especially in headlines, drives traffic and revenue for periodicals, and a resistance to commentary with the popular press removes an important check to accurately reporting one's results.

Specifically, several periodicals have implied, or state definitively, that the system contains various degrees of cognition, or that the cells spontaneously generate novel functionality and behaviors rather than being designed by an investigator. However, as the scientist who envisioned and constructed all of the *in vitro* designs to date, the data do not support these speculations. Correcting these statements *post hoc* becomes challenging as the articles are often managed by a website publisher, meaning the original journalist no longer has editorial oversight of the piece. In other cases, publishers have been unwilling to address concerns, and the present author has removed their name from several articles, which misrepresent the research findings.

This is not a solution, however, as the incorrect message remains public facing in perpetuity. Further, close engagement with popular press represents a potential conflict of interest, as the investigator is both producing and selling the product, effectively creating a non-reliable narrator and eroding trust in the discipline at large.{{cite key="B44" label="44." text="44."}} While the current author maintains caution when engaging with the press, it is also a reality that these venues generate value as privatized funding sources become increasingly common.

Finally, peer review, both during publication and through subsequent dissemination of the work remains essential to the research process. Presently, we have witnessed this review moving from the realm of grants, articles, and conferences into the digital world in the form of social media. The benefits here are many; investigators can rapidly reach a large community when sharing ideas, troubleshooting methods, creating a professional network, and providing scientific critique. However, there is also danger when scientific critique is built on an emotional response toward an individual rather than rational analysis of a result.{{cite key="B45" doi="10.1371/journal.pcbi.1007513" pmid="32040507" label="45." text="45."}}

As a community, we should continue to assume the best in our colleagues. Should a particular result or finding appear misplaced, one's goal should always be to improve the science rather than tear down an individual, and mentorship remains essential to members at all levels of academic positions. However, it is also necessary that scientists separate speculation from data, and we must absolutely hold our colleagues to the highest standards if we are to maintain public trust in scientific results. The current author has had to learn scientific communication on the fly, falling short on several occasions, and continues to appreciate the community feedback as he develops in this space.

## From Strange Feet to Strange Machines (Kriegman Commentary)

In Jewish folklore and Greek mythology, it's relatively easy to create an intelligent robot: Simply combine mud (Golem) or sculpt ivory (Galatea) into the right shape. Without divine intervention, it's much harder to bring inanimate objects to life. Transforming containers of fluids and elastomers into a wiggling soft robot requires careful design and precise manufacturing.{{cite key="B46" doi="10.1038/nature19100" pmid="27558065" label="46." text="46."}} To get such a robot to do something else besides wiggling in place is exceedingly difficult.

So, why not start with living materials instead? In the “xenobots” project,{{cite key="B7" doi="10.1126/scirobotics.abf1571" pmid="34043553" label="7." text="7."}} that's exactly what we did. Creating a self-powered, self-driving, self-repairing, self-replicating robot (Table 1) was not trivial—doing so required careful planning, design, and construction—but it was, in essence, as simple as combining and sculpting the right material into the right shape. In our case, the right material was *Xenopus* cells and the right shape was one that, in computer simulations, maximized the likelihood of generating an interesting nonrandom behavior, such as forward locomotion.

This raises a tricky question: At what point do living tissues become a robot? Indeed, there are many different pieces of a developing animal that, when isolated from the host, can move and sense on their own. Parts of animals are not robots. However, once we artificially combine and shape them to render desired behaviors, they are no longer merely animal parts, they become artifacts: artificial yet fully biological robots.

If removed from early frog embryos, a small piece of ectoderm called the animal cap will mature to form a ball of skin covered in motile cilia, which can propel the ball forward through water. Early tadpoles glide around the same way, at the same speed as this explanted tissue. However, there are several ways to deflect (or “program”) the system away from its natural behavior. In our work to date, we have shaped these tissues into quadrupeds, bipeds, pyramids, toruses, semi-toroids, and various other nonspherical body shapes (Fig. 1). In some designs, we removed cilia entirely and relied instead on localized patches of cardiac tissue to produce volumetric actuation. Different body shapes, and different admixtures of tissue types, resulted in different (and thus artificial) behaviors.

The resulting “xenobots” are *autonomous*: they are able to maintain their structure (and thus function) without human intervention and exhibit a diverse array of behavioral repertoires. They are also *adaptive*: xenobots can repair their structure after significant damage. But are they *intelligent*?

The xenobots reported to date have no known mechanism of sensor–motor coordination. All the cells within a xenobot can sense and act and talk to their neighbors, but xenobots as a whole do not exhibit perceptive (sense-guided) behavior: Their movement is consistent with models of blindly actuating bundles of motors (open-loop control). Their healing is consistent with models of blindly adhering bundles of sticky particles. Sometimes xenobots appear to behave perceptively: They suddenly “decide” to turn around, or they become “interested” in an object and “examine” it repeatedly. However, the very same behaviors are manifested by quasi-stable bundles of motors when tipped into a new orientation.{{cite key="B47" doi="10.1109/RoboSoft48309.2020.9116004" label="47." text="47."}} This is the problem of ascribing a capacity to an agent solely on the basis of its behavior. But this does not preclude future xenobots from genetic modifications that give rise to sense-guided behavior, action alternatives, memory, learning, and other increasingly cognitive behaviors.

Formally, we have referred to xenobots as reconfigurable organisms, a nod to reconfigurable modular robots{{cite key="B48" label="48." text="48."}},{{cite key="B49" label="49." text="49."}} in which robot modules (like the cells within a frog embryo) can be attached, detached, and rearranged to form new structures (configurations). As biorobotics researchers begin to reconfigure other organisms, the term “xenobot” might be reserved to describe a particular subset of reconfigurable organisms. If biological robots are one day built out of cells harvested from the African elephant (*Loxodonta*) instead of the African clawed frog (*Xenopus laevis*), then perhaps they will be called “loxobots” instead of “xenobots.”

(This is not to say the choice of “frog modules” was entirely arbitrary. Developing frog eggs, and xenobots derived from them, survive in fresh water without food; mammalian-derived robots such as loxobots would require special media with growth factors and nutrients and precisely tuned CO2 levels.) There is also the possibility of chimeras (mixtures of species) and biohybrids (mixtures of living and artificial materials). Any one of the creatures in this menagerie is just as likely to invoke the literal interpretation of xenobots: “strange robots.”

Whether we call them robots or organisms, and whether or not they become chimeras or cyborgs, designing and optimizing such systems is not only strange but also extremely nonintuitive. To make the design problem tractable for human minds, the solution space must be winnowed down to a vanishingly small subset of possible forms and functions. Breaking free from design constraints imposed by human cognitive limits would greatly widen our search for useful technologies and new knowledge, but it will by definition require nonhuman assistance. Computational tools (old{{cite key="B8" doi="10.1073/pnas.1910837117" pmid="31932426" label="8." text="8."}},{{cite key="B50" label="50." text="50."}} and new{{cite key="B9" doi="10.1073/pnas.2112672118" pmid="34845026" label="9." text="9."}},{{cite key="B55" label="55." text="55."}}) are poised to help.

We used computers to rapidly generate a diversity of buildable xenobot forms that maximized a desired behavior and maintained that behavior across a range of simulated conditions (Fig. 2). This led us into parts of design space human engineers typically do not wander. There, we not only found creative xenobot designs (fractals, strange asymmetries, and porous structures) but also new biological design principles (e.g., how the right morphology can cohere the noisy actions of its parts).

Exploring this space in simulation allowed us to filter out billions of bad designs before attempting to build them in reality. This greatly improved efficiency in the wetlab and reduced biowaste. But this process can be energy-intensive and its carbon footprint grows with each second of simulation time. This is arguably the most pressing ethical concern of xenobot research. Future work should thus strive to encode xenobot design space such that, instead of meandering through random design variants,{{cite key="B58" label="58." text="58."}} gradients can be efficiently followed toward optimal solutions.{{cite key="B59" label="59." text="59."}} If successful, this move from trial-and-error to gradient descent could reduce processing time, and thus carbon footprint, by several orders of magnitude.

Biological robots, however efficiently designed, may never become a viable technology. This fact can get lost in the rhetoric surrounding xenobots. When engaging with the popular press and funding agencies (or when trying to explain your research to your grandma), it is helpful to articulate a compelling purpose. We have communicated several visions of the future in which xenobots clean up the environment, monitor industrial processes, deliver medicine, and even fight cancer. It is important to remember that xenobots are not yet useful: they cannot solve any problems at all.

This does not mean that they are useless. Biological robots, like many of the soft robots reported in this journal, challenge conventional views of robotics. They force us to think creatively about how to achieve even the most basic behaviors. The knowledge we gain from our attempts to optimize their design, formalize their control, broaden their functionality, and enhance their intelligence, will eventually become embodied in future useful technologies, whether they are composed of cells, steel, or silicone.

## Expanding Robotics by Combating Dichotomous Thinking (Bongard Commentary)

Like every other endeavor, science is not exempt from the limits of human cognition. Primary among these limits is dichotomous thinking: Making sense of nature, and channeling what we know into embodied machines or disembodied neural networks, is easier if we impose distinctions on natural phenomena: for example, organisms have separable bodies and brains, and sense organs and actuation systems, and brain regions, and so on. However, nature need not, and does not respect human attempts to draw boundaries. What follows are some of the most obvious distinctions the scientific community has attempted to impose on nature, and how technological and biological advances are increasingly corroding them.

In genetics, a clear separation between genotype and phenotype has been imposed ever since genes were first hypothesized and then discovered. However, advances in epigenetics and synthetic biology are increasingly revealing that genes, environment, and phenotype are often more usefully thought of as a coupled dynamical system. Xenobots, for instance, support the idea that a developing organism represents a trajectory through an attractor space. The “default phenotype” usually arrived at in response to environmental signals experienced by the organism in its natural environment is but one attractor in this space. Environmental change, ectopic perturbation, or even AI-designed tissue rearrangements can push a collection of cells into stable adult forms completely different from the one usually observed in nature.

In robotics and AI, Cartesian dualism—the West's most famous exemplar of dichotomous thinking—has biased the kinds of scientific questions we ask about intelligence, and the kinds of engineering approaches we take in attempting to create artificial intelligence. Indeed, the very bicameral nature of the robotics and AI communities illustrates how Cartesian dualism warps the field(s). Evidence is now mounting that Cartesian dualism has driven AI into a local optimum: state-of-the-art non-embodied AI is just as vulnerable to adversarial attacks or out-of-distribution environments as it always was,{{cite key="B60" label="60." text="60."}} and calls to incorporate causal reasoning into AI are growing{{cite key="B61" label="61." text="61."}} because non-embodied deep networks cannot cause effects and reason about the results.

Our self-replicating xenobots upend a third form of dichotomous thinking that is poisoning computational research: the distinction between tape and machine. This distinction goes all the way back to Turing's original formulation of a theoretical nonhuman “computer.” However, there is no clear “tape” and “machine” in our self-replicating xenobots: nowhere is there some formal instruction to “find loose cells and push them into copies of yourself.” Indeed the xenobots' ability to self-replicate emerges from the collapse of all three forms of dichotomous thinking mentioned above. First, the form and function of the xenobots arise from complex feedback loops between their “genotype” (genetically unmodified frog DNA), phenotype (shape and movement pattern), interoceptive environment (cells and their neighbors within a single xenobot), and exteroceptive environment (the replicative raw material of dissociated cells, and other xenobots).

Second, the “body” of a xenobot is not a binary property during self-replication: there are simply smaller and larger piles of frog cells, and less- or more-motile piles. And, a xenobot's “brain” is the net result of aneural intercellular electric, mechanical, and chemical communication. (Thus, also providing another challenge to Cartesian brain/body distinction by reminding us that there is a diversity of intercellular architectures that can collectively drive increasingly complex behavior.) Third, the geometry of each xenobot dictates how it moves and how, or whether, it contributes to replication: in other words, “the shape is the tape.”

Xenobots are thus an ideal guide for leading us, step by step, into the increasingly deep waters of total morphospace. We must leave behind the shallows, where animals and robots with distinct bodies and brains, genotypes and phenotypes, tapes and machines, swim. Such agents do not actually exist. They only exist in our imaginations because they are the easiest kinds of agents for us to understand. We must leave them and dichotomous thinking behind, and instead learn to swim in the deeps, where real animals reside, and where really intelligent machines will reside. Such animals and machines are ever-shifting patterns of intricately interdependent and fractally arranged bodies and brains, formal descriptors, and physical structures, made that way by the ever shifting currents of natural and artificial selection: it is admixture, all the way down. Such creatures may yield to our understanding, but they will not yield to our attempts to divide them.

## Expanding Biology: What Biorobots Tell Us About Evolution, Morphogenesis, and Control (Levin Commentary)

Developmental biology began as a study of the phenomenology of specific embryonic model systems. Modern developmental biology, however, comprises not only embryogenesis but also regeneration in adult organisms, metamorphosis, and increasingly—digital and synthetic morphogenetic systems.{{cite key="B62" doi="10.1111/dgd.12713" pmid="33540477" label="62." text="62."}} What binds these diverse biological examples together into a field is the ability to go beyond specific instances toward questions of multiscale control: How do single cells (which used to be organisms themselves) cooperate toward invariant form and function?{{cite key="B66" doi="10.1098/rsif.2016.0555" pmid="27807271" label="66." text="66."}} How does this process increase complexity while resisting external perturbations and harnessing noise, and how does evolution give rise to self-assembling complex systems with both built-in and learned behaviors?

Exclusive focus on the *N* = 1 example of life provided by Earth's specific phylogenetic tree, with its baggage of frozen accidents, obscures deep principles of life-as-it-can-be.{{cite key="B67" label="67." text="67."}} Testing our theories with data outside the data set of forms that generated them is an essential aspect of any science, crucial not only for possible exobiology but also to gain a deeper understanding of evolvability, plasticity, and the relationship between genomically specified cellular hardware and the physiological software of life. Understanding the rules of life (moving from Earthly zoology/botany to a fuller option space of possible living things) requires us to recreate and analyze novel living constructs never-before existing on Earth.

Thus, the study of bioengineered forms and their multiscale control policies are an important part of a maturing developmental biology. Xenobots are a good example in which to examine the converse blurring of lines between classical robots and organisms. They challenge us to ask key questions about what we mean by “robot” and “machine,” and whether those binary categories really facilitate understanding and progress.{{cite key="B68" doi="10.3389/fevo.2021.650726" label="68." text="68."}},{{cite key="B69" doi="10.1016/j.jtbi.2019.06.002" pmid="31173758" label="69." text="69."}} They challenge us to expand traditional notions of a “program” beyond linear code written by a human to probabilistic, parallel, naturally evolving control policies embodied in biological components that enable the highly flexible, adaptive interoperability of life seen in chimeras and biohybrid constructs.{{cite key="B70" doi="10.1016/j.cdev.2021.203764" pmid="34974205" label="70." text="70."}}

Cells are routinely thought of as molecular machines by cell biologists and bioengineers tasked with modifying their behavior;{{cite key="B71" doi="10.1016/j.tcb.2011.10.005" pmid="22130222" label="71." text="71."}},{{cite key="B72" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="72." text="72."}} one of the key challenges of the coming decades is to develop frameworks (or borrow them from information science, cybernetics, computer science, and behavior science) with which to understand the principles by which these remarkable, plastic, evolved machines robustly scale to solve morphogenetic and physiological problems. Developmental and regenerative plasticity{{cite key="B73" label="73." text="73."}} clearly reveal that multicellular collectives can handle large degrees of novelty; how does evolution result in robust plasticity, and how can we take advantage of these architectures for improved robotics and artificial intelligence? Xenobots reveal new ways to think about control, design, and the multiscale behavior across the spectrum of natural and artificial systems.{{cite key="B74" doi="10.1042/BST20200013" pmid="32510150" label="74." text="74."}}

Are xenobots engineered or natural products of what *Xenopus* cells do already? Yes, both. Engineering is not just about adding new ingredients, such as DNA plasmids for synthetic biology circuits or nanomaterials (although these will certainly be added in the future). Xenobots reveal a new strategy for the bioengineer's toolbox: programming desired form and function by releasing natural constraints. In xenobots, nothing was added; instead, cells were liberated from the normal constraints of the rest of the embryo. This led to the discovery that cells' baseline capability is not merely to form a boundary that keeps pathogens out of the organism. Instead, this mundane two-dimensional lifestyle is forced on them by the instructive interactions of other cell types. When allowed to express their own multicellularity, these epithelial cells do not die, form a monolayer, or wander aimlessly. Instead, their baseline behavior is to form a self-motile proto-organism with individual and collective behaviors, such as kinematic self-replication.{{cite key="B9" doi="10.1073/pnas.2112672118" pmid="34845026" label="9." text="9."}}

These types of form and function were not obvious from any first principles or from their wild-type genotype and illustrate the need to understand what it is that the evolutionary process taught the *X. laevis* genome;{{cite key="B77" doi="10.1371/journal.pcbi.1005358" pmid="28384156" label="77." text="77."}},{{cite key="B78" doi="10.1016/j.tree.2015.11.009" pmid="26705684" label="78." text="78."}} it was not only how to make a frog or a tadpole. There has never been selection to form a functional xenobot, which raises the important question of what defines the class of constructs that cells can make, beyond the default configuration supported by eons of selection forces. What else do these, and all the other, cells know how to do, in novel circumstances? Of course, their capabilities are explainable, after their discovery, as genetically specified features (such as cilia and adhesion proteins) working in novel ways through the laws of physics.

We encourage readers to make (and register in advance) predictions of other capabilities that cells such as these will exhibit—the degree of their plasticity and the specific forms and behaviors of which they might be capable. The predictions of their capacities and limitations (so-called developmental constraints) will be interesting to test against the rapidly emerging data in this field. The fact that these are no more predictable *ab initio* from genomic information and current models than the primary shapes of animals and plants is an important challenge to the field.

The xenobots' ability to assemble the next generation from cellular material in their environment sheds an important light on the notion of control, both in the evolutionary and in the engineering context. Indeed, both use the same strategy: reliance on the competency of their components. Engineers make the first generation of xenobots by relying on the willingness of cells to get together despite novel circumstances and create a motile coherent agent. These xenobots create their next generation by exactly the same process: they assemble the cells and impact the size and composition of the collective, but then take advantage of the competency of cells to do the rest—guided self-assembly (i.e., behavior shaping), not micromanagement is the way that we, and the xenobots themselves, make more xenobots. Indeed, evolution itself relies on the competency of cells, tissues, and organs to solve problems.{{cite key="B79" doi="10.3390/e24060819" pmid="35741540" label="79." text="79."}}

Making a copy of a biobot does not have to be micromanaged any more than the original biobot needed to be three-dimensional (3D) printed. This does not resemble traditional robotics because the history of engineering has relied on *passive* materials. Progress is revealing a continuum of control strategies appropriate to active, computational, and *agential materials* (Fig. 3): building things with parts that have context-sensitive activity, computational capacity, and behavioral agendas that optimize various parameters in local problem spaces. Evolution likewise relies on its components to provide more than reliable passive form (LEGOs that hold their shape but do nothing else)—instead, it largely shapes signals and biophysically implemented incentives to modulate the behavior of cells, tissues, and organs.

Biologists, roboticists, and intellectual property lawyers will have to become comfortable with workflows in which we are literally collaborators with our artifacts, parts of which will actively build the next level of the construct in ways that are not fully captured by a craftsman's action protocol. This has massive advantages, for rational design and for evolution, because it allows both to work in a simpler space of incentives and inputs, not microstates. It also provides extensive challenges because our science of prediction and control of systems with a multiscale competency architecture is still nascent.

The existing variants of xenobots have not yet been provided with edited genomes, new materials, and so on. Counter to established intuitions, the kind of control expected of robotic platforms (machines) does not require genomic editing. Computer science achieved the information technology revolution by moving from programming by hardware rewiring to software control via inputs. Evolution discovered this trick via physiological software very early on,{{cite key="B85" doi="10.1152/physiol.00027.2019" pmid="31799909" label="85." text="85."}} and recent advances in the control of growth and form show how much anatomical change can be implemented by interventions that do not change the underlying hardware (genetics).{{cite key="B86" doi="10.1080/19420889.2016.1192733" pmid="27574538" label="86." text="86."}}

Induction of appendage regeneration, production of structures belonging to other species despite a wild-type genome, induction or normalization of cancer, and so on, can all be induced by biophysical information signals and often invisible to canonical molecular biology tools.{{cite key="B87" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="87." text="87."}} A key aspect of the early generations of xenobots is precisely that they reveal the plasticity of cells' ability to explore morphospace and behavioral space with the same genome. This is an expansion of “epigenetics,” toward a better understanding of plasticity and the actual products of evolution.

The practical applications of such biobots are numerous. Major advantages are their biodegradable, soft nature, and the built-in competencies of cells for sensing, metabolic/biochemical activity, and actuation in ways that are far beyond today's engineering efforts. Most obvious are the useful living machines, which could microsculpt bioengineered tissues *in vitro*, perform sensing or cleanup in many industrial processes, environmental cleanup, or even in-body biomedical applications with respect to injury, infectious microbes, and cancer. They also provide an inexpensive safe model system for education in STEM efforts (such as Frugal Science).

Deeper impacts include the use of this platform as a sandbox in which to crack the morphogenetic code and move closer to the endgame of an “anatomical compiler.” Work in biobots will help address the gaps in our ability to predict and control complex anatomical shapes{{cite key="B66" doi="10.1098/rsif.2016.0555" pmid="27807271" label="66." text="66."}},{{cite key="B88" doi="10.1039/c5ib00221d" pmid="26571046" label="88." text="88."}} for applications in developing signaling protocols to induce cells in the body to achieve correct regenerative morphogenesis. An essential aspect of such strategies to address birth defects, traumatic injury, and errors of multicellularity such as cancer and aging is learning to control the shape toward which cellular collectives cooperate. Biobots are an enabling platform to achieve Feynman's dictum—to truly understand morphogenetic systems by building them ourselves.

Benefits will also accrue to computer science and robotics in inorganic media because the fascinating features of biobots do not derive from any magic of protoplasm. Rather, they derive from their multiscale competency architecture and other principles to be discovered. Current robotics is safe from cancer (defections of components from system-level goals) but is brittle and lacking general intelligence. The opportunity is to borrow from nature, not the specific genes and pathways comprising today's developmental biology textbooks, but the ways in which non-neural systems solve problems in diverse problem spaces by scaling their basal homeostatic properties into larger goals.{{cite key="B89" doi="10.1016/j.bbrc.2020.10.077" pmid="33162026" label="89." text="89."}},{{cite key="B90" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="90." text="90."}} The implications for AI and behavioral science in general concern biobots' degrees of proto-cognitive sophistication. No claims have yet been made for the degree of agency they can exhibit (this characterization is currently under way), but it is clear that humans' intuitions about recognizing intelligent behavior are highly limited by the training set of familiar animals behaving in 3D space.{{cite key="B79" doi="10.3390/e24060819" pmid="35741540" label="79." text="79."}},{{cite key="B91" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="91." text="91."}}

The many surprises in the basal cognition literature{{cite key="B92" doi="10.1007/s10339-005-0016-8" pmid="16628463" label="92." text="92."}} reveal that we are fundamentally not good at recognizing possible intelligence in navigating physiological, morphological, and other non-obvious spaces; a rich research program exists around efforts to understand xenobots' unconventional intelligence (at the very least, as a warm-up to exobiological and AI advances). Finally, the long-term implications of this research program address a key component of avoiding existential risk for humanity: better learning to understand and predict the behaviors of systems composed of competent components (emergent properties of collective intelligences).

This technology also has important implications for ethics.{{cite key="B93" doi="10.1038/s41580-020-00284-z" pmid="32782340" label="93." text="93."}},{{cite key="B94" doi="10.1080/15265161.2020.1819471" pmid="33103981" label="94." text="94."}} These are not limited to familiar biosafety concerns, as these technologies are much easier to contain and have much better safety profiles than existing efforts in synthetic bacteria, engineered viruses, and genetically modified crops and other organisms. Xenobots, for example, live only in very specific environments and are highly dependent on humans for their manufacture; they biodegrade rapidly—unlike many of today's synthetic biology efforts that replicate readily in the biosphere. An aspect often forgotten is that we cannot just evaluate potential *risk* as if the status quo was excellent, and our goal was merely not to make things worse. Human and animal suffering worldwide is enormous and due to a poor understanding of system-level biological control.

There is a massive opportunity cost of not pursuing this research because of its potential to advance regenerative medicine and improve quality of life worldwide. Any risk calculations of such technologies must balance against the moral duty to pursue scientific programs that can alleviate unmet environmental and biomedical needs and health care disparities. We ethically owe it to victims of birth defects, injury, cancer, and degenerative disease, and so on, and to the animal model systems currently used for biomedical research (which could be partially replaced by simplified constructs), to better understand how to influence cells to achieve complex structural and functional states.{{cite key="B95" label="95." text="95."}},{{cite key="B96" doi="10.1016/j.copbio.2018.03.008" pmid="29684787" label="96." text="96."}} Another important aspect of ethics in this kind of work is that it forces us to confront rules based superficial criteria—past distinctions of origin and composition which at one point might have been a reasonable guide to how one ought to treat a given system but are not fundamental and based only on past limitations of technology and imagination.

Human society has a long history of moral failures toward numerous types of human and nonhuman animals based on distinctions that are now widely recognized to be irrelevant. By forcing us to search for deeper essential meanings of categories that drive moral concern and responsibility (agency, intelligence, etc.) in unfamiliar novel guises, we will be better placed to more appropriately implement compassion in our relationship to a truly diverse community of beings.

## Conclusions

Robotics is an attempt to engineer useful, partly or fully autonomous artifacts that remind us in some way of organisms. Increasingly, this research is breaking with the classical conception of a robot as necessarily made of passive inorganic components and made or designed piece-by-piece by humans at every step. We believe that the essential nature of robotics is not limited to a specific kind of material, origin story, or type of control. However, this stance necessitates a re-evaluation of terminology as multidisciplinary teams bring field-specific techniques to bear on new questions. As we lay out, this terminology remains in a state of flux, as audiences continue to view these questions through their own unique lens.

Recent work in biohybrid constructs—machines made of cells{{cite key="B3" doi="10.1126/scirobotics.aaq0495" pmid="33157905" label="3." text="3."}},{{cite key="B34" doi="10.1038/nbt.2269" pmid="22820316" label="34." text="34."}},{{cite key="B35" doi="10.1126/science.aaf4292" pmid="27387948" label="35." text="35."}},{{cite key="B75" doi="10.1098/rstb.2019.0040" pmid="31006374" label="75." text="75."}},{{cite key="B97" doi="10.1126/science.abh0474" pmid="35143298" label="97." text="97."}}—is giving rise to a very dynamic emerging field. We do not here comprehensively review all the existing work (see Ebrahimkhani and Levin,{{cite key="B65" doi="10.1016/j.isci.2021.102505" pmid="34041452" label="65." text="65."}} Kamm and Bashir,{{cite key="B72" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="72." text="72."}} and Kamm et al{{cite key="B108" doi="10.1063/1.5038337" pmid="31069321" label="108." text="108."}}), but rather to provide our individual perspectives on specific issues central to a number of communities in the biological and engineering sciences. Nor are we attempting to review the growing literature on robot design automation,{{cite key="B58" label="58." text="58."}},{{cite key="B109" label="109." text="109."}},{{cite key="B110" doi="10.1162/artl_a_00330" pmid="33493077" label="110." text="110."}} which has clearly shaped our own contributions and perspectives and is constantly evolving.

We suggest that many new research programs challenge the traditional lines drawn between a machine, a robot, and an organism. Living, “active,” “smart,” or “agential” materials (depending on the author) have much to offer robots and engineering disciplines. Simultaneously, materials science research can provide insights into basic developmental biology and bioengineering as cells and tissues assemble during the design process. From the opposite end, simulation and AI-driven design have the potential to enhance traditional biology programs, as sim-to-real approaches continue to accelerate *in vivo* and *in vitro* discovery.

Within the group, the authors vary in specific terminology and system label usage (e.g., robot vs. organism vs. xenobot), whether they characterize designs as a group of skin cells or something new, and when speculating about the degree of sensory motor communication possible in the system. These issues remain areas of active investigation. Finally, we understand where disagreements arise among fields and hope the views presented here help frame the research program to the larger scientific community.

Many fields of science and technology, as they mature, go beyond the specific matter of their early applications. Engineering is no longer limited to the study of engines. Just as the deep principles of physics and thermodynamics apply across scales, from galaxies to the soft matter of cellular processes, biology is moving from zoology to unraveling the fundamental laws of life across natural, synthetic, and exobiological systems. Computer science and robotics can lead the way, with their early emphasis on functionality and realizability, not material implementation.

Thus, importing the ideas of programmability and substrate independence will open further opportunities in the life sciences and bioengineering, to go beyond the contingent natural products of evolution to truly understand life in diverse configurations. Together, the emerging consilience of techniques and concepts at the intersection of materials science, computing, and bioengineering is an exciting new field with the potential to create technological machines that embody biological principles, and incorporate biological components, in entirely new ways.

## Author Biographies

**Douglas Blackiston** has a BSc in Biological Sciences from McDaniel College and a PhD in Biology from Georgetown University. His research examines the relationship between organism-level behaviors and developmental events, including the ability of memory to persist through metamorphosis in holometabolous insects and the sensory–motor integration of transplanted eyes in vertebrate models. His interest in biological machines and robots arises from this background, applying developmental and behavioral techniques from model organisms to engineer multicellular living systems with behaviors designed for specific purposes.

**Sam Kriegman** is an assistant professor of computer science, chemical and biological engineering, and mechanical engineering at Northwestern University. His research draws inspiration from the origin and evolution of life and applies the underlying mechanisms of self-organization and natural selection to the creation of novel autonomous machines. These machines can in some cases perform useful work, or they may be used as scientific tools to understand how animals evolve, grow, move, sense, and think.

**Josh Bongard** is the Cyril G. Veinott professor of computer science at the University of Vermont. His laboratory is dedicated to understanding how embodied cognition manifests in living systems, and how such discoveries can open new pathways to creating intelligent, safe, and understandable algorithms and machines. Such technologies can then, in turn, suggest new hypotheses about how organisms continuously transform themselves to track and exploit opportunities presented by their internal and external environments.

**Michael Levin** is distinguished professor of Biology at Tufts University and an associate faculty at Harvard's Wyss Institute for Biologically Inspired Engineering. He has dual undergraduate degrees in computer science and biology and a PhD in Genetics from Harvard Medical School. He has a long-time interest in artificial life and emergent morphogenetic and behavioral capacities in natural and artificial multiscale agential systems. His laboratory uses developmental biophysics, computational modeling, and behavioral science to understand morphogenesis and develop applications across birth defects, regenerative medicine, and cancer.

## Disclaimer

The content of the information does not necessarily reflect the position or the policy of the government, and no official endorsement should be inferred. Approved for public release; distribution is unlimited.

## Author Disclosure Statement

M.L. and J.B. are scientific co-founders of a company, Fauna, which operates in the field of AI-designed biological robots. The remaining authors have no competing financial interests.

## Funding Information

This work was sponsored by the Defense Advanced Research Projects Agency (DARPA) under Cooperative Agreement Number HR0011-18-2-0022, the Lifelong Learning Machines program from DARPA/MTO. We gratefully acknowledge support by the Allen Discovery Center program through the Paul G. Allen Frontiers Group (12171), and the National Science Foundation's Emergent Behaviors of Integrated Cellular Systems Grant (Subaward CBET-0939511). This research was also supported by the National Science Foundation's Emerging Frontiers in Research and Innovation (EFRI) Continuum, Compliant, and Configurable Soft Robotics Engineering (C3 SoRo) program (Subaward EFMA-1830870).

## References

Ayers J.
Living Machines: A Handbook of Research in Biomimetic and Biohybrid Systems. Oxford University Press: Oxford; 2018; pp. 483–490.2.Tang T-C, An B, Yuanyuan Huang Y, Sangita Vasikaranet al. Materials design by synthetic biology. Nat Rev Mater
2021;6:332–350.3.Ricotti L, Trimmer B, Feinberg AW, et al. 
Biohybrid actuators for robotics: A review of devices actuated by living cells. Sci Robot
2017;2:eaaq0495; doi: 10.1126/scirobotics.aaq04954.Sun L, Yu Y, Chen Z, et al. 
Biohybrid robotics with living cell actuation. Chem Soc Rev
2020;49:4043–4069.5.Mestre R, Patiño T, Sanchez S. Biohybrid robotics: From the nanoscale to the macroscale. Wiley Interdiscip Rev Nanomed Nanobiotechnol
2021;13:e1703; doi: 10.1002/wnan.17036.Heinrich MK, von Mammen S, Hofstadler DN, et al. 
Constructing living buildings: A review of relevant technologies for a novel application of biohybrid robotics. J R Soc Interface
2019;16:20190238; doi: 10.1098/rsif.2019.02387.Blackiston D, Lederer E, Kriegman S, et al. 
A cellular platform for the development of synthetic living machines. Sci Robot
2021;6:eabf1571.8.Kriegman S, Blackiston D, Levin M, et al. 
A scalable pipeline for designing reconfigurable organisms. Proc Natl Acad Sci U S A
2020;117:1853–1859.9.Kriegman S, Blackiston D, Levin M, et al. 
Kinematic self-replication in reconfigurable organisms. Proc Natl Acad Sci U S A
2021;118:e2112672118.10.Ratcliff WC. The biological robots are coming! But note they have been here for ∼3.5 billion years. GEN Biotechnol
2022;1:26–27.11.Green J. The animal cap assay. Methods Mol Biol
1999;127:1–13; doi: 10.1385/1-59259-678-9:112.Ariizumi T, Takahashi S, Chan TC, et al. 
Isolation and differentiation of Xenopus animal cap cells. Curr Protoc Stem Cell Biol
2009;5 Chapter 1, Unit 1D; doi: 10.1002/9780470151808.sc01d05s913.Gallagher BC, Hainski AM, Moody SA. Autonomous differentiation of dorsal axial structures from an animal cap cleavage stage blastomere in Xenopus. Development
1991;112:1103–1114.14.Xenopus laevis15.Xenopus16.Xenopus17.Sokol S, Melton D. Pre-existent pattern in Xenopus animal pole cells revealed by induction with activin. Nature
1991;351:409–411.18.Webster VA, Chapin KJ, Hawley EL, et al. 
Aplysia californica as a novel source of material for biohybrid robots and organic machines. In: Biomimetic and Biohybrid Systems: 5th International Conference, Living Machines 2016, Edinburgh, UK, July 19–22, 2016. Proceedings: 
5, pp. 365–374. Springer International Publishing, 2016.19.Webster VA, Young FR, Patel JM, et al. 
3D-printed biohybrid robots powered by neuromuscular tissue circuits from Aplysia californica. In: Biomimetic and Biohybrid Systems: 6th International Conference, Living Machines 2017, Stanford, CA, USA, July 26–28, 2017, Proceedings 6, pp. 475–486. Springer: 
International Publishing, 2017.20.Sakar MS, Neal D, Boudou T, et al. 
Formation and optogenetic control of engineered 3D skeletal muscle bioactuators. Lab Chip
2012;12:4976–4985.21.Lin Z, Jiang T, Shang J. The emerging technology of biohybrid micro-robots: A review. Bio-Des Manuf
2022;5:107–132.22.Cvetkovic C, Raman R, Chan V, et al. 
Three-dimensionally printed biological machines powered by skeletal muscle. Proc Natl Acad Sci U S A
2014;111:10125–10130; doi: 10.1073/pnas.140157711123.Xenopus24.Xenopus25.Xenopus26.Xenopus27.Xenopus28.Xenopus29.Xenopus30.Pepper JW, Herron MD. Does biology need an organism concept?
Biol Rev
2008;83:621–627.31.Folse III HJ, Roughgarden J. What is an individual organism? A multilevel selection perspective. Q Rev Biol
2010;85:447–472.32.Wilson JA. Ontological butchery: Organism concepts and biological generalizations. Philos Sci
2000;67:S301–S311.33.Morimoto Y, Onoe H, Takeuchi S. Biohybrid robot powered by an antagonistic pair of skeletal muscle tissues. Sci Robot
2018;3:eaat4440; doi: 10.1126/scirobotics.aat444034.Nawroth JC, Lee H, Feinberg A, et al. 
A tissue-engineered jellyfish with biomimetic propulsion. Nat Biotechnol
2012;30:792–797; doi: 10.1038/nbt.226935.Park SJ, Dauerman HL, Uemura S, et al. 
Phototactic guidance of a tissue-engineered soft-robotic ray. Science
2016;353:158–162; doi: 10.1126/science.aaf4292.36.Tamaru J, Yui T, Hashida T. Autonomously moving pine-cone robots: Using pine cones as natural hygromorphic actuators and as components of mechanisms. Artif Life
2020;26:80–89.37.Ochi K, Matsumoto M. Non-electrically driven robot composed of oat seeds with awns. Artif Life Robot
2021;26:442–449.38.Cejkova J, Banno T, Hanczyc MM, et al. 
Droplets as liquid robots. Artif Life
2017;23:528–549; doi: 10.1162/ARTL_a_0024339.Fan X, Sun M, Sun L, et al. 
Ferrofluid droplets as liquid microrobots with multiple deformabilities. Adv Funct Mater
2020;30:2000138.40.Fan X, Dong X, Karacakol AC, et al. 
Reconfigurable multifunctional ferrofluid droplet robots. Proc Natl Acad Sci U S A
2020;117;27916–27926; doi: 10.1073/pnas.201638811741.Li F, Shu J, Zhang L, et al. 
Liquid metal droplet robot. Appl Mater Today
2020;19:100597.42.Caenorhabditis elegans43.Bubela T, Nisbet MC, Borchelt R, et al. 
Science communication reconsidered. Nat Biotechnol
2009;27:514–518.44.Weingart P, Guenther L. Science communication and the issue of trust. J Sci Commun
2016;15:C01.45.Cheplygina V, Hermans F, Albers C, et al. 
Ten simple rules for getting started on Twitter as a scientist. PLoS Comput Biol
2020;16:e1007513; doi: 10.1371/journal.pcbi.100751346.Wehner M, Truby RL, Fitzgerald DJ, et al. 
An integrated design and fabrication strategy for entirely soft, autonomous robots. Nature
2016;536:451–455.47.Kriegman S, Nasab AM, Shah D, et al. 
Scalable sim-to-real transfer of soft robot designs. IEEE Int Con Soft Robot
2020;3:359–366; doi: 10.1109/RoboSoft48309.2020.911600448.Yim M, ei-min Shen W, Behnam Salemi B, et al. 
Modular self-reconfigurable robot systems [grand challenges of robotics]. IEEE Robot Autom Mag
2007;14:43–52.49.White P, Zykov V, Bongard JC, et al. 
Three dimensional stochastic reconfiguration of modular robots. Proceedings of Robotics: Science and Systems,
2005; doi: 10..15607/RSS.2005.I.02250.Sims K. Evolving 3D morphology and behavior by competition. Artif Life
1994;1:353–372.51.Jakobi N. Evolutionary robotics and the radical envelope-of-noise hypothesis. Adapt Behav
1997;6:325–368.52.Lipson H, Pollack JB. Automatic design and manufacture of robotic lifeforms. Nature
2000;406:974–978.53.Cheney N, Bongard J, SunSpiral V, et al. 
Scalable co-optimization of morphology and control in embodied machines. J R Soc Interface
2018;15:20170937.54.Bongard J, Zykov V, Lipson H. Resilient machines through continuous self-modeling. Science
2006;314:1118–1121.55.Pathak D, Lu C, Darrell T, et al. 
Learning to control self-assembling morphologies: A study of generalization via modularity. Adv Neural Inf Process Syst
2019;32.56.Ha D. Reinforcement learning for improving agent design. Artif Life
2019;25:352–365.57.Ma P, Tao Du, Zhang JZ, et al. 
DiffAqua: A differentiable computational design pipeline for soft underwater swimmers with shape interpolation. ACM Transact Graphics (TOG)
2021;40:1–14.58.Bongard JC. Evolutionary robotics. Commun ACM
2013;56:74–83.59.Hu Y, Liu J, Spielberg A, et al. 
Chainqueen: A real-time differentiable physical simulator for soft robotics. In: Proceeding of the International Conference on Robotics and Automation (ICRA), 2019; pp. 6265–6271.60.Powers J, Grindle R, Frati L, et al. A good body is all you need: Avoiding catastrophic interference via agent architecture search. 2021; arXiv preprint arXiv:2108.08398.61.Pearl J. The seven tools of causal inference, with reflections on machine learning. Commun ACM
2019;62:54–60.62.Tomoda K, Kime C. Synthetic embryology: Early mammalian embryo modeling systems from cell cultures. Dev Growth Differ
2021;63:116–126; doi: 10.1111/dgd.1271363.Rosado-Olivieri EA, Brivanlou AH. Synthetic by design: Exploiting tissue self-organization to explore early human embryology. Dev Biol
2021;474:16–21; doi: 10.1016/j.ydbio.2021.01.00464.Haase K, Freedman BS. Once upon a dish: Engineering multicellular systems. Development
2020;147:dev188573; doi: 10.1242/dev.18857365.Ebrahimkhani MR, Levin M. Synthetic living machines: A new window on life. iScience
2021;24:102505; doi: 10.1016/j.isci.2021.10250566.Pezzulo G, Levin M. Top-down models in biology: Explanation and control of complex living systems above the molecular level. J R Soc Interface
2016;13; doi: 10.1098/rsif.2016.055567.Langton CG. Artificial Life: An Overview. MIT Press: Cambridge, MA; 1995.68.Bongard J, Levin M. Living things are not (20th century) machines: Updating mechanism metaphors in light of the modern science of machine behavior. Front Ecol Evol
2021;9:650726; doi: 10.3389/fevo.2021.65072669.Nicholson DJ. Is the cell really a machine?
J Theor Biol
2019;477:108–126; doi: 10.1016/j.jtbi.2019.06.00270.Nanos V, Levin M. Multi-scale Chimerism: An experimental window on the algorithms of anatomical control. Cells Dev
2021;169:203764; doi: 10.1016/j.cdev.2021.20376471.Davidson LA. Epithelial machines that shape the embryo. Trends Cell Biol
2012;22:82–87; doi: 10.1016/j.tcb.2011.10.00572.Kamm RD, Bashir R. Creating living cellular machines. Ann Biomed Eng
2014;42:445–459; doi: 10.1007/s10439-013-0902-773.Clawson WP, Levin M. Endless forms most beautiful: Teleonomy and the bioengineering of chimeric and synthetic organisms. Biol J Linnean Soc
2022; doi: 10..1093/biolinnean/blac07374.Davies JA, Glykofrydis F. Engineering pattern formation and morphogenesis. Biochem Soc Trans
2020;48:1177–1185; doi: 10.1042/BST2020001375.Sole R, Moses M, Forrest S. Liquid brains, solid brains. Philos Trans R Soc Lond B Biol Sci
2019;374:20190040; doi: 10.1098/rstb.2019.004076.Sole R. Synthetic transitions: Towards a new synthesis. Philos Trans R Soc Lond B Biol Sci
2016;371:20150438; doi: 10.1098/rstb.2015.043877.Kouvaris K, Clune J, Kounios L, et al. 
How evolution learns to generalise: Using the principles of learning theory to understand the evolution of developmental organisation. PLoS Comput Biol
2017;13:e1005358; doi: 10.1371/journal.pcbi.100535878.Watson RA, Szathmary E. How can evolution learn?
Trends Ecol Evol
2016;31:147–157; doi: 10.1016/j.tree.2015.11.00979.Fields C, Levin M. Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments. Entropy (Basel)
2022;24:819; doi: 10.3390/e2406081980.Kaspar C, Ravoo BJ, van der Wiel WG, et al. 
The rise of intelligent matter. Nature
2021;594:345–355; doi: 10.1038/s41586-021-03453-y81.Pishvar M, Harne RL. Foundations for soft, smart matter by active mechanical metamaterials. Adv Sci (Weinh)
2020;7:2001384; doi: 10.1002/advs.20200138482.Pfeifer R, Iida F, Lungarella M. Cognition from the bottom up: On biological inspiration, body morphology, and soft materials. Trends Cogn Sci
2014;18:404–413; doi: 10.1016/j.tics.2014.04.00483.Ratcliff WC, Herron M, Conlin PL, et al. 
Nascent life cycles and the emergence of higher-level individuality. Philos Trans R Soc Lond B Biol Sci
2017;372:20160420; doi: 10.1098/rstb.2016.042084.Baluška F, Levin M. On having no head: Cognition throughout biological systems. Front Psychol
2016;7:902; doi: 10.3389/fpsyg.2016.0090285.Fields C, Bischof J, Levin M. Morphological coordination: A common ancestral function unifying neural and non-neural signaling. Physiology (Bethesda)
2020;35:16–30; doi: 10.1152/physiol.00027.201986.Sullivan KG, Emmons-Bell M, Levin M. Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration. Commun Integr Biol
2016;9:e1192733; doi: 10.1080/19420889.2016.119273387.Levin M. Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer. Cell
2021;184:1971–1989; doi: 10.1016/j.cell.2021.02.03488.Pezzulo G, Levin M. Re-membering the body: Applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr Biol (Camb)
2015;7:1487–1517; doi: 10.1039/c5ib00221d89.Levin M. Life, death, and self: Fundamental questions of primitive cognition viewed through the lens of body plasticity and synthetic organisms. Biochem Biophys Res Commun
2020;564:114–133; doi: 10.1016/j.bbrc.2020.10.07790.Levin M. The computational boundary of a “self”: Developmental bioelectricity drives multicellularity and scale-free cognition. Front Psychol
2019;10:2688; doi: 10.3389/fpsyg.2019.0268891.Levin M. Technological approach to mind everywhere: An experimentally-grounded framework for understanding diverse bodies and minds. Front Syst Neurosci
2022;16:768201; doi: 10.3389/fnsys.2022.76820192.Lyon P. The biogenic approach to cognition. Cogn Process
2006;7:11–29; doi: 10.1007/s10339-005-0016-893.Levin M, Bongard J, Lunshof JE. Applications and ethics of computer-designed organisms. Nat Rev Mol Cell Biol
2020;21:655–656; doi: 10.1038/s41580-020-00284-z94.Lewis ACF. Where bioethics meets machine ethics. Am J Bioeth
2020;20:22–24; doi: 10.1080/15265161.2020.181947195.Smith JA, Boyd KM; Institute of Medical Ethics (Great Britain). Lives in the Balance: The Ethics of Using Animals in Biomedical Research: The Report of a Working Party of the Institute of Medical Ethics. Oxford University Press: Oxford; 1991.96.Mathews J, Levin M. The body electric 2.0: Recent advances in developmental bioelectricity for regenerative and synthetic bioengineering. Curr Opin Biotechnol
2018;52:134–144; doi: 10.1016/j.copbio.2018.03.00897.Lee KY, Liu CC, Chen DY, et al. 
An autonomously swimming biohybrid fish designed with human cardiac biophysics. Science
2022;375:639–647; doi: 10.1126/science.abh047498.Lund K, Manzo AJ, Dabby N, et al. 
Molecular robots guided by prescriptive landscapes. Nature
2010;465:206–210; doi: 10.1038/nature0901299.Li Z, Seo Y, Aydin O, et al. 
Biohybrid valveless pump-bot powered by engineered skeletal muscle. Proc Natl Acad Sci U S A
2019;116:1543–1548; doi: 10.1073/pnas.1817682116100.Chan V, Park K, Collens MB, et al. 
Development of miniaturized walking biological machines. Sci Rep
2012;2:857; doi: 10.1038/srep00857101.Tan TH, Yang TY, Chen YM, et al. 
Odd dynamics of living chiral crystals. Nature
2022;607:287–293; doi: 10.1038/s41586-022-04889-6102.Vidiella B, Vidiella B, Guillamon A, et al. 
Engineering self-organized criticality in living cells. Nat Commun
2021;12:4415; doi: 10.1038/s41467-021-24695-4103.Urrios A, Macia J, Manzoni R, et al. 
A synthetic multicellular memory device. Acs Synth Biol
2016;5:862–873; doi: 10.1021/acssynbio.5b00252104.Solé R, Amor DR, Duran-Nebreda S, et al. 
Synthetic collective intelligence. Biosystems
2016;148:47–61; doi: 10.1016/j.biosystems.2016.01.002105.Doursat R, Sanchez C. Growing fine-grained multicellular robots. Soft Robot
2014;1:110–121.106.Doursat R, Sayama H, Michel O. A review of morphogenetic engineering. Nat Comput
2013;12:517–535; doi: 10.1007/S11047-013-9398-1107.Doursat R, Sayama H, Michel O, eds. Morphogenetic Engineering: Reconciling Self-Organization and Architecture. In: Morphogenetic Engineering: Toward Programmable Complex Systems. Springer: Berlin, Heidelberg;
2012; pp. 1–24; doi: 10.1007/978-3-642-33902-8_1108.Kamm RD, Bashir R, Arora N, et al. 
Perspective: The promise of multi-cellular engineered living systems. Apl Bioeng
2018;2:040901; doi: 10.1063/1.5038337109.Lohn JD, Hornby GS. Evolvable hardware: Using evolutionary computation to design and optimize hardware systems. IEEE Comput Intell Mag
2006;1:19–27.110.Howison T, Hauser S, Hughes J, et al. 
Reality-assisted evolution of soft robots through large-scale physical experimentation: A review. Artif Life
2020;26:484–506.

## Bibliography

- {{cite key="B1" label="1." text="1."}}  (2018). Ayers J.
Living Machines: A Handbook of Research in Biomimetic and Biohybrid Systems. Oxford University Press: Oxford; 2018; pp. 483–490.
- {{cite key="B2" label="2." text="2."}}  (2021). Tang T-C, An B, Yuanyuan Huang Y, Sangita Vasikaranet al. Materials design by synthetic biology. Nat Rev Mater
2021;6:332–350.
- {{cite key="B3" doi="10.1126/scirobotics.aaq0495" pmid="33157905" label="3." text="3."}}  (2017). Ricotti L, Trimmer B, Feinberg AW, et al. 
Biohybrid actuators for robotics: A review of devices actuated by living cells. Sci Robot
2017;2:eaaq0495; doi: 10.1126/scirobotics.aaq0495
- {{cite key="B4" doi="10.1039/d0cs00120a" pmid="32417875" label="4." text="4."}}  (2020). Sun L, Yu Y, Chen Z, et al. 
Biohybrid robotics with living cell actuation. Chem Soc Rev
2020;49:4043–4069.
- {{cite key="B5" doi="10.1002/wnan.1703" pmid="33533200" label="5." text="5."}}  (2021). Mestre R, Patiño T, Sanchez S. Biohybrid robotics: From the nanoscale to the macroscale. Wiley Interdiscip Rev Nanomed Nanobiotechnol
2021;13:e1703; doi: 10.1002/wnan.1703
- {{cite key="B6" doi="10.1098/rsif.2019.0238" pmid="31362616" label="6." text="6."}}  (2019). Heinrich MK, von Mammen S, Hofstadler DN, et al. 
Constructing living buildings: A review of relevant technologies for a novel application of biohybrid robotics. J R Soc Interface
2019;16:20190238; doi: 10.1098/rsif.2019.0238
- {{cite key="B7" doi="10.1126/scirobotics.abf1571" pmid="34043553" label="7." text="7."}}  (2021). Blackiston D, Lederer E, Kriegman S, et al. 
A cellular platform for the development of synthetic living machines. Sci Robot
2021;6:eabf1571.
- {{cite key="B8" doi="10.1073/pnas.1910837117" pmid="31932426" label="8." text="8."}}  (2020). Kriegman S, Blackiston D, Levin M, et al. 
A scalable pipeline for designing reconfigurable organisms. Proc Natl Acad Sci U S A
2020;117:1853–1859.
- {{cite key="B9" doi="10.1073/pnas.2112672118" pmid="34845026" label="9." text="9."}}  (2021). Kriegman S, Blackiston D, Levin M, et al. 
Kinematic self-replication in reconfigurable organisms. Proc Natl Acad Sci U S A
2021;118:e2112672118.
- {{cite key="B10" label="10." text="10."}}  (2022). Ratcliff WC. The biological robots are coming! But note they have been here for ∼3.5 billion years. GEN Biotechnol
2022;1:26–27.
- {{cite key="B11" doi="10.1385/1-59259-678-9:1" pmid="10503220" label="11." text="11."}}  (1999). Green J. The animal cap assay. Methods Mol Biol
1999;127:1–13; doi: 10.1385/1-59259-678-9:1
- {{cite key="B12" doi="10.1002/9780470151808.sc01d05s9" pmid="19382122" label="12." text="12."}}  (2009). Ariizumi T, Takahashi S, Chan TC, et al. 
Isolation and differentiation of Xenopus animal cap cells. Curr Protoc Stem Cell Biol
2009;5 Chapter 1, Unit 1D; doi: 10.1002/9780470151808.sc01d05s9
- {{cite key="B13" doi="10.1242/dev.112.4.1103" pmid="1935699" label="13." text="13."}}  (1991). Gallagher BC, Hainski AM, Moody SA. Autonomous differentiation of dorsal axial structures from an animal cap cleavage stage blastomere in Xenopus. Development
1991;112:1103–1114.
- {{cite key="B14" doi="10.1101/pdb.prot4744" pmid="21357092" label="14." text="14."}}  (2007). Sive HL, Grainger RM, Harland RM. Animal cap isolation from Xenopus laevis. CSH Protoc
2007;2007:pdb prot4744; doi: 10.1101/pdb.prot4744
- {{cite key="B15" pmid="8887546" label="15." text="15."}}  (1996). Sasai Y, Lu B, Piccolo S, et al. 
Endoderm induction by the organizer-secreted factors chordin and noggin in Xenopus animal caps. EMBO J
1996;15:4547–4555.
- {{cite key="B16" label="16." text="16."}}  (1987). Jones E, Woodland H. The development of animal cap cells in Xenopus: A measure of the start of animal cap competence to form mesoderm. Development
1987;101:557–563.
- {{cite key="B17" doi="10.1038/351409a0" pmid="2034291" label="17." text="17."}}  (1991). Sokol S, Melton D. Pre-existent pattern in Xenopus animal pole cells revealed by induction with activin. Nature
1991;351:409–411.
- {{cite key="B18" label="18." text="18."}}  (2016). Webster VA, Chapin KJ, Hawley EL, et al. 
Aplysia californica as a novel source of material for biohybrid robots and organic machines. In: Biomimetic and Biohybrid Systems: 5th International Conference, Living Machines 2016, Edinburgh, UK,
- {{cite key="B19" label="19." text="19."}}  (2017). Webster VA, Young FR, Patel JM, et al. 
3D-printed biohybrid robots powered by neuromuscular tissue circuits from Aplysia californica. In: Biomimetic and Biohybrid Systems: 6th International Conference, Living Machines 2017, Stanford, CA, U
- {{cite key="B20" doi="10.1039/c2lc40338b" pmid="22976544" label="20." text="20."}}  (2012). Sakar MS, Neal D, Boudou T, et al. 
Formation and optogenetic control of engineered 3D skeletal muscle bioactuators. Lab Chip
2012;12:4976–4985.
- {{cite key="B21" label="21." text="21."}}  (2022). Lin Z, Jiang T, Shang J. The emerging technology of biohybrid micro-robots: A review. Bio-Des Manuf
2022;5:107–132.
- {{cite key="B22" doi="10.1073/pnas.1401577111" pmid="24982152" label="22." text="22."}}  (2014). Cvetkovic C, Raman R, Chan V, et al. 
Three-dimensionally printed biological machines powered by skeletal muscle. Proc Natl Acad Sci U S A
2014;111:10125–10130; doi: 10.1073/pnas.1401577111
- {{cite key="B23" doi="10.1093/nar/gky771" pmid="30165493" label="23." text="23."}}  (2018). Angerilli A, Smialowski P, Rupp RA. The Xenopus animal cap transcriptome: Building a mucociliary epithelium. Nucleic Acids Res
2018;46:8772–8787; doi: 10.1093/nar/gky771
- {{cite key="B24" doi="10.3791/61604" pmid="32804169" label="24." text="24."}}  (2020). Kang HJ, Kim HY. Mucociliary epithelial organoids from Xenopus embryonic cells: Generation, culture and high-resolution live imaging. J Vis Exp
2020; doi: 10..3791/61604
- {{cite key="B25" doi="10.1002/1097-0169(200010)47:2<154::AID-CM6>3.0.CO;2-L" pmid="11013395" label="25." text="25."}}  (2000). Huynh MH, Hong H, Delovitch S, et al. 
Association of SPARC (osteonectin, BM-40) with extracellular and intracellular components of the ciliated surface ectoderm of Xenopus embryos. Cell Motil Cytoskeleton
2000;47:154–162; doi: 10.1002/1097
- {{cite key="B26" doi="10.1016/B978-0-12-397944-5.00010-9" pmid="23522471" label="26." text="26."}}  (2013). Werner ME, Mitchell BJ. Using Xenopus skin to study cilia development and function. Methods Enzymol
2013;525:191–217; doi: 10.1016/B978-0-12-397944-5.00010-9
- {{cite key="B27" doi="10.1002/dvg.23001" pmid="28095645" label="27." text="27."}}  (2017). Walentek P, Quigley IK. What we can learn from a tadpole about ciliopathies and airway diseases: Using systems biology in Xenopus to study cilia and mucociliary epithelia. Genesis
2017;55:e23001; doi: 10.1002/dvg.23001
- {{cite key="B28" doi="10.1038/s41467-020-14385-y" pmid="32005801" label="28." text="28."}}  (2020). Kim HY, Jackson TR, Stuckenholz C, et al. 
Tissue mechanics drives regeneration of a mucociliated epidermis on the surface of Xenopus embryonic aggregates. Nat Commun
2020;11:665; doi: 10.1038/s41467-020-14385-y
- {{cite key="B29" doi="10.1007/978-1-4939-8784-9_18" pmid="30151772" label="29." text="29."}}  (2018). Walentek P. Manipulating and analyzing cell type composition of the Xenopus mucociliary epidermis. Methods Mol Biol
2018;1865:251–263; doi: 10.1007/978-1-4939-8784-9_18
- {{cite key="B30" doi="10.1111/j.1469-185X.2008.00057.x" pmid="18947335" label="30." text="30."}}  (2008). Pepper JW, Herron MD. Does biology need an organism concept?
Biol Rev
2008;83:621–627.
- {{cite key="B31" doi="10.1086/656905" pmid="21243964" label="31." text="31."}}  (2010). Folse III HJ, Roughgarden J. What is an individual organism? A multilevel selection perspective. Q Rev Biol
2010;85:447–472.
- {{cite key="B32" label="32." text="32."}}  (2000). Wilson JA. Ontological butchery: Organism concepts and biological generalizations. Philos Sci
2000;67:S301–S311.
- {{cite key="B33" doi="10.1126/scirobotics.aat4440" pmid="33141706" label="33." text="33."}}  (2018). Morimoto Y, Onoe H, Takeuchi S. Biohybrid robot powered by an antagonistic pair of skeletal muscle tissues. Sci Robot
2018;3:eaat4440; doi: 10.1126/scirobotics.aat4440
- {{cite key="B34" doi="10.1038/nbt.2269" pmid="22820316" label="34." text="34."}}  (2012). Nawroth JC, Lee H, Feinberg A, et al. 
A tissue-engineered jellyfish with biomimetic propulsion. Nat Biotechnol
2012;30:792–797; doi: 10.1038/nbt.2269
- {{cite key="B35" doi="10.1126/science.aaf4292" pmid="27387948" label="35." text="35."}}  (2016). Park SJ, Dauerman HL, Uemura S, et al. 
Phototactic guidance of a tissue-engineered soft-robotic ray. Science
2016;353:158–162; doi: 10.1126/science.aaf4292.
- {{cite key="B36" doi="10.1162/artl_a_00310" pmid="32027530" label="36." text="36."}}  (2020). Tamaru J, Yui T, Hashida T. Autonomously moving pine-cone robots: Using pine cones as natural hygromorphic actuators and as components of mechanisms. Artif Life
2020;26:80–89.
- {{cite key="B37" label="37." text="37."}}  (2021). Ochi K, Matsumoto M. Non-electrically driven robot composed of oat seeds with awns. Artif Life Robot
2021;26:442–449.
- {{cite key="B38" doi="10.1162/ARTL_a_00243" pmid="28985113" label="38." text="38."}}  (2017). Cejkova J, Banno T, Hanczyc MM, et al. 
Droplets as liquid robots. Artif Life
2017;23:528–549; doi: 10.1162/ARTL_a_00243
- {{cite key="B39" label="39." text="39."}}  (2020). Fan X, Sun M, Sun L, et al. 
Ferrofluid droplets as liquid microrobots with multiple deformabilities. Adv Funct Mater
2020;30:2000138.
- {{cite key="B40" doi="10.1073/pnas.2016388117" pmid="33106419" label="40." text="40."}}  (2020). Fan X, Dong X, Karacakol AC, et al. 
Reconfigurable multifunctional ferrofluid droplet robots. Proc Natl Acad Sci U S A
2020;117;27916–27926; doi: 10.1073/pnas.2016388117
- {{cite key="B41" label="41." text="41."}}  (2020). Li F, Shu J, Zhang L, et al. 
Liquid metal droplet robot. Appl Mater Today
2020;19:100597.
- {{cite key="B42" doi="10.1126/scirobotics.abe3950" pmid="34193562" label="42." text="42."}}  (2021). Dong X, Zheng Y, Chen S, et al. 
Toward a living soft microrobot through optogenetic locomotion control of Caenorhabditis elegans. Sci Robot
2021;6:eabe3950.
- {{cite key="B43" doi="10.1038/nbt0609-514" pmid="19513051" label="43." text="43."}}  (2009). Bubela T, Nisbet MC, Borchelt R, et al. 
Science communication reconsidered. Nat Biotechnol
2009;27:514–518.
- {{cite key="B44" label="44." text="44."}}  (2016). Weingart P, Guenther L. Science communication and the issue of trust. J Sci Commun
2016;15:C01.
- {{cite key="B45" doi="10.1371/journal.pcbi.1007513" pmid="32040507" label="45." text="45."}}  (2020). Cheplygina V, Hermans F, Albers C, et al. 
Ten simple rules for getting started on Twitter as a scientist. PLoS Comput Biol
2020;16:e1007513; doi: 10.1371/journal.pcbi.1007513
- {{cite key="B46" doi="10.1038/nature19100" pmid="27558065" label="46." text="46."}}  (2016). Wehner M, Truby RL, Fitzgerald DJ, et al. 
An integrated design and fabrication strategy for entirely soft, autonomous robots. Nature
2016;536:451–455.
- {{cite key="B47" doi="10.1109/RoboSoft48309.2020.9116004" label="47." text="47."}}  (2020). Kriegman S, Nasab AM, Shah D, et al. 
Scalable sim-to-real transfer of soft robot designs. IEEE Int Con Soft Robot
2020;3:359–366; doi: 10.1109/RoboSoft48309.2020.9116004
- {{cite key="B48" label="48." text="48."}}  (2007). Yim M, ei-min Shen W, Behnam Salemi B, et al. 
Modular self-reconfigurable robot systems [grand challenges of robotics]. IEEE Robot Autom Mag
2007;14:43–52.
- {{cite key="B49" label="49." text="49."}}  (2005). White P, Zykov V, Bongard JC, et al. 
Three dimensional stochastic reconfiguration of modular robots. Proceedings of Robotics: Science and Systems,
2005; doi: 10..15607/RSS.2005.I.022
- {{cite key="B50" label="50." text="50."}}  (1994). Sims K. Evolving 3D morphology and behavior by competition. Artif Life
1994;1:353–372.
- {{cite key="B51" label="51." text="51."}}  (1997). Jakobi N. Evolutionary robotics and the radical envelope-of-noise hypothesis. Adapt Behav
1997;6:325–368.
- {{cite key="B52" doi="10.1038/35023115" pmid="10984047" label="52." text="52."}}  (2000). Lipson H, Pollack JB. Automatic design and manufacture of robotic lifeforms. Nature
2000;406:974–978.
- {{cite key="B53" doi="10.1098/rsif.2017.0937" pmid="29899155" label="53." text="53."}}  (2018). Cheney N, Bongard J, SunSpiral V, et al. 
Scalable co-optimization of morphology and control in embodied machines. J R Soc Interface
2018;15:20170937.
- {{cite key="B54" doi="10.1126/science.1133687" pmid="17110570" label="54." text="54."}}  (2006). Bongard J, Zykov V, Lipson H. Resilient machines through continuous self-modeling. Science
2006;314:1118–1121.
- {{cite key="B55" label="55." text="55."}}  (2019). Pathak D, Lu C, Darrell T, et al. 
Learning to control self-assembling morphologies: A study of generalization via modularity. Adv Neural Inf Process Syst
2019;32.
- {{cite key="B56" doi="10.1162/artl_a_00301" pmid="31697584" label="56." text="56."}}  (2019). Ha D. Reinforcement learning for improving agent design. Artif Life
2019;25:352–365.
- {{cite key="B57" label="57." text="57."}}  (2021). Ma P, Tao Du, Zhang JZ, et al. 
DiffAqua: A differentiable computational design pipeline for soft underwater swimmers with shape interpolation. ACM Transact Graphics (TOG)
2021;40:1–14.
- {{cite key="B58" label="58." text="58."}}  (2013). Bongard JC. Evolutionary robotics. Commun ACM
2013;56:74–83.
- {{cite key="B59" label="59." text="59."}}  (2019). Hu Y, Liu J, Spielberg A, et al. 
Chainqueen: A real-time differentiable physical simulator for soft robotics. In: Proceeding of the International Conference on Robotics and Automation (ICRA), 2019; pp. 6265–6271.
- {{cite key="B60" label="60." text="60."}}  (2021). Powers J, Grindle R, Frati L, et al. A good body is all you need: Avoiding catastrophic interference via agent architecture search. 2021; arXiv preprint arXiv:2108.08398.
- {{cite key="B61" label="61." text="61."}}  (2019). Pearl J. The seven tools of causal inference, with reflections on machine learning. Commun ACM
2019;62:54–60.
- {{cite key="B62" doi="10.1111/dgd.12713" pmid="33540477" label="62." text="62."}}  (2021). Tomoda K, Kime C. Synthetic embryology: Early mammalian embryo modeling systems from cell cultures. Dev Growth Differ
2021;63:116–126; doi: 10.1111/dgd.12713
- {{cite key="B63" doi="10.1016/j.ydbio.2021.01.004" pmid="33476596" label="63." text="63."}}  (2021). Rosado-Olivieri EA, Brivanlou AH. Synthetic by design: Exploiting tissue self-organization to explore early human embryology. Dev Biol
2021;474:16–21; doi: 10.1016/j.ydbio.2021.01.004
- {{cite key="B64" doi="10.1242/dev.188573" pmid="32366376" label="64." text="64."}}  (2020). Haase K, Freedman BS. Once upon a dish: Engineering multicellular systems. Development
2020;147:dev188573; doi: 10.1242/dev.188573
- {{cite key="B65" doi="10.1016/j.isci.2021.102505" pmid="34041452" label="65." text="65."}}  (2021). Ebrahimkhani MR, Levin M. Synthetic living machines: A new window on life. iScience
2021;24:102505; doi: 10.1016/j.isci.2021.102505
- {{cite key="B66" doi="10.1098/rsif.2016.0555" pmid="27807271" label="66." text="66."}}  (2016). Pezzulo G, Levin M. Top-down models in biology: Explanation and control of complex living systems above the molecular level. J R Soc Interface
2016;13; doi: 10.1098/rsif.2016.0555
- {{cite key="B67" label="67." text="67."}}  (1995). Langton CG. Artificial Life: An Overview. MIT Press: Cambridge, MA; 1995.
- {{cite key="B68" doi="10.3389/fevo.2021.650726" label="68." text="68."}}  (2021). Bongard J, Levin M. Living things are not (20th century) machines: Updating mechanism metaphors in light of the modern science of machine behavior. Front Ecol Evol
2021;9:650726; doi: 10.3389/fevo.2021.650726
- {{cite key="B69" doi="10.1016/j.jtbi.2019.06.002" pmid="31173758" label="69." text="69."}}  (2019). Nicholson DJ. Is the cell really a machine?
J Theor Biol
2019;477:108–126; doi: 10.1016/j.jtbi.2019.06.002
- {{cite key="B70" doi="10.1016/j.cdev.2021.203764" pmid="34974205" label="70." text="70."}}  (2021). Nanos V, Levin M. Multi-scale Chimerism: An experimental window on the algorithms of anatomical control. Cells Dev
2021;169:203764; doi: 10.1016/j.cdev.2021.203764
- {{cite key="B71" doi="10.1016/j.tcb.2011.10.005" pmid="22130222" label="71." text="71."}}  (2012). Davidson LA. Epithelial machines that shape the embryo. Trends Cell Biol
2012;22:82–87; doi: 10.1016/j.tcb.2011.10.005
- {{cite key="B72" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="72." text="72."}}  (2014). Kamm RD, Bashir R. Creating living cellular machines. Ann Biomed Eng
2014;42:445–459; doi: 10.1007/s10439-013-0902-7
- {{cite key="B73" label="73." text="73."}}  (2022). Clawson WP, Levin M. Endless forms most beautiful: Teleonomy and the bioengineering of chimeric and synthetic organisms. Biol J Linnean Soc
2022; doi: 10..1093/biolinnean/blac073
- {{cite key="B74" doi="10.1042/BST20200013" pmid="32510150" label="74." text="74."}}  (2020). Davies JA, Glykofrydis F. Engineering pattern formation and morphogenesis. Biochem Soc Trans
2020;48:1177–1185; doi: 10.1042/BST20200013
- {{cite key="B75" doi="10.1098/rstb.2019.0040" pmid="31006374" label="75." text="75."}}  (2019). Sole R, Moses M, Forrest S. Liquid brains, solid brains. Philos Trans R Soc Lond B Biol Sci
2019;374:20190040; doi: 10.1098/rstb.2019.0040
- {{cite key="B76" doi="10.1098/rstb.2015.0438" pmid="27431516" label="76." text="76."}}  (2016). Sole R. Synthetic transitions: Towards a new synthesis. Philos Trans R Soc Lond B Biol Sci
2016;371:20150438; doi: 10.1098/rstb.2015.0438
- {{cite key="B77" doi="10.1371/journal.pcbi.1005358" pmid="28384156" label="77." text="77."}}  (2017). Kouvaris K, Clune J, Kounios L, et al. 
How evolution learns to generalise: Using the principles of learning theory to understand the evolution of developmental organisation. PLoS Comput Biol
2017;13:e1005358; doi: 10.1371/journal.pcbi.1005
- {{cite key="B78" doi="10.1016/j.tree.2015.11.009" pmid="26705684" label="78." text="78."}}  (2016). Watson RA, Szathmary E. How can evolution learn?
Trends Ecol Evol
2016;31:147–157; doi: 10.1016/j.tree.2015.11.009
- {{cite key="B79" doi="10.3390/e24060819" pmid="35741540" label="79." text="79."}}  (2022). Fields C, Levin M. Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments. Entropy (Basel)
2022;24:819; doi: 10.3390/e24060819
- {{cite key="B80" doi="10.1038/s41586-021-03453-y" pmid="34135518" label="80." text="80."}}  (2021). Kaspar C, Ravoo BJ, van der Wiel WG, et al. 
The rise of intelligent matter. Nature
2021;594:345–355; doi: 10.1038/s41586-021-03453-y
- {{cite key="B81" doi="10.1002/advs.202001384" pmid="32999844" label="81." text="81."}}  (2020). Pishvar M, Harne RL. Foundations for soft, smart matter by active mechanical metamaterials. Adv Sci (Weinh)
2020;7:2001384; doi: 10.1002/advs.202001384
- {{cite key="B82" doi="10.1016/j.tics.2014.04.004" pmid="24839893" label="82." text="82."}}  (2014). Pfeifer R, Iida F, Lungarella M. Cognition from the bottom up: On biological inspiration, body morphology, and soft materials. Trends Cogn Sci
2014;18:404–413; doi: 10.1016/j.tics.2014.04.004
- {{cite key="B83" doi="10.1098/rstb.2016.0420" pmid="29061893" label="83." text="83."}}  (2017). Ratcliff WC, Herron M, Conlin PL, et al. 
Nascent life cycles and the emergence of higher-level individuality. Philos Trans R Soc Lond B Biol Sci
2017;372:20160420; doi: 10.1098/rstb.2016.0420
- {{cite key="B84" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="84." text="84."}}  (2016). Baluška F, Levin M. On having no head: Cognition throughout biological systems. Front Psychol
2016;7:902; doi: 10.3389/fpsyg.2016.00902
- {{cite key="B85" doi="10.1152/physiol.00027.2019" pmid="31799909" label="85." text="85."}}  (2020). Fields C, Bischof J, Levin M. Morphological coordination: A common ancestral function unifying neural and non-neural signaling. Physiology (Bethesda)
2020;35:16–30; doi: 10.1152/physiol.00027.2019
- {{cite key="B86" doi="10.1080/19420889.2016.1192733" pmid="27574538" label="86." text="86."}}  (2016). Sullivan KG, Emmons-Bell M, Levin M. Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration. Commun Integr Biol
2016;9:e1192733; doi: 10.1080/19420889.2016.1192733
- {{cite key="B87" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="87." text="87."}}  (2021). Levin M. Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer. Cell
2021;184:1971–1989; doi: 10.1016/j.cell.2021.02.034
- {{cite key="B88" doi="10.1039/c5ib00221d" pmid="26571046" label="88." text="88."}}  (2015). Pezzulo G, Levin M. Re-membering the body: Applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr Biol (Camb)
2015;7:1487–1517; doi: 10.1039/c5ib00221d
- {{cite key="B89" doi="10.1016/j.bbrc.2020.10.077" pmid="33162026" label="89." text="89."}}  (2020). Levin M. Life, death, and self: Fundamental questions of primitive cognition viewed through the lens of body plasticity and synthetic organisms. Biochem Biophys Res Commun
2020;564:114–133; doi: 10.1016/j.bbrc.2020.10.077
- {{cite key="B90" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="90." text="90."}}  (2019). Levin M. The computational boundary of a “self”: Developmental bioelectricity drives multicellularity and scale-free cognition. Front Psychol
2019;10:2688; doi: 10.3389/fpsyg.2019.02688
- {{cite key="B91" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="91." text="91."}}  (2022). Levin M. Technological approach to mind everywhere: An experimentally-grounded framework for understanding diverse bodies and minds. Front Syst Neurosci
2022;16:768201; doi: 10.3389/fnsys.2022.768201
- {{cite key="B92" doi="10.1007/s10339-005-0016-8" pmid="16628463" label="92." text="92."}}  (2006). Lyon P. The biogenic approach to cognition. Cogn Process
2006;7:11–29; doi: 10.1007/s10339-005-0016-8
- {{cite key="B93" doi="10.1038/s41580-020-00284-z" pmid="32782340" label="93." text="93."}}  (2020). Levin M, Bongard J, Lunshof JE. Applications and ethics of computer-designed organisms. Nat Rev Mol Cell Biol
2020;21:655–656; doi: 10.1038/s41580-020-00284-z
- {{cite key="B94" doi="10.1080/15265161.2020.1819471" pmid="33103981" label="94." text="94."}}  (2020). Lewis ACF. Where bioethics meets machine ethics. Am J Bioeth
2020;20:22–24; doi: 10.1080/15265161.2020.1819471
- {{cite key="B95" label="95." text="95."}}  (1991). Smith JA, Boyd KM; Institute of Medical Ethics (Great Britain). Lives in the Balance: The Ethics of Using Animals in Biomedical Research: The Report of a Working Party of the Institute of Medical Ethics. Oxford University Press: Oxford; 199
- {{cite key="B96" doi="10.1016/j.copbio.2018.03.008" pmid="29684787" label="96." text="96."}}  (2018). Mathews J, Levin M. The body electric 2.0: Recent advances in developmental bioelectricity for regenerative and synthetic bioengineering. Curr Opin Biotechnol
2018;52:134–144; doi: 10.1016/j.copbio.2018.03.008
- {{cite key="B97" doi="10.1126/science.abh0474" pmid="35143298" label="97." text="97."}}  (2022). Lee KY, Liu CC, Chen DY, et al. 
An autonomously swimming biohybrid fish designed with human cardiac biophysics. Science
2022;375:639–647; doi: 10.1126/science.abh0474
- {{cite key="B98" doi="10.1038/nature09012" pmid="20463735" label="98." text="98."}}  (2010). Lund K, Manzo AJ, Dabby N, et al. 
Molecular robots guided by prescriptive landscapes. Nature
2010;465:206–210; doi: 10.1038/nature09012
- {{cite key="B99" doi="10.1073/pnas.1817682116" pmid="30635415" label="99." text="99."}}  (2019). Li Z, Seo Y, Aydin O, et al. 
Biohybrid valveless pump-bot powered by engineered skeletal muscle. Proc Natl Acad Sci U S A
2019;116:1543–1548; doi: 10.1073/pnas.1817682116
- {{cite key="B100" doi="10.1038/srep00857" pmid="23155480" label="100." text="100."}}  (2012). Chan V, Park K, Collens MB, et al. 
Development of miniaturized walking biological machines. Sci Rep
2012;2:857; doi: 10.1038/srep00857
- {{cite key="B101" doi="10.1038/s41586-022-04889-6" pmid="35831595" label="101." text="101."}}  (2022). Tan TH, Yang TY, Chen YM, et al. 
Odd dynamics of living chiral crystals. Nature
2022;607:287–293; doi: 10.1038/s41586-022-04889-6
- {{cite key="B102" doi="10.1038/s41467-021-24695-4" pmid="34285228" label="102." text="102."}}  (2021). Vidiella B, Vidiella B, Guillamon A, et al. 
Engineering self-organized criticality in living cells. Nat Commun
2021;12:4415; doi: 10.1038/s41467-021-24695-4
- {{cite key="B103" doi="10.1021/acssynbio.5b00252" pmid="27439436" label="103." text="103."}}  (2016). Urrios A, Macia J, Manzoni R, et al. 
A synthetic multicellular memory device. Acs Synth Biol
2016;5:862–873; doi: 10.1021/acssynbio.5b00252
- {{cite key="B104" doi="10.1016/j.biosystems.2016.01.002" pmid="26868302" label="104." text="104."}}  (2016). Solé R, Amor DR, Duran-Nebreda S, et al. 
Synthetic collective intelligence. Biosystems
2016;148:47–61; doi: 10.1016/j.biosystems.2016.01.002
- {{cite key="B105" label="105." text="105."}}  (2014). Doursat R, Sanchez C. Growing fine-grained multicellular robots. Soft Robot
2014;1:110–121.
- {{cite key="B106" doi="10.1007/S11047-013-9398-1" label="106." text="106."}}  (2013). Doursat R, Sayama H, Michel O. A review of morphogenetic engineering. Nat Comput
2013;12:517–535; doi: 10.1007/S11047-013-9398-1
- {{cite key="B107" doi="10.1007/978-3-642-33902-8_1" label="107." text="107."}}  (2012). Doursat R, Sayama H, Michel O, eds. Morphogenetic Engineering: Reconciling Self-Organization and Architecture. In: Morphogenetic Engineering: Toward Programmable Complex Systems. Springer: Berlin, Heidelberg;
2012; pp. 1–24; doi: 10.1007/97
- {{cite key="B108" doi="10.1063/1.5038337" pmid="31069321" label="108." text="108."}}  (2018). Kamm RD, Bashir R, Arora N, et al. 
Perspective: The promise of multi-cellular engineered living systems. Apl Bioeng
2018;2:040901; doi: 10.1063/1.5038337
- {{cite key="B109" label="109." text="109."}}  (2006). Lohn JD, Hornby GS. Evolvable hardware: Using evolutionary computation to design and optimize hardware systems. IEEE Comput Intell Mag
2006;1:19–27.
- {{cite key="B110" doi="10.1162/artl_a_00330" pmid="33493077" label="110." text="110."}}  (2020). Howison T, Hauser S, Hughes J, et al. 
Reality-assisted evolution of soft robots through large-scale physical experimentation: A review. Artif Life
2020;26:484–506.
