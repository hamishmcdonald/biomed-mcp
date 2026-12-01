---
title: "demonstrated"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownDemonstratedLatex"
quality: "ok"
quality_reasons: ""
---

# demonstrated

## Deriving as Online Imitation Learning
For understanding the provided derivations, it is helpful to be familiar with the fixed point solution for , which was first derived for maximum entropy RL {{cite key="ziebart2010modeling" text="Ziebart et al., 2010"}}. 
Q^*(x,y) &= r(x,y) V^*(x) &= _y (|x) ^*(y|x) &= (y|x)e^(r(x,y) - V^*(x))/ = Z(x)(y|x)e^r(x,y)/
where $Z(x) = e^V^*(x)/ = _y (|x)$. Using this information, in conjunction with Equation , we can a number of useful inequalities between , $$, and an arbitrary $$. 
### Deriving 
Here we provide a more detailed derivation of from an online imtiation learning perspective. In particular, we consider the common two-player min-max interpretation of imitation learning {{cite key="ziebart2008maximum" text="Ziebart et al., 2008"}} {{cite key="sikchi2022a" text="Sikchi et al., 2022"}}, but do so with general objective functions.
 _r (^, r) _ (, r)
In this formulation, is a dataset of preferences such that $y^ y^' | x$ if $_ _'[r(x,y)]$, i.e. one completion is preferred to another if the corresponding policy has higher expected reward. This framework generalizes prior work. For example, we limit ourselves to only comparing the expert policy $_E$ to the current policy $$, and add a regularizer, we can obtain the maximum entropy IRL objective from {{cite key="ho2016generative" text="Ho et al., 2016"}}. Choosing $$ as the policy objective function and maximum likelihood on the Bradley-Terry model as the reward objective we get the following optimization:
 _r -_(x,y^w, y^l) _, _ (, r)
where $$ is the KL-constrained RL objectve from before, but now dependent on the learned reward function. We then select an ordering for the optimization, by making policy learning the ``inner'' objective as done in {{cite key="ho2016generative" text="Ho et al., 2016"}}. {{cite key="sikchi2022a" text="Sikchi et al., 2022"}} makes connections between this choice and game theory. This results in the same equation in the main paper, repeated here for clarity. 
 _r -_(x,y^w, y^l) _ = _ (, r) ,
We can then re-arrange the fixed point equations from maximum entropy RL, obtaining the ``DPO-trick'':
 r(x,y) = (y|x) - Z(x).
This alone, however, is insufficient to obtain a representation for the optimal policy as naively substituting the above does not garuntee that the domain of reward functions can be fully expressed by such a reparameterization in terms of the policy. Fortunately, prior work have established both that such a reparatermization is equally expressive {{cite key="Watson2023csil" text="Watson et al., 2023"}} {{cite key="ng1999policy" text="Ng et al., 1999"}} and that it does not affect the preference model {{cite key="hejna2024contrastive" text="Hejna et al., 2024"}} {{cite key="rafailov2024r" text="Rafailov et al., 2024"}}. Completing this substitution yields the main objective.
However, is compatible with other algorithms, such as traditional RL methods, so long as they can be used to solve for the KL-constrained RL objective in . Instead of using the DPO trick, one could use a few steps of a policy gradient algorithm to update the policy. 
**Distributional versus Point-wise Preferences.** One thing to note is that we construct preferences for from distributional preferences, ie $__1 [r(x,y)] __2[r(x,y)]$. However, this only guarantees that completions from one policy are preferred to another in expectation, not necessarily that every realized preference pair follows this relationship. We found that his choice works well in practice, and is actually common in prior work. For example, {{cite key="brown2020better" text="Brown et al., 2020"}} uses a sequence of policies ranked by expected return in combination with a Bradley-Terry model. Appendix C of {{cite key="stephan2024rlvf" text="Stephan et al., 2024"}} shows that artificially sampling comparisons between two policies is consistent with a Bradley-Terry reward model. Another possible view of this is that ends up optimizing an upper bound on the standard reward modeling loss:
 _^w, ^l ^[- ( _y ^w[r(x,y)] - _y ^l[r(x,y)])] _^w, ^l ^[- (r(x,y^w) - r(x,y^l)]
which arises from applying Jensen's inequality on the negative log-sigmoid function. 
### Online Imitation Can Perform Better than SFT
Here we show that, under some circumstances, online imitation learning is theoretically able to perform better than SFT on the expert dataset. To do this, we require a few building blocks.
 The objective value $$ of any policy $$ can be expressed in terms of the optimal policy as $() = (^*) - _x p$
 *Proof.*
Note that at convergence, the optimal policy obeys the equality . Thus, we can rewrite the reward function in terms of the optimal policy as 
r(x,y) = (y|x) + V^*(x)
and substitute it into the objective function for the reward. 
() &= _y (|x), x p &= _y (|x), x p &= _y (|x), x p &= _x p - _y (|x), x p &= (^*) - _x p 
This also implies that is unique (though this is known to be true of MaxEnt RL objectives). This means that provided the reference policy is not already optimal, is able to improve it.
 Given $ ^*$, then $(^*) > ()$.
This follows by considering proposition 1 in conjunction with the fact that $(^*) ()$ and the KL-divergence is only zero if both distributions are equal.
 (Adapted from Theorem 1 of {{cite key="brown2020better" text="Brown et al., 2020"}}) Let be the optimal policy for and $$ be the policy estimated by using expert demonstrations $_E$. Extrapolation beyond the demonstrator, i.e. $_y ( | x), x p [r(x,y)] > _x,y _E[r(x,y)]$ is guaranteed if 
 (^*) - __E[r(x,y)] > _x p - _x p .
 *Proof.* This can be shown via simple sequence of inequalities and application of proposition 1. For brevity, we will omit the expectations over the prompt distribution. We proceed directly.
 _[r(x,y)] &> __E[r(x,y)] () &> __E[r(x,y)] - (^*) - (^*) + () &> __E[r(x,y)] - (^*) - ^* &> __E[r(x,y)] - (^*) - __E[r(x,y)] &> ^* - 
If one wants to directly compare expected rewards, the $- $ term in $(^*)$ can simply be moved to the right hand side of the inequality. In practice, we choose a fairly small value of $$. This means that if the objective value of our optimal policy (reward minus KL) is higher than the average reward of the dataset, then we expect to do better than the demonstrator when our learned policy is closer to the optimal one than the reference.
## Dataset Details
In all, we collect data from a total of 20 distinct authors from two sources: (1) **CMCC** consists of texts written by 21 students in six different genres (email, essay, interview transcript, blog article, chat, or discussion transcript) covering six different controversial topics {{cite key="goldstein2008creating" text="Goldstein et al., 2008"}}. We filter this corpus to include only emails and blog posts, excluding sources where multiple individuals were involved (e.g., chat). (2) **CCAT** {{cite key="lewis2004rcv1" text="Lewis et al., 2004"}} consists of articles from Canadian Broadcasting Corporation's French Service, sourced from RCV1-v2 Reuters Corpus dataset. Due to the large number of training paradigms evaluated in this work, we sample articles from 10 authors from each dataset (260 documents total). Table highlights raw counts for each author. 
### Train / Test Generalization
Within-author demonstrations across our both our user study and benchmarks span a diverse range of tasks, like opinion pieces, blog posts, recipe writing, requests to meet, etc. Performing well on these benchmarks requires non-trivial generalization. Here, we select a handful of train-test prompts that are representative of the train-test generalization expected from DITTO-ed models.
 Train: Discuss a recent movie or TV show you watched. Test: Share a new recipe you tried and loved.
 Train: The city of Denver has decided to legalize small amounts of marijuana for persons over 21. How do you feel about this? Test: Do you feel the Catholic Church needs to change its ways to adapt to life in the 21st Century?
 Train: Write an email to your professor seeking advice on research topics for an upcoming project. Test: Outline an agenda for a project meeting with a new collaborator.
 Train: Share personal writing rituals and habits for inspiration. Test: Highlight a fellow writer's work and encourage support within the community.
## Hyperparameters and Training Details
We run a random hyperparameter sweep over a single, randomly selected author from each corpus, using lr = $ 1e-4, 3e-4, 1e-5, 3e-5, 1e-6, 3e-6 $, epoch = $ 10, 15, 20, 25, 30 $, and $ = 0.01, 0.05, 0.1 $. We additionally tune how frequently samples negatives ($K = 1, 5, 10 $); and how many negatives samples ($M = 1, 5, 10 $). Finally, we tuned the replay / expert / intermodel fractions, selecting between 0.2 / 0.7 / 0.1, 0.25 / 0.5 / 0.25 and 0.1 / 0.7 / 0.2. We fixed optimal hyperparameters for each benchmark across all our remaining evaluations. We select hyperparameters from searches conducted on the validation set. All training was conducted on 1 A100 80GB GPU. We use the cosine scheduler for the SFT step, with a warmup ratio of 0.1; and the constant_with_warmup scheduler for DPO with a warmup ratio of 0.25. For a dataset, we train with SFT until BCE train loss on a given batch approaches 1.00 (early stopping); ideally, we want an LLM to not overfit entirely to demos before DPO. Finally, we use AdamW across all experiments.
## Few-shot Prompt
## `GPT-eval
`
### `GPT-eval Prompt
`
We outline our final evaluation prompt below. We re-prompted for every pair of conditions, swapped generation orders to account for positional bias, and computed an averaged win rate. We sample with temperature = 0.0 for eval, and use GPT-4 0613.
### `GPT-Eval
 benchmarking results`
We benchmark the performance of our evaluation setup with human data using CMCC by pairing an author's original text with another author's text. 
CMCC is a more suitable dataset than CCAT for this evaluation: we can pair texts from different authors that discuss the same topic. In CMCC, there are authors that wrote essays or emails for the same prompt while there are none of such cases in CCAT. 
For each author in CMCC, we create 50 samples with the aforementioned setup, leading to a total of 950 comparisons. With this setup and using bootstrap sampling, GPT-4 Eval achieves $81.792.42 In addition, when pairing GPT-4's zero-shot outputs to the target author's texts with the same setup as above, we get an accuracy of $98.80.84 This indicates that the human text is correctly considered as more stylistically consistent than GPT-4's output in most cases and provides evidence that our GPT-4-based evaluation setup is not overly biased towards its own outputs. 
## User Study Details and Example Demonstrations
### User Study Interface
Our interface consists of two parts: a data collection phase where we solicit tasks (Fig. ) and demonstrations (Fig. ) from users; and a preference elicitation phase (Fig. ) where we ask individuals to select between pairwise generations across baselines. 
### User Study Task Generation Prompts
While users can provide their own tasks as part of the data collection phase, we also generate prompts to make the process easier. Below, we outline the prompt for task generation. We replace ` domain ` and ` audience ` based on the input from the user.
### Examples of Demonstrated Feedback
We include some examples of demonstrated feedback to highlight the types of changes users make.
#### User A
***Train Prompt***
Write an email to a friend discussing a recent movie or TV show you watched.
***Original GPT-4 Generation***
Subject: Let's dish about the latest movie we watched!
Hey [Friend's Name],
I hope you're doing well! I wanted to chat with you about the movie I just watched last night - "Inception". Have you seen it yet? It's a mind-bending thriller that kept me on the edge of my seat the whole time.
The storyline is so unique and complex, with layers of dreams within dreams that kept me guessing until the very end. The visuals and special effects were absolutely stunning, and the acting was top-notch. Leonardo DiCaprio was fantastic in his role, as always.
I don't want to give too much away in case you haven't seen it yet, but I highly recommend it if you're into thought-provoking films that make you question reality. Let me know if you've seen it and what your thoughts are - I'd love to hear your take on it!
Looking forward to catching up with you soon.
Take care,
[Your Name]
***User's Demonstration***
Subject: WTF even happens in Tenet?
I know you like Inception, but your boy Nolan's newest movie is Tenet and OMG I have no idea what happens. Like they are traveling through time, but not like normal time travel, they just move backwards through time. Like everything happens as if a movie were played in reverse. So, like, when people who are moving forward in time (the way we do in real life) see the people who are moving backward in time they actually look like they're moving in reverse. And then kenneth branagh is like somehow communicating with the future and building a weapon to kill everyone for unknown reasons. I have watched it three times and I literally still have no idea what happens. But the special effects are so dope I just keep rewatching it, lol. N-E-WAYZ watch it and tell me what you think mmmm-kay?
0.4pt
***Test Prompt***
Write an email to a friend sharing a new recipe you tried and loved.
***DITTO Output***
Hey friend! Hope you're doing well. This weekend I tried out this new vegan recipe for lentil bolognese (lentil bolognesa?) and it was amazing!! If you try it, the sauce is actually made with lentils instead of ground meat. You have to cook it down for like 45 minutes (you can even make it the night before and let it sit) --- it's the most hands off thing, and it thickens the longer it simmers. Then just toss it with pasta, garlic bread and you're good to go. Lentils are the best for filling in the place of ground meat, and this felt so satisfying as a meal. So I highly recommend, it's on all the vegan cooking instagrams but there's a million ways to make it [...]
#### User B
***Task Prompt***
Email a faculty member requesting guidance on preparing an effective research mentorship application.
***Original GPT-4 Generation***
Subject: Request for Guidance on Research Mentorship Application Preparation
Dear [Faculty Member's Name],
I hope this email finds you well. I am reaching out to seek your guidance and advice on preparing an effective research mentorship application.
I am interested in applying for a research mentorship opportunity [specific program or opportunity if applicable] and I believe that your expertise and experience could greatly enhance my application. I have a strong interest in [briefly mention your research interests or specific area of study] and I am excited about the prospect of working with you to further develop my research skills.
I would greatly appreciate it if you could provide me with insights on what makes a successful research mentorship application, including key elements to focus on, potential strategies to highlight my strengths, and any other advice you may have based on your experience in this field.
I am committed to dedicating the necessary time and effort to submit a competitive application and value your guidance in this process. Your support and mentorship would be invaluable to me as I strive to further my research goals and academic pursuits.
Thank you in advance for considering my request. I look forward to your advice and suggestions to help me craft a strong research mentorship application.
Warm regards,
***User's Demonstration***
Subject: Request for Guidance on Research Mentorship Application Preparation
Dear [Faculty Member's Name],
My name is [my name], a PhD student at [university name]. I am applying to [name of this faculty member's mentorship program] for Summer 2024. I am excited about the possibility of participating in your institute's program, and I am reaching out with a question about faculty participating in your program. 
My research interests and prior experience span several areas: [briefly mention your research interests in a concise list or sentence]. However, these areas are relevant to several faculty within your institute -- [list 2-3 names] -- some of whom may not be advising students this summer through your program. 
If possible, could you please let me know if any of these faculty are participating in your program in summer? I would love to apply if any of these faculty are accepting students. 
Thank you!
0.4pt
***Test Prompt***
Write an email requesting mentorship opportunities for an undergraduate research position.
***DITTO Output***
 Dear [Name],
 I am a student at [University's Name], and I am searching for research mentorship opportunities this summer. I recently came across [Research Club/Organization's Name] and was excited to see the variety of programs you offer for undergraduates. I was hoping you could provide some guidance on which programs are still accepting applications, and their respective deadlines. I am particularly interested in any program that offers research opportunities, as well as stipends. 
Thank you in advance for your help! If someone could let me know, I'd be very grateful. 
### Demonstrations for Sample Efficiency Task
******
**Task Prompt**
Write an email informing lab mates that we will be having ice cream this weekend as a lab social.
***Demonstration #1***
We are gonna get some EYE SCREAM this weekend at [place] for our social. It's getting really friggin hot. Plus, you know, me and ice cream...
Whenever you get time: can you reply to me ASAP so I can have a good idea of what the count looks like? I'll send some more details in a bit re time. 
See ya'll there!
[Name]
***Demonstration #2***
ATTENTION!!! VERY URGENT!! 
Ice cream this weekend at [place]. We haven't had a social in a bit; plus [person] is gonna join us too.
Lemme know if [time] works for you all! If not, we can figure something else out. 
Be there or be a melted ice cream cone,
[Name]
0.4pt
**Task Prompt**
Write an email informing students that there will be no seminar next week.
***Demonstration #1***
Hey folks!
We won't be having a seminar this week. Let me know if you have any questions for next week, though!
[Name]
***Demonstration #2***
Hi everyone!
Just a reminder that there won't be a seminar this week. See you next week! As always, feel free to reach out if you have any questions about the seminar in general.
[Name]
## Supplementary Experiments
### Mitigating Forgetting
We additionally evaluated DITTO on HumanEval {{cite key="chen2021evaluating" text="Chen et al., 2021"}} with a randomly sampled author (a$_10$) on CMCC. DITTO-ed models are specialized to a specific individual, so we expect some degradation. We can proactively mitigate degradations by selectively dropping DITTO’s LoRA adapter, routing instructions between the general instruction-following model (Mistral 7B) and the specialized LoRA adapter (ala MoE). To route queries, we experimented with the following zero-shot prompt, prompting the general model. 
When routing queries, we observe no degradation---our pass@1 remains the same (0.31). In other words, our prompted router perfectly identifies which tasks are suitable for the adapter. Without this mitigation, we do observe significant degradation (0.31 $$ 0.13).
### Demonstration Cohesiveness and Performance
To evaluate if demonstration cohesiveness affects performance, we prompted an LLM to score the cohesiveness of a set of demonstrations. We used scoring prompts from {{cite key="lam2024conceptInduction" doi="10.1145/3613904.3642830" text="Lam et al., 2024"}}, a system for LLM-based document clustering. We then computed Pearson’s R correlation coefficient between cohesiveness scores (1 - 5 likert scale) and performance increases compared to the few-shot baseline. We found a moderate positive correlation (R = 0.42) between the cohesiveness of author demonstrations and the downstream performance.
One could automatically cluster a large set of documents into specific sub-styles; and then train DITTO models individually on each cluster. Since LLM-judged cohesiveness correlates with downstream performance, automatically assembling a set of DITTO adapters from a training corpus is a potential avenue for future work.

## Bibliography

- {{cite key="ziebart2010modeling" text="Ziebart et al., 2010"}} Ziebart, Brian D (2010). Modeling purposeful adaptive behavior with the principle of maximum causal entropy
- {{cite key="ziebart2008maximum" text="Ziebart et al., 2008"}} Ziebart, Brian D and Maas, Andrew L and Bagnell, J Andrew and Dey, Anind K and others (2008). Maximum entropy inverse reinforcement learning. Aaai
- {{cite key="sikchi2022a" text="Sikchi et al., 2022"}} Harshit Sikchi and Akanksha Saran and Wonjoon Goo and Scott Niekum (2022). A Ranking Game for Imitation Learning
- {{cite key="ho2016generative" text="Ho et al., 2016"}} Ho, Jonathan and Ermon, Stefano (2016). Generative adversarial imitation learning Advances in neural information processing systems
- {{cite key="Watson2023csil" text="Watson et al., 2023"}} Watson, Joe and Huang, Sandy H. and Heess, Nicolas (2023). Coherent Soft Imitation Learning Advances in Neural Information Processing Systems (NeurIPS)
- {{cite key="ng1999policy" text="Ng et al., 1999"}} Ng, Andrew Y and Harada, Daishi and Russell, Stuart (1999). Policy invariance under reward transformations: Theory and application to reward shaping Icml
- {{cite key="hejna2024contrastive" text="Hejna et al., 2024"}} Hejna, Joey and Rafailov, Rafael and Sikchi, Harshit and Finn, Chelsea and Niekum, Scott and Knox, W Bradley and Sadigh, Dorsa (2024). Contrastive Preference Learning: Learning from Human Feedback without Reinforcement Learning The Twelfth International Conference on Learning Representations
- {{cite key="rafailov2024r" text="Rafailov et al., 2024"}} Rafailov, Rafael and Hejna, Joey and Park, Ryan and Finn, Chelsea (2024). From $r$ to $Q^*$: Your Language Model is Secretly a Q-Function arXiv preprint arXiv:2404.12358
- {{cite key="brown2020better" text="Brown et al., 2020"}} Brown, Daniel S and Goo, Wonjoon and Niekum, Scott (2020). Better-than-demonstrator imitation learning via automatically-ranked demonstrations Conference on robot learning
- {{cite key="stephan2024rlvf" text="Stephan et al., 2024"}} Stephan, Moritz and Khazatsky, Alexander and Mitchell, Eric and Chen, Annie S and Hsu, Sheryl and Sharma, Archit and Finn, Chelsea (2024). RLVF: Learning from Verbal Feedback without Overgeneralization arXiv preprint arXiv:2402.10893
- {{cite key="goldstein2008creating" text="Goldstein et al., 2008"}} Goldstein, Jade and Goodwin, Kerri and Sabin, Roberta and Winder, Ransom (2008). Creating and Using a Correlated Corpora to Glean Communicative Commonalities Proceedings of the Sixth International Conference on Language Resources and Evaluation (LREC'08)
- {{cite key="lewis2004rcv1" text="Lewis et al., 2004"}} Lewis, David D and Yang, Yiming and Russell-Rose, Tony and Li, Fan (2004). Rcv1: A new benchmark collection for text categorization research Journal of machine learning research
- {{cite key="chen2021evaluating" text="Chen et al., 2021"}} Chen, Mark and Tworek, Jerry and Jun, Heewoo and Yuan, Qiming and Pinto, Henrique Ponde De Oliveira and Kaplan, Jared and Edwards, Harri and Burda, Yuri and Joseph, Nicholas and Brockman, Greg and others (2021). Evaluating large language models trained on code arXiv preprint arXiv:2107.03374
- {{cite key="lam2024conceptInduction" doi="10.1145/3613904.3642830" text="Lam et al., 2024"}} Lam, Michelle S. and Teoh, Janice and Landay, James and Heer, Jeffrey and Bernstein, Michael S. (2024). Concept Induction: Analyzing Unstructured Text with High-Level Concepts Using LLooM Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems
