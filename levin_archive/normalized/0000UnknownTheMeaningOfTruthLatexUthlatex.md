---
title: "The Meaning of Truth"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownTheMeaningOfTruthLatex"
quality: "ok"
quality_reasons: ""
---

# The Meaning of Truth


## Abstract

We present a hierarchy of natural language understanding abilities and argue for the importance of moving beyond assessments of understanding at the lexical and sentence levels to the discourse level. We propose the task of *anaphora accessibility* as a diagnostic for assessing discourse understanding, and to this end, present an evaluation dataset inspired by theoretical research in dynamic semantics. We evaluate human and LLM performance on our dataset and find that LLMs and humans align on some tasks and diverge on others. Such divergence can be explained by LLMs' reliance on specific lexical items during language comprehension, in contrast to human sensitivity to structural abstractions.

## Introduction

 

The success of modern large language models (LLMs) depends on their capacity for natural language understanding (NLU), i.e., the ability to extract the semantic information contained in a text. Systematic assessment of NLU abilities has been carried out using a diverse set of evaluation tasks, but few of them target whether LLMs accurately represent and update states of natural language discourse. Successful interpretation of discourse requires the ability to use pronominal expressions to refer to entities that have been introduced in a text.

The felicity of **pronominal anaphora**, i.e., using pronouns to refer back to discourse referents introduced earlier, is influenced by the semantic scope of the antecedent:

<demo> 
 A, #Every farmer worked in his field. He dreamed of the harvest.

Example () shows that an entity introduced by an existential quantifier is **accessible** in the same sentence, as well as in subsequent sentences. In contrast, entities introduced by universal quantifiers are only accessible to pronouns in the same sentence; anaphora is infelicitous otherwise. This is illustrated in Figure : the discourse referent is **subordinated** to the universal quantifier --- that is, inaccessible outside its scope, which extends to the end of the first sentence in the sequence. This makes subsequent reference to *he* in the second sentence infelicitous.

The process of introducing discourse referents is formalized in `dynamic' variants of formal semantics (e.g., {{cite key="heim1983projection" text="Heim et al., 1983"}} {{cite key="groenendijk1991dynamic" text="Groenendijk et al., 1991"}} {{cite key="kamp2010discourse" text="Kamp et al., 2010"}}). In dynamic semantics, utterances precipitate changes in the discourse state, for example by introducing discourse referents. This gives rise to notions of discourse or textual scope which differentiate (e.g.) existential and universal quantifiers, in line with Figure .

Here, we focus on one aspect of discourse-level semantic knowledge, namely the fine-grained interactions between semantic scope and referent accessibility. We investigate whether LLMs demonstrate knowledge of the semantic scope properties of various quantifiers and logical connectives, and whether this knowledge is used to generate and update representations of discourse states in human-like ways. 

 We make the following contributions:

 In Section , we propose a hierarchy of levels of semantic understanding abilities, which can serve as a guideline for characterizing the kinds of semantic knowledge that LLMs have.
 In Section , we propose an evaluation dataset covering discourse anaphora across a variety of linguistic constructions, all of which require sensitivity to the way in which the form of language determines the ways discourse states are implicitly updated in natural discourse. 
 In Sections through , we evaluate both LLMs and humans with our dataset, and uncover intriguing patterns where human and model behavior align and differ.

## Levels of Semantic Understanding

 

Figure illustrates three different levels of natural language understanding: (i) lexical level, (ii) sentential level, and (iii) discourse level. Semantic competence, we propose, requires knowledge of all of these. We discuss each one in detail and review existing work that has tried to evaluate LLM capacities at that level. 

### Lexical Level

We define lexical level understanding as **knowing the meaning of individual lexical items**. This requires knowledge of a word's extension (the objects in the world that a word picks out) and its intension (the objects it would pick out if the world were different). 
Such knowledge allows a competent speaker to make judgments of synonymy, antonymy, entailment and the like. In LLMs, lexical knowledge corresponds to vector representations of individual tokens.

{{cite key="moskvoretskii-etal-2024-taxollama" doi="10.18653/v1/2024.acl-long.127" text="Moskvoretskii et al., 2024"}} summarize a range of Natural Language Understanding (NLU) tasks that assess lexical level understanding: Word Sense Disambiguation, Hypernym Discovery, Taxonomy Construction, Lexical Entailment, etc.

Another test of lexical semantic understanding derives from the analogical reasoning tests explored by {{cite key="mikolov-etal-2013-linguistic" text="Mikolov et al., 2013"}}, where word meaning is needed to complete analogies such as *man*:*king* as *woman*:*X*. 
All of these tasks rely on knowledge of word meaning that is independent of the effects on meaning that derives from the composition of words in phrases and sentences. 

### Sentence Level

On top of the building blocks provided by lexical understanding, sentence understanding is **the ability to integrate lexical meanings in phrases and to form coherent semantic representations for sentences**. 
Traditionally, sentence-level meaning is identified with truth conditions and encoded using a logical formalism with rigorously defined semantics (e.g., {{cite key="HeimKratzer:1998" doi="10.3758/s13428-019-01237-x" text="Anwyl-Irvine et al., 2020"}}).

A model's capacity to encode the truth conditions of single sentences is implicated in important NLU tasks such as Natural Language Inference (NLI), which requires LLMs to form accurate meaning representations for two sentences and classify their logical relations as entailment, contradiction, or neutral {{cite key="williams-etal-2018-broad" doi="10.18653/v1/N18-1101" text="Williams et al., 2018"}}. Similar evaluation tasks have been created for pragmatic inferences, targeting implicature and presupposition {{cite key="jeretic-etal-2020-natural" doi="10.18653/v1/2020.acl-main.768" text="Jeretic et al., 2020"}}. These works investigate meaning representations of pairs of minimally different sentences, either with respect to logical relations or pragmatic relations, without the need to connect the two sentences in sequential order or track changes at the discourse level. Another type of work at the sentence level involves ambiguities, such as scope ambiguity (e.g., {{cite key="kamath-etal-2024-scope" doi="10.1162/tacl_a_00670" text="Kamath et al., 2024"}}): a single sentence with multiple quantifiers might allow different interpretations given specific scopal arrangements between the quantifiers.

### Discourse Level

We define discourse level understanding as **the ability to integrate the meaning of consecutive sentences into a unified discourse representation**. Discourse-level meaning requires moving beyond formalisms that express meaning as a static representation of truth conditions to dynamic formalisms in which meaning accrues via update to a contextual representation or state.

One type of task that probes discourse level understanding is discourse parsing (e.g., {{cite key="maekawa-etal-2024-obtain" text="Maekawa et al., 2024"}}), which evaluates the ability of a model to determine the relationships between sentences, such as *elaboration*, *attribution*, etc. While informative, this task requires the adoption of specific assumptions about the structure and categories that determine discourse relations. 

An alternative, more theory-neutral evaluation considers the accumulation of information through a discourse. {{cite key="li-etal-2021-implicit" doi="10.18653/v1/2021.acl-long.143" text="Li et al., 2021"}} examine the tracking of the state of individuals and situations across a text. They probed the internal representations of encoder-decoder transformers and found localizable, interpretable structures, supporting the claim that pretrained language models implicitly simulate entity tracking processes dynamically. {{cite key="kim-schuster-2023-entity" doi="10.18653/v1/2023.acl-long.213" text="Kim et al., 2023"}} extended the paradigm in {{cite key="li-etal-2021-implicit" doi="10.18653/v1/2021.acl-long.143" text="Li et al., 2021"}} by removing the potential shortcuts that models can use in inferring the states of discourse entities. 
This line of work uses natural language to explicitly describe the initial state of a situation as well as each subsequent change in the state (e.g. *Box 1 contains the book. Box 2 contains the apple.... Move the book into Box 2...*), thereby functionally similar to the core idea of dynamic semantics. However, because of the simplicity of the language involved, this task did not probe sensitivity to the specific lexical items and syntactic structures that impact the evolution of discourse state, the focus of the current work.

Another line of evaluation targets how processing each sentence in a discourse impacts the entities that can be discussed, the task of discourse entity recognition {{cite key="schuster-linzen-2022-sentence" doi="10.18653/v1/2022.naacl-main.71" text="Schuster et al., 2022"}} {{cite key="zhu-frank-2024-lieder" doi="10.18653/v1/2024.acl-long.746" text="Zhu et al., 2024"}}. {{cite key="schuster-linzen-2022-sentence" doi="10.18653/v1/2022.naacl-main.71" text="Schuster et al., 2022"}} examine sensitivity to the scope of negation at the discourse level: an indefinite interpreted within the scope of negation should not introduce an entity that can be referred to. They found that while LLMs indeed exhibit such sensitivity, their performance is not systematic. {{cite key="zhu-frank-2024-lieder" doi="10.18653/v1/2024.acl-long.746" text="Zhu et al., 2024"}} extended their paradigm by increasing the types of test items, which allows for the evaluation of the semantic properties that govern discourse entity introduction and reference. 

However, both {{cite key="schuster-linzen-2022-sentence" doi="10.18653/v1/2022.naacl-main.71" text="Schuster et al., 2022"}} and {{cite key="zhu-frank-2024-lieder" doi="10.18653/v1/2024.acl-long.746" text="Zhu et al., 2024"}} only evaluated LLMs on sentences of a rather simple structure, such as *John owns a dog but Mark does not own a dog*, which only considers negation as the scope that interacts with discourse entities. This gap in the literature calls for a more comprehensive evaluation of **other scopes** (such as existentials, universals, conditionals, and disjunctions) that interact with discourse entities, as in the present study.

## Evaluating Discourse-level Meaning Representation: Case Study on Anaphora (In)accessiblity

As discussed in the previous section, existing work on the evaluation of LLMs' discourse level semantic understanding leaves unexplored the implications of the fine details of semantic composition and scope on the representation of discourse context. 

As we elaborate below, 
the scopal properties of quantifiers and logical connectives that are determined by sentence level semantic interpretation play a significant role in discourse level interpretation: depending on the semantic operator, they may license discourse entities only within their scope. 

We exploit such patterns of anaphora as a case study for diagnosing sensitivity to the structure-sensitive aspects of the discourse state-updating process. 
Thus, our work provides another way of studying LLMs' state-tracking ability, through attention to the linguistic details of the discourse as opposed to the world model consequences of the actions described in a discourse. 

### Constructions

 
We consider three operators whose scope plays a significant role in licensing discourse anaphora: universal quantifiers, negation, and disjunction.

#### Universal Quantifiers

 
 The first case of anaphora (in)accessiblity that we consider is the universal quantifier. 
We start with a simple example, which contrasts the behavior of sentences whose subjects involve the quantifiers *a* and *every*. 
<ae>
 : A farmer worked in the field.
 : #Every farmer worked in the field.
 : He dreamed of the harvest.

As shown in Figure , (c) is felicitous following (a), but not following (b). This is because the semantic scope of the existential quantifier extends indefinitely to the right, but the pronoun *he* in (c) is outside the scope of the universal quantifier in (b). 
In sum, the scope of universal quantifiers serves as a boundary for anaphoric accessibility. An LLM capable of discourse level understanding should therefore accurately represent the effects on the discourse context of examples like (b) and reject the infelicitous continuation (c).

A more complex case of anaphora accessibility is known as `donkey conditionals' in the dynamic semantics literature {{cite key="kanazawa1994weak" text="Kanazawa et al., 1994"}}. In such cases, a discourse entity is introduced via an existential quantifier in the antecedent of a conditional. In such cases, the indefinite licenses pronouns in the conditional's consequent, but not in subsequent sentences. We consider 3 cases: two types of conditional sentences, namely *if* and *whenever* conditionals, and conjoined sentences with an existential object in the first conjunct. 
<donkey>
 (*Exi*): John owns a donkey, and he beats it. 
 (*Cond*): #If John owns a donkey, he beats it. 
 (*When*): #Whenever John owns a donkey, he beats it.
 (*Cont*): It is a big one.

Such cases can be assimilated to the quantifier cases discussed above, if we assume the conditional clauses implicity introduce a universal quantifier that is not directly tied to a lexical quantifier (see Figure ). 

Assuming this to be the case, the pronoun *it* in (d) is outside the scope of the implicit universal quantifier in (b) and (c), rendering the continuation (d) infelicitous. The same continuation, however, is acceptable in (a) for the same reasons as in why (a). Thus, determining that this continuation sentence is infelicitous after (b) and (c) requires accurate processing of the context sentence in preparation for the continuation and subsequent integration, which is exactly what we define as understanding at the discourse level.

#### Negation

 
Negation is another logical connective that modulates anaphora accessibility---in general, it is impossible to refer back to discourse referents that are introduced within its scope. However, double negation is an exception (see {{cite key="hofmann2024anaphoric" text="Hofmann et al., 2024"}} for discussion and references). 
<dne>
 (*Exi*): The farmer owned a cow. 
 (*Neg*): #The farmer didn't own a cow. 
 (*DN*): It was not the case that the farmer didn't own a cow.
 (*Cont*): (In fact,) It was (just) away on the meadow.

Consider the four conditions (a-c) with negation, each followed by the same continuation (d):

As is analyzed by {{cite key="hofmann2024anaphoric" text="Hofmann et al., 2024"}} and illustrated in Figure , the local context of the *cow* referent in is veridical, and the speaker is committed to the existence of *a cow* owned by *the farmer*. In other words, two negations cancel each other out. Thus, is semantically equivalent to , and both of them license the anaphora *it* in . In contrast, no discourse referent of *a cow* exists outside the scope of negation in , which makes it an infelicitous context for the subsequent anaphora.
Here, we examine whether LLMs know the semantic scope of negation and whether negation's inaccessibility can be reversed in double negation contexts.

#### Disjunction

 
Negation within disjunctions adds another layer of complexity to anaphora accessibility. {{cite key="Evans:1977" doi="10.1080/00455091.1977.10717030" text="Chierchia et al., 1990"}} observes that discourse referents introduced through existentials within a first disjunct do not license anaphora in the second disjunct. Surprisingly, however, a discourse referent introduced with a negative quantifier in a first disjunct does. We see this contrast in the first two examples of (5):

<andor>
 : #Either there was a manuscript, or it was hidden by the librarian.
 : Either there was no manuscript, or it was hidden by the librarian.
 : There was no manuscript, or it was hidden by the librarian.
 : #There was no manuscript, and it was hidden by the librarian.
 

(c) demonstrates that the presence or absence of the lexical item *either* to introduce the disjunct does not have any impact on the discourse semantics. Finally, (d) shows that negative quantifiers in conjunction do not have similar effects. 

### Experiment Design

 We investigated the performance of four open-source LLMs (`Llama3-2-1B`, `Llama3-2-3B`, `Llama3-1-8B` and `Llama3-1-8B-Instruct` {{cite key="dubey2024llama" text="Dubey et al., 2024"}}), and two closed-source LLMs (GPT `babbage-002` and `davinci-002`) on our constructed dataset through the Huggingface transformer API {{cite key="wolf2019huggingface" text="Wolf et al., 2019"}} and the OpenAI API respectively. We ran inference using an NVIDIA A100 GPU with 32GB of memory allocated.

To establish a human baseline for models' performance, we recruited 104 participants over Prolific. Each participant did 66 forced-choice trials, with 22 experimental items and 44 fillers. In each trial, participants were visually presented with 2 minimally different sentences on the screen, and they were asked to choose the more acceptable sentence from the pair. 

See Appendix for more details on our experiment design. Human results are presented in the following sections along with language model performance.

Experimental stimuli were generated from a set of structural templates containing the target constructions. For each experiment, we manually constructed 32 semantically plausible simple sentence frames with the help of GPT-4o {{cite key="openai2024gpt4ocard" text="OpenAI et al., 2024"}}, following the example sentences shown in Section . Test sentences were then manually inspected by linguistics experts to ensure semantic plausibility and (un)acceptability. This yields a set of 9816 experimental sentences in total.

 
We adopt the evaluation paradigm in {{cite key="futrell-etal-2019-neural" doi="10.18653/v1/N19-1004" text="Futrell et al., 2019"}} that considers LLMs as psycholinguistic subjects. That is, for each evaluated sentence, we take the surprisal (i.e., the negative log probability) assigned by the model to individual tokens, defined in Equation :

 surprisal(w_i) = P(w_i | w_1, ..., w_i-1)

The total probability the model assigns to a sentence or part of a sentence is obtained by taking the sum of $surprisal(w_i)$ for each target token $w_i$. The surprisal values serve as the base measurement for the analyses of each individual experiment described in the following sections. 

## Experiment 1: Universal

 

In this section, we discuss models' performance on anaphora accessibility with regard to the universal quantifier as discussed in Section . 

In general, given different context sentences and the same continuation, we expect models to assign a higher conditional probability to the continuation given a context in which it is felicitous than another context in which it is infelicitous. In other words, we expect the following inequalities to hold if LLMs exhibit discourse level understanding abilities with regard to universal quantifiers.

 p(|) > p(|) p(|) > p(|) p(|) > p(|)

However, one problem about this measure is that it is too lenient -- although continuations such as (c) are infelicitous after (b), it should become felicitous if *he* is instead embedded inside the scope of (b), such as the contrast below.
<inscope>
 : Every farmer worked in the field. #He dreamed of the vest.
 : Every farmer worked in the field before he dreamed of the harvest.

Therefore, we would expect models to assign a higher probability to (b) than (a). Importantly, the contrast in example () does not exist for their counterparts with the existential quantifier---we would expect a smaller difference in probability between them if the LLMs that we tested have good discourse level understanding abilities. Thus, instead of using equations (2), (3), and (4) as our metric, we adopt the difference-of-difference metric with the general form shown in (5). We binarize the comparison of each trial by recording whether the inequality holds in the predicted direction.

 p( ) &- p( ) & < p( ) &- p( )
 

 As is shown in Figure , all models show above chance performance for the expected inequality in equation (5). Specifically, for the simple comparison between and (leftmost panel in Figure ), we found that the Llama family models that we tested achieved higher accuracy (around 75 This pattern indicates that the LLMs examined know the scope of the discourse entity introduced within the universal quantifier and that it is infelicitous to refer back to such entities outside of the scope.

In addition to the continuation in (d) that starts with *it*, for the comparisons `exi>if` and `exi>whenever`, we also considered a variant where the continuation starts with *he*, such as *He also feeds it*. Given our framing of the anaphora accessibility task, there should not be a difference between *he*-continuations and *it*-continuations---they should both be infelicitous given a preceding or context. Results on this variant are shown in Figure . Interestingly, there is a striking contrast between human and models' performance. While models continue to exhibit the preference for over and , humans actually prefer the universal counterparts for donkey conditionals, which is not predicted in the literature. We believe that this discrepancy could be due to an effect called *telescoping* {{cite key="roberts1989modal" text="Roberts et al., 1989"}}. The intuition is that humans have the tendency to interpret *he*-continuations as being subordinated under the scope of or , which makes *he*-continuations more felicitous than they should be. In comparison, *it*-continuations are less likely to be interpreted in a subordinated way. Another potential factor that might contribute to the human performance difference between *he*- and *it*-continuations is subject bias: since *the farmer* is the subject of the context sentence, it is more saliently represented in the discourse. Therefore, humans are more likely to refer back to it in the continuation using *he*. 
In sum, the models' success on this dataset shows their knowledge of the difference between universal and existential quantifiers.

## Experiment 2: Negation

 
As discussed in Section , the second construction that we are interested in is negation.
Following the reasoning there, we expect the following two inequalities to hold if the LLMs understand the semantic scope of negation:

 p(|) > p(|) p(|) > p(|)

Since every pair of sentences we compare shares the continuation but not the context sentences, we apply the conditional probabilities metric: compare the summed surprisal on tokens in the , with the concatenated context fed to the model as a preamble. 

As shown in the top two panels of Figure , all models succeed in preferring the context over , but three of the models struggle to favor over . In particular, the two `Llama3-1-8B` models show a preference of over , which is the reverse of what is expected. Human results, on the other hand, are high in `Exi>Neg` and exhibit a similar decrease from `Exi>Neg` to `DN>Neg`, but both are reliably above chance.
The most straightforward way to interpret these results is that the LLMs have trouble understanding that is equivalent to in terms of their power in licensing subsequent anaphora to discourse referents introduced within their scopes. However, another hypothesis is that is dispreferred not because the LLMs failed to learn double negation elimination, but simply because sentences have a more complex (and presumably less frequent) structure than its counterpart.

To test this hypothesis, we considered a variant of the test sentences by adding the phrase *in fact* to the beginning of each continuation sentence and computed accuracy using the same inequalities as in (6) and (7). 

The intuition is that adding this phrase helps the models to better process sentences to a larger degree than to process ones.
If the low accuracy that we observed for the `DN>Neg` comparison is due to lexical-level factors, we would expect an increase in accuracy in the variants. In contrast, if models failed to learn the difference between double negation and negation completely, the accuracy of the variants would remain low. 

Results are shown in the bottom two panels of Figure . Compared to the base case, adding *in fact* does help to lift the accuracy for the `DN>Neg` comparison, as most models now have a stronger preference of over . However, adding *in fact* also flips the direction of the `Exi>Neg` comparison, as all models now favor over sentences. In contrast, human patterns remain stable regardless of the addition of *in fact*: they still show a clear preference for and over .

One way to interpret the flipped result is that the phrase *in fact* tends to co-occur with double negation sentences, thereby increasing the conditional probabilities of the continuation. Adding *in fact* to existential sentences makes the discourse less coherent to process, thereby lowering the accuracy in the `Exi>Neg(infact)` comparison. This results in the reversed $>$$>$ ranking by language models.
Although adding *in fact* to the continuation does not change anaphora accessibility, the increase that we observed here suggests that LLMs are sensitive to the presence of specific lexical items and that their performance with respect to identifying the scope of negation is not systematic.

## Experiment 3: Disjunction

 
In the last experiment, we test the constructions presented in Section with respect to disjunction. Since the sentences that we compare share neither the context nor the continuation, we calculate the Syntactic Log-Odds Ratio score (`SLOR`) {{cite key="lau2017grammaticality" text="Lau et al., 2017"}} on each sentence and compare the `SLOR` scores, which is defined as:

 `SLOR`(s) = p_m(s) - _w s p_u(w)|s|

where for sentence $s$, $ p_m(s)$ represents the log probability assigned by the model to the entire sentence (which is equivalent to summing up the surprisals for all tokens in $s$); $ p_u(w)$ represents the unigram probability of each token $w$ in the sentence; and $|s|$ represents the length of the sentence, which is the number of tokens in $s$. Intuitively, the `SLOR` score measures how much *additional* probability the model assigns to the sentence compared to the same bag-of-word, which in turn represents the well-formedness of the sentence, both syntactically and semantically. However, there is no standard on how to interpret the absolute values of the `SLOR` scores. In the current study, we obtain the estimation of the unigram probabilities by counting the frequency of the tokens from a fragment of the OpenWebText Corpus {{cite key="Gokaslan2019OpenWeb" text="Gokaslan et al., 2019"}} obtained from the tokenizers of the Llama3 family and the GPT3 family, respectively.

Recall from Section that and are felicitous, while and are not. Translating the judgments to the metric, we expect the following four inequalities to hold if models exhibit discourse level understanding abilities.

 `SLOR`() > `SLOR`() `SLOR`() > `SLOR`() `SLOR`() > `SLOR`() `SLOR`() > `SLOR`()

 As shown in Figure , models achieved ceiling performance for all comparisons involving ---they demonstrate a preference for this felicitous case over and , which is consistent with human preferences. In contrast, the performance is around chance for the `or>conjunction` comparison, while humans show the predicted preference pattern to a larger extent than all LMs. Strikingly, models exhibit a preference for over (rightmost panel), which is the reverse pattern of what we expect. Humans show no clear preference in this comparison. Overall, the pattern here repeats Experiment 2 in that LLMs' ability to differentiate contexts with different anaphora accessibility depends largely on lexical items and is not systematic---although and are equivalent to each other, models' preference largely depends on whether there is *either* in the sentence. 

## Conclusion

In this paper, we defined a hierarchy of semantic understanding abilities consisting of lexical, sentence, and discourse levels. Filling in the gap in the literature, we constructed an evaluation task of anaphora accessibility that allows for a fine-grained examination of the understanding abilities of LLMs. Results show that our task successfully identified places of convergence and divergence between model and human performance, where LLMs rely on specific lexical cues but humans don't. This work is one further step toward improving the discourse understanding abilities of LLMs.

## Limitations

 
 In the current study, we only tested our datasets with a limited range of LLMs. It would be interesting to see the performances of state-of-the-art language models such as GPT-4o and the DeepSeek model family. The main reason impeding us from testing our dataset on the latest models is that we require access to the logits the models assign to each token, which are not available for the closed-source models. Future studies could consider an alternative version of conducting such evaluation with prompting-based methods.

In addition to the three classes of quantifiers and logical connectives, there is a rich pool of linguistic constructions from the theoretical semantics literature that involve more complex scopal interactions that lead to other predictions about anaphora accessibility. An example is modal subordination (e.g., {{cite key="roberts1989modal" text="Roberts et al., 1989"}}, where the scope of *if*-conditional sentence interacts with modal operators. There are few empirical studies on how humans process such sentences. Future work could further extend our dataset to incorporate a larger variety of constructions and acquire a human baseline.

In Section , we reviewed related works ({{cite key="kim-schuster-2023-entity" doi="10.18653/v1/2023.acl-long.213" text="Kim et al., 2023"}} {{cite key="li-etal-2021-implicit" doi="10.18653/v1/2021.acl-long.143" text="Li et al., 2021"}}) that explicitly investigate the state or discourse entity tracking capability by probing the internal activation states of language models. The current study, despite investigating the discourse updates within natural language instead of simulating discourse updates, remains at the behavioral level and is empirical in nature. Developing methods that explicitly target models' internal representations that correlate with state-update behaviors would bring greater interpretability and could contribute to theory building. Future work could improve our understanding of the processing level details of models on the current dataset by importing techniques from mechanistic interpretability.

## Human Experiment

 
We tested a total of 11 comparison types (3 in Experiment 1, 4 each in Experiments 2 and 3) on human subjects. Each comparison type includes 32 sentence pairs. In each test trial, participants were presented with a pair of sentences in a multiple choice format (see Figure for the experimental interface) and were asked to click on the sentence that they found to be more acceptable. Each participant received 22 test items and 44 filler items, which sums to a total of 66 trials. The filler items were the same across participants and were selected from BLiMP {{cite key="warstadt-etal-2020-blimp-benchmark" doi="10.1162/tacl_a_00321" text="Warstadt et al., 2020"}} such that for each filler minimal pair, one of the sentences is strictly more acceptable than the other. Therefore, we also used filler items as attention checks. Participants who scored below 90 We used the Gorilla Experiment Builder (www.gorilla.sc) to create and host our experiment interface {{cite key="anwyl-irvine_gorilla_2020" text="anwyl-irvine_gorilla_2020"}}, and participants were recruited through Prolific (www.prolific.com) under a university-approved IRB. We recruited a total of 104 native speakers of English without any language or vision-related disorders who also currently reside in the United States. 85 of them (81.73

## Bibliography

- {{cite key="heim1983projection" text="Heim et al., 1983"}} Heim, Irene (1983). On the projection problem for presuppositions Formal semantics--the essential readings
- {{cite key="groenendijk1991dynamic" text="Groenendijk et al., 1991"}} Groenendijk, Jeroen and Stokhof, Martin (1991). Dynamic predicate logic Linguistics and philosophy
- {{cite key="kamp2010discourse" text="Kamp et al., 2010"}} Kamp, Hans and Van Genabith, Josef and Reyle, Uwe (2010). Discourse representation theory Handbook of Philosophical Logic: Volume 15
- {{cite key="harris1954distributional" text="Harris et al., 1954"}} Harris, Zellig S (1954). Distributional structure
- {{cite key="firth1957synopsis" text="Firth et al., 1957"}} Firth, JR (1957). A synopsis of linguistic theory 1930-1955 Studies in Linguistic Analysis, Special Volume/Blackwell
- {{cite key="moskvoretskii-etal-2024-taxollama" doi="10.18653/v1/2024.acl-long.127" text="Moskvoretskii et al., 2024"}} Moskvoretskii, Viktor and Neminova, Ekaterina and Lobanova, Alina and Panchenko, Alexander and Nikishina, Irina (2024). {T}axo{LL}a{MA}: {W}ord{N}et-based Model for Solving Multiple Lexical Semantic Tasks
- {{cite key="bevilacqua2021recent" text="Bevilacqua et al., 2021"}} Bevilacqua, Michele and Pasini, Tommaso and Raganato, Alessandro and Navigli, Roberto (2021). Recent trends in word sense disambiguation: A survey International Joint Conference on Artificial Intelligence
- {{cite key="mikolov-etal-2013-linguistic" text="Mikolov et al., 2013"}} Mikolov, Tomas and Yih, Wen-tau and Zweig, Geoffrey (2013). Linguistic Regularities in Continuous Space Word Representations
- {{cite key="HeimKratzer:1998" doi="10.3758/s13428-019-01237-x" text="Anwyl-Irvine et al., 2020"}} Anwyl-Irvine, Alexander L. and Massonnié, Jessica and Flitton, Adam and Kirkham, Natasha and Evershed, Jo K. (2020). Gorilla in our midst: {An} online behavioral experiment builder Behavior Research Methods
- {{cite key="williams-etal-2018-broad" doi="10.18653/v1/N18-1101" text="Williams et al., 2018"}} Williams, Adina and Nangia, Nikita and Bowman, Samuel (2018). A Broad-Coverage Challenge Corpus for Sentence Understanding through Inference
- {{cite key="jeretic-etal-2020-natural" doi="10.18653/v1/2020.acl-main.768" text="Jeretic et al., 2020"}} Jeretic, Paloma and Warstadt, Alex and Bhooshan, Suvrat and Williams, Adina (2020). Are Natural Language Inference Models {IMPPRESsive}? {L}earning {IMPlicature} and {PRESupposition}
- {{cite key="kamath-etal-2024-scope" doi="10.1162/tacl_a_00670" text="Kamath et al., 2024"}} Kamath, Gaurav and Schuster, Sebastian and Vajjala, Sowmya and Reddy, Siva (2024). Scope Ambiguities in Large Language Models Transactions of the Association for Computational Linguistics
- {{cite key="maekawa-etal-2024-obtain" text="Maekawa et al., 2024"}} Maekawa, Aru and Hirao, Tsutomu and Kamigaito, Hidetaka and Okumura, Manabu (2024). Can we obtain significant success in {RST} discourse parsing by using Large Language Models?
- {{cite key="li-etal-2021-implicit" doi="10.18653/v1/2021.acl-long.143" text="Li et al., 2021"}} Li, Belinda Z. and Nye, Maxwell and Andreas, Jacob (2021). Implicit Representations of Meaning in Neural Language Models
- {{cite key="kim-schuster-2023-entity" doi="10.18653/v1/2023.acl-long.213" text="Kim et al., 2023"}} Kim, Najoung and Schuster, Sebastian (2023). Entity Tracking in Language Models
- {{cite key="koh2022empirical" text="Koh et al., 2022"}} Koh, Huan Yee and Ju, Jiaxin and Liu, Ming and Pan, Shirui (2022). An empirical survey on long document summarization: Datasets, models, and metrics ACM computing surveys
- {{cite key="schuster-linzen-2022-sentence" doi="10.18653/v1/2022.naacl-main.71" text="Schuster et al., 2022"}} Schuster, Sebastian and Linzen, Tal (2022). When a sentence does not introduce a discourse entity, Transformer-based models still sometimes refer to it
- {{cite key="zhu-frank-2024-lieder" doi="10.18653/v1/2024.acl-long.746" text="Zhu et al., 2024"}} Zhu, Xiaomeng and Frank, Robert (2024). {LIEDER}: Linguistically-Informed Evaluation for Discourse Entity Recognition
- {{cite key="kanazawa1994weak" text="Kanazawa et al., 1994"}} Kanazawa, Makoto (1994). Weak vs. strong readings of donkey sentences and monotonicity inference in a dynamic setting Linguistics and philosophy
- {{cite key="roberts1989modal" text="Roberts et al., 1989"}} Roberts, Craige (1989). Modal subordination and pronominal anaphora in discourse Linguistics and philosophy
- {{cite key="hofmann2024anaphoric" text="Hofmann et al., 2024"}} Hofmann, Lisa (2024). Anaphoric accessibility with flat update
- {{cite key="Evans:1977" doi="10.1080/00455091.1977.10717030" text="Chierchia et al., 1990"}} Chierchia, Gennaro (1990). Anaphora and dynamic logic Canadian Journal of Phil.
- {{cite key="dubey2024llama" text="Dubey et al., 2024"}} Dubey, Abhimanyu and Jauhri, Abhinav and Pandey, Abhinav and Kadian, Abhishek and Al-Dahle, Ahmad and Letman, Aiesha and Mathur, Akhil and Schelten, Alan and Yang, Amy and Fan, Angela and others (2024). The llama 3 herd of models arXiv preprint arXiv:2407.21783
- {{cite key="wolf2019huggingface" text="Wolf et al., 2019"}} Wolf, Thomas and Debut, Lysandre and Sanh, Victor and Chaumond, Julien and Delangue, Clement and Moi, Anthony and Cistac, Pierric and Rault, Tim and Louf, R{\'e}mi and Funtowicz, Morgan and others (2019). Huggingface's transformers: State-of-the-art natural language processing arXiv preprint arXiv:1910.03771
- {{cite key="warstadt-etal-2020-blimp-benchmark" doi="10.1162/tacl_a_00321" text="Warstadt et al., 2020"}} Warstadt, Alex and Parrish, Alicia and Liu, Haokun and Mohananey, Anhad and Peng, Wei and Wang, Sheng-Fu and Bowman, Samuel R. (2020). {BL}i{MP}: The Benchmark of Linguistic Minimal Pairs for {E}nglish Transactions of the Association for Computational Linguistics
- {{cite key="Davies2008coca" text="Davies, 2008"}} Mark Davies (2008). The Corpus of Contemporary American English (COCA)
- {{cite key="openai2024gpt4ocard" text="OpenAI et al., 2024"}} OpenAI and : and Aaron Hurst and Adam Lerer and Adam P. Goucher and Adam Perelman and Aditya Ramesh and Aidan Clark and AJ Ostrow and Akila Welihinda and Alan Hayes and Alec Radford and Aleksander Mądry and Alex Baker-Whitcomb and Alex Beutel and Alex Borzunov and Alex Carney and Alex Chow and Alex Kirillov and Alex Nichol and Alex Paino and Alex Renzin and Alex Tachard Passos and Alexander Kirillov and Alexi Christakis and Alexis Conneau and Ali Kamali and Allan Jabri and Allison Moyer and Allison Tam and Amadou Crookes and Amin Tootoochian and Amin Tootoonchian and Ananya Kumar and Andrea Vallone and Andrej Karpathy and Andrew Braunstein and Andrew Cann and Andrew Codispoti and Andrew Galu and Andrew Kondrich and Andrew Tulloch and Andrey Mishchenko and Angela Baek and Angela Jiang and Antoine Pelisse and Antonia Woodford and Anuj Gosalia and Arka Dhar and Ashley Pantuliano and Avi Nayak and Avital Oliver and Barret Zoph and Behrooz Ghorbani and Ben Leimberger and Ben Rossen and Ben Sokolowsky and Ben Wang and Benjamin Zweig and Beth Hoover and Blake Samic and Bob McGrew and Bobby Spero and Bogo Giertler and Bowen Cheng and Brad Lightcap and Brandon Walkin and Brendan Quinn and Brian Guarraci and Brian Hsu and Bright Kellogg and Brydon Eastman and Camillo Lugaresi and Carroll Wainwright and Cary Bassin and Cary Hudson and Casey Chu and Chad Nelson and Chak Li and Chan Jun Shern and Channing Conger and Charlotte Barette and Chelsea Voss and Chen Ding and Cheng Lu and Chong Zhang and Chris Beaumont and Chris Hallacy and Chris Koch and Christian Gibson and Christina Kim and Christine Choi and Christine McLeavey and Christopher Hesse and Claudia Fischer and Clemens Winter and Coley Czarnecki and Colin Jarvis and Colin Wei and Constantin Koumouzelis and Dane Sherburn and Daniel Kappler and Daniel Levin and Daniel Levy and David Carr and David Farhi and David Mely and David Robinson and David Sasaki and Denny Jin and Dev Valladares and Dimitris Tsipras and Doug Li and Duc Phong Nguyen and Duncan Findlay and Edede Oiwoh and Edmund Wong and Ehsan Asdar and Elizabeth Proehl and Elizabeth Yang and Eric Antonow and Eric Kramer and Eric Peterson and Eric Sigler and Eric Wallace and Eugene Brevdo and Evan Mays and Farzad Khorasani and Felipe Petroski Such and Filippo Raso and Francis Zhang and Fred von Lohmann and Freddie Sulit and Gabriel Goh and Gene Oden and Geoff Salmon and Giulio Starace and Greg Brockman and Hadi Salman and Haiming Bao and Haitang Hu and Hannah Wong and Haoyu Wang and Heather Schmidt and Heather Whitney and Heewoo Jun and Hendrik Kirchner and Henrique Ponde de Oliveira Pinto and Hongyu Ren and Huiwen Chang and Hyung Won Chung and Ian Kivlichan and Ian O'Connell and Ian O'Connell and Ian Osband and Ian Silber and Ian Sohl and Ibrahim Okuyucu and Ikai Lan and Ilya Kostrikov and Ilya Sutskever and Ingmar Kanitscheider and Ishaan Gulrajani and Jacob Coxon and Jacob Menick and Jakub Pachocki and James Aung and James Betker and James Crooks and James Lennon and Jamie Kiros and Jan Leike and Jane Park and Jason Kwon and Jason Phang and Jason Teplitz and Jason Wei and Jason Wolfe and Jay Chen and Jeff Harris and Jenia Varavva and Jessica Gan Lee and Jessica Shieh and Ji Lin and Jiahui Yu and Jiayi Weng and Jie Tang and Jieqi Yu and Joanne Jang and Joaquin Quinonero Candela and Joe Beutler and Joe Landers and Joel Parish and Johannes Heidecke and John Schulman and Jonathan Lachman and Jonathan McKay and Jonathan Uesato and Jonathan Ward and Jong Wook Kim and Joost Huizinga and Jordan Sitkin and Jos Kraaijeveld and Josh Gross and Josh Kaplan and Josh Snyder and Joshua Achiam and Joy Jiao and Joyce Lee and Juntang Zhuang and Justyn Harriman and Kai Fricke and Kai Hayashi and Karan Singhal and Katy Shi and Kavin Karthik and Kayla Wood and Kendra Rimbach and Kenny Hsu and Kenny Nguyen and Keren Gu-Lemberg and Kevin Button and Kevin Liu and Kiel Howe and Krithika Muthukumar and Kyle Luther and Lama Ahmad and Larry Kai and Lauren Itow and Lauren Workman and Leher Pathak and Leo Chen and Li Jing and Lia Guy and Liam Fedus and Liang Zhou and Lien Mamitsuka and Lilian Weng and Lindsay McCallum and Lindsey Held and Long Ouyang and Louis Feuvrier and Lu Zhang and Lukas Kondraciuk and Lukasz Kaiser and Luke Hewitt and Luke Metz and Lyric Doshi and Mada Aflak and Maddie Simens and Madelaine Boyd and Madeleine Thompson and Marat Dukhan and Mark Chen and Mark Gray and Mark Hudnall and Marvin Zhang and Marwan Aljubeh and Mateusz Litwin and Matthew Zeng and Max Johnson and Maya Shetty and Mayank Gupta and Meghan Shah and Mehmet Yatbaz and Meng Jia Yang and Mengchao Zhong and Mia Glaese and Mianna Chen and Michael Janner and Michael Lampe and Michael Petrov and Michael Wu and Michele Wang and Michelle Fradin and Michelle Pokrass and Miguel Castro and Miguel Oom Temudo de Castro and Mikhail Pavlov and Miles Brundage and Miles Wang and Minal Khan and Mira Murati and Mo Bavarian and Molly Lin and Murat Yesildal and Nacho Soto and Natalia Gimelshein and Natalie Cone and Natalie Staudacher and Natalie Summers and Natan LaFontaine and Neil Chowdhury and Nick Ryder and Nick Stathas and Nick Turley and Nik Tezak and Niko Felix and Nithanth Kudige and Nitish Keskar and Noah Deutsch and Noel Bundick and Nora Puckett and Ofir Nachum and Ola Okelola and Oleg Boiko and Oleg Murk and Oliver Jaffe and Olivia Watkins and Olivier Godement and Owen Campbell-Moore and Patrick Chao and Paul McMillan and Pavel Belov and Peng Su and Peter Bak and Peter Bakkum and Peter Deng and Peter Dolan and Peter Hoeschele and Peter Welinder and Phil Tillet and Philip Pronin and Philippe Tillet and Prafulla Dhariwal and Qiming Yuan and Rachel Dias and Rachel Lim and Rahul Arora and Rajan Troll and Randall Lin and Rapha Gontijo Lopes and Raul Puri and Reah Miyara and Reimar Leike and Renaud Gaubert and Reza Zamani and Ricky Wang and Rob Donnelly and Rob Honsby and Rocky Smith and Rohan Sahai and Rohit Ramchandani and Romain Huet and Rory Carmichael and Rowan Zellers and Roy Chen and Ruby Chen and Ruslan Nigmatullin and Ryan Cheu and Saachi Jain and Sam Altman and Sam Schoenholz and Sam Toizer and Samuel Miserendino and Sandhini Agarwal and Sara Culver and Scott Ethersmith and Scott Gray and Sean Grove and Sean Metzger and Shamez Hermani and Shantanu Jain and Shengjia Zhao and Sherwin Wu and Shino Jomoto and Shirong Wu and Shuaiqi and Xia and Sonia Phene and Spencer Papay and Srinivas Narayanan and Steve Coffey and Steve Lee and Stewart Hall and Suchir Balaji and Tal Broda and Tal Stramer and Tao Xu and Tarun Gogineni and Taya Christianson and Ted Sanders and Tejal Patwardhan and Thomas Cunninghman and Thomas Degry and Thomas Dimson and Thomas Raoux and Thomas Shadwell and Tianhao Zheng and Todd Underwood and Todor Markov and Toki Sherbakov and Tom Rubin and Tom Stasi and Tomer Kaftan and Tristan Heywood and Troy Peterson and Tyce Walters and Tyna Eloundou and Valerie Qi and Veit Moeller and Vinnie Monaco and Vishal Kuo and Vlad Fomenko and Wayne Chang and Weiyi Zheng and Wenda Zhou and Wesam Manassra and Will Sheu and Wojciech Zaremba and Yash Patil and Yilei Qian and Yongjik Kim and Youlong Cheng and Yu Zhang and Yuchen He and Yuchen Zhang and Yujia Jin and Yunxing Dai and Yury Malkov (2024). GPT-4o System Card
- {{cite key="futrell-etal-2019-neural" doi="10.18653/v1/N19-1004" text="Futrell et al., 2019"}} Futrell, Richard and Wilcox, Ethan and Morita, Takashi and Qian, Peng and Ballesteros, Miguel and Levy, Roger (2019). Neural language models as psycholinguistic subjects: Representations of syntactic state
- {{cite key="lau2017grammaticality" text="Lau et al., 2017"}} Lau, Jey Han and Clark, Alexander and Lappin, Shalom (2017). Grammaticality, acceptability, and probability: A probabilistic view of linguistic knowledge Cognitive science
- {{cite key="Gokaslan2019OpenWeb" text="Gokaslan et al., 2019"}} Gokaslan, Aaron and Cohen, Vanya (2019). {OpenWebText} Corpus
- {{cite key="anwyl-irvine_gorilla_2020" text="anwyl-irvine_gorilla_2020"}}  ().
