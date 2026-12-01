---
title: "The Impact of Artificial Intelligence on the Chess World"
year: "2020"
doi: "10.2196/24049"
source_format: "xml"
source_path: "levin_archive/papers/2020DeliaTheImpactOfArtificialIntelligenceOnTheChess.xml"
quality: "ok"
quality_reasons: ""
---

# The Impact of Artificial Intelligence on the Chess World

## Abstract

This paper focuses on key areas in which artificial intelligence has affected the chess world, including cheat detection methods, which are especially necessary recently, as there has been an unexpected rise in the popularity of online chess. Many major chess events that were to take place in 2020 have been canceled, but the global popularity of chess has in fact grown in recent months due to easier conversion of the game from offline to online formats compared with other games. Still, though a game of chess can be easily played online, there are some concerns about the increased chances of cheating. Artificial intelligence can address these concerns.

## Introduction

All major chess events that were to take place in the second half of 2020 have been canceled, including the 44th Chess Olympiad and the match for the title of World Chess Champion. However, a lot of major national and international chess competitions were recently played online for the first time in history. Through the course of the COVID-19 pandemic, chess has been one of the few sports that has managed to remain relevant to the public and even gain popularity [{{cite key="ref1" label="1." text="1."}}], with fans watching online chess tournaments from their homes.

Even though a game of chess can be played online in almost the same way it is played offline, there are some concerns about the increased possibilities of cheating, and many software companies are looking for a solution.

## Context: Artificial Intelligence Progress Displayed in Chess

Artificial intelligence is undergoing a revolution, but at the same time, it has caused revolutionary changes in the world. Chess has inspired artificial intelligence progress for decades [{{cite key="ref2" doi="10.1007/s13218-020-00647-w" label="2." text="2."}}]. The developments in artificial intelligence for chess have advanced beyond gaming, changing the way machines and humans coexist. The progress of artificial intelligence, highlighted by strategic games, has affected many other areas of interest, as has already been seen in recent years.

One of the most famous human versus machine events was the 1997 victory of Deep Blue, an IBM chess software, against the famous chess champion Garry Kasparov [{{cite key="ref3" label="3." text="3."}}]. However, this victory was mainly achieved by brute force, since the Deep Blue program searched millions of positions per second to play chess at a slightly higher strength (the program won the 6-game match with Garry Kasparov with a difference of only 1 point), so it was probably more impressive that Kasparov, using human intuition, could still be almost as strong as a computer searching millions of positions per second. In the following years, computing power advanced to the point where even the best chess players had no chance of defeating a modern chess engine, as has been previously stated [{{cite key="ref4" label="4." text="4."}}].

Significant progress in artificial intelligence–related fields was made only 20 years later when AlphaZero won a chess match in 2017 against Stockfish, one of the most powerful chess engines ever created, after a self-learning process of only 4 hours.

The AlphaZero algorithm did not try to use the brute force of computing power to identify as many moves as possible on the chessboard. Instead, using reinforcement learning, humans’ learning process was mimicked by studying an impressive number of chess games [{{cite key="ref5" doi="10.1126/science.aar6404" pmid="30523106" label="5." text="5."}}]. Such interaction with the environment is how people learn. Reinforcement learning, whereby an agent tries to maximize the reward in a “complex, uncertain environment” [{{cite key="ref6" label="6." text="6."}}], is just a computational approach to interactive learning. The creators of AlphaZero claimed that the algorithm can learn to optimize decisions in any scenario without changes or guidance [{{cite key="ref7" label="7." text="7."}}], and this was truly a breakthrough.

Furthermore, an algorithm that is even beyond AlphaZero was released just a year ago. On November 19, 2019, DeepMind launched the latest algorithm based on reinforcement learning, MuZero. The MuZero algorithm learned to play chess better than AlphaZero without even initially being told the rules of the game. The MuZero learning algorithm has a maximum of 1 million chess games saved in the buffer, with 3000 games played in parallel, as has been stated by Schrittwieser et al [{{cite key="ref8" doi="10.1038/s41586-020-03051-4" pmid="33361790" label="8." text="8."}}]. This was possible because DeepMind had access to Google’s vast cloud infrastructure and used thousands of tensor processing unit chips specifically designed for neural network calculations.

There is no way to calculate every possible move on the chessboard up to the end of the game due to the number of possible positions in chess. The first tablebases that tried to solve at least the 5- to 6-piece chess endgames were developed by Ken Thompson [{{cite key="ref9" doi="10.3233/icg-1986-9302" label="9." text="9."}}]. The large amount of storage required to do this makes it impossible to realize this idea for all possible chess positions even to this day.

Thus, the AlphaZero program’s learning of the game of chess in 4 hours with only the rules of the game was remarkable. Still, in the real world, these rules are rarely known. Therefore, the new MuZero algorithm, which manages to play chess on the same level as AlphaZero without receiving these rules, is even more spectacular. Later, even open-source engines such as Leela Chess Zero managed to reach the MuZero level and even surpass it. This was possible using computer power and improvements to the source code provided by a large number of volunteers around the world [{{cite key="ref10" label="10." text="10."}}].

## Artificial Intelligence Used for Cheat Detection in Chess Tournaments

It was thought for a long time that people would use artificial intelligence to learn how to play chess better, but now it is successfully used to detect if some contestants play better than they should, considering their game history. Still, these cheat detection mechanisms come with several controversial issues of their own.

As mentioned in the Anti-Cheating Guidelines published by the International Chess Federation (FIDE) in 2014, in most cases, a handheld metal detector is enough to ensure that electronic devices are not being carried into the playing venue, providing cheating protection for onboard games. However, for online chess games, cheat detection has proven to be much more difficult. Almost 4000 players coming from 55 European federations registered for the European Online Chess Championship that took place in May 2020, which was a record number of participants in an official international chess championship. A total of 5 out of 6 players at the top of the B group (rating of 1400-1700) of the European Online Championship were disqualified. In total, more than 80 participants have been disqualified in all categories, which is approximately 2% of the players, the majority being from the beginners or youth categories. Numerous disqualifications at the first-ever European Online Chess Championship highlighted the greatest challenge faced by online chess: cheating [{{cite key="ref11" label="11." text="11."}}].

Recently, various software companies, including DeepMind, which developed MuZero, have been working hard to improve existing cheat detection software or even to develop completely new software that will be able to estimate with almost 100% accuracy whether a player is cheating. For example, on Chess.com, a cheat detection system uses millions of chess games stored in its database to create a statistical model that assesses the low probability that a human player will match the top choices of an engine or even surpass the games of some of the greatest chess players in history. All reports of possible cheating are then carefully analyzed by a team of experts. The results are published every month in the website’s “Month in Review.”

Most of the games played during this period have been rapid chess, and chess games played with a longer time per player will be an even bigger problem, as there will be more time for possible forbidden electronic assistance. FIDE has already approved a complex cheat detection technology and an artificial intelligence behavior-tracking module for the FIDE Online Arena games. These online competitions were previously considered separate from the onboard ones, but in the recent pandemic context, the distinction between offline and online has been diminished, with many official competitions being played online for the first time in history.

## Cheat Detection Issues

There are some sensitive issues that should be considered regarding online playing and fraud detection. First, there is a possibility of a noncheating player being classified as a cheater. This would clearly cause serious problems in the career of such a chess player. It is difficult to make this type of analysis for a chess player in their first game ever recorded, but after playing several games in an official online tournament, these programs can easily identify the unlikely differences between normal plays and the plays in which chess engines are used.

Trying to use chess engines every time to play perfectly is not plausible either; this is also easy to detect, as the player would rank first, and in this case, the play can be evaluated by a human expert. Consequently, for those whose playing fluctuates because they sometimes rely on their own decisions and sometimes use chess engines, the new type of cheat detection software based on artificial intelligence detects this very well, with much higher speed and accuracy than a human referee. All suspected cases of fraud are then checked individually by a team of experts in the field before being made public.

The software uses a particular kind of algorithm to detect an unlikely chess move from a specific player. To catch an alleged cheater, the software assesses a set of chess positions played by a certain player (preferably at least a few hundred but the analysis can also work with just a few games) and translates them into a personal performance rating. This helps determine a nonplausible move by using a machine learning algorithm based on clustering, and the result is a list of flags indicating cheating. Of course, when there is a higher number of chess games played by a specific player in the training set, the program will have higher accuracy.

Cheat detection algorithms must be applied carefully to top players because whenever one of them makes a novel move, it could trigger the fraud signal. Still, we can assume that the best players in the world would not risk their reputation over a tournament. It is thought that practicing chess develops certain intrinsic qualities related to fairness, which is probably why most performance chess players never cheat. However, the growing popularity of online chess, especially in recent months, has led to an increase in the number of people completely outside of the chess world trying to win major online tournaments, and some of these people have tried to use chess engines to play better than they normally would at the chessboard.

## Conclusions

What is important for progress in the field of artificial intelligence is that we can measure any breakthrough in machine learning algorithms, for example, through the chess engines that are using them. In other words, it could be argued that chess is a battleground of artificial intelligence, as it is the perfect way to test the battle between human intuition and massive computing power. Due to the complex but well-defined nature of strategic games in general, they have proven to be a perfect environment for testing any progress in artificial intelligence.

Competing against other online players is a bigger part of chess competitions today than ever before, so is not surprising that online fair play is taken more seriously both by chess players who see cheating as a huge impediment to their entire game experience and by companies who create cheat detection software.

Cheat detection software has already been used for important games onboard, even before the COVID-19 pandemic, but this period of forced digitalization has meant that the implementation of cheat detection software has been done on a large scale, even for entertainment games.

We have reached a fundamental question about the entertainment value of chess: What do people really want to see—chess games played between chess players who are sometimes wrong (this being probably the most interesting and educational part to watch) or games played by chess engines, which are beautiful but painfully perfect? Moreover, how do we evaluate the entertainment value or the educational power of a chess game? It is important to analyze what beauty really is in chess. Algorithms for beauty detection in chess diagrams are currently being developed, but this is a topic that needs to be addressed in a future paper.

## Abbreviations

FIDEInternational Chess Federation

## Footnotes

Conflicts of Interest: None declared.

## References

https://www.nytimes.com/2020/05/08/sports/coronavirus-chess-online-tournament.html2.Risi S, Preuss M. From Chess and Atari to StarCraft and Beyond: How Game AI is Driving the World of AI. Künstl Intell. 2020 Feb 18;34(1):7–17. doi: 10.1007/s13218-020-00647-w.3.Hsu FH. Behind Deep Blue: Building the Computer that Defeated the World Chess Champion. Princeton, NJ: Princeton University Press; 2002.4.Müller K, Schaeffer J. Man vs. Machine: Challenging Human Supremacy at Chess. Milford, CT: Russell Enterprises; 2018.5.Silver D, Hubert T, Schrittwieser J, Antonoglou I, Lai M, Guez A, Lanctot M, Sifre L, Kumaran D, Graepel T, Lillicrap T, Simonyan K, Hassabis D. A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play. Science. 2018 Dec 06;362(6419):1140–1144. doi: 10.1126/science.aar6404.6.Sutton RS, Barto AG. Reinforcement Learning: An Introduction. Cambridge, MA: MIT Press; 1998.7.Sadler M, Regan N. Game Changer: AlphaZero's Groundbreaking Chess Strategies and the Promise of AI. Alkmaar, Netherlands: New In Chess; 2019.8.https://arxiv.org/abs/1911.082659.Thompson K. Retrograde Analysis of Certain Endgames. ICGA J. 1986 Sep 01;9(3):131–139. doi: 10.3233/icg-1986-9302.10.https://www.newyorker.com/science/elements/how-the-artificial-intelligence-program-alphazero-mastered-its-games11.https://www.chesstech.org/2020/can-online-chess-overcome-cheating/

## Bibliography

- {{cite key="ref1" label="1." text="1."}}  (2020). Waldstein D. Chess thrives online despite pandemic. The New York Times. 2020. May 08, [2020-09-23]. https://www.nytimes.com/2020/05/08/sports/coronavirus-chess-online-tournament.html.
- {{cite key="ref2" doi="10.1007/s13218-020-00647-w" label="2." text="2."}}  (2020). Risi S, Preuss M. From Chess and Atari to StarCraft and Beyond: How Game AI is Driving the World of AI. Künstl Intell. 2020 Feb 18;34(1):7–17. doi: 10.1007/s13218-020-00647-w.
- {{cite key="ref3" label="3." text="3."}}  (2002). Hsu FH. Behind Deep Blue: Building the Computer that Defeated the World Chess Champion. Princeton, NJ: Princeton University Press; 2002.
- {{cite key="ref4" label="4." text="4."}}  (2018). Müller K, Schaeffer J. Man vs. Machine: Challenging Human Supremacy at Chess. Milford, CT: Russell Enterprises; 2018.
- {{cite key="ref5" doi="10.1126/science.aar6404" pmid="30523106" label="5." text="5."}}  (2018). Silver D, Hubert T, Schrittwieser J, Antonoglou I, Lai M, Guez A, Lanctot M, Sifre L, Kumaran D, Graepel T, Lillicrap T, Simonyan K, Hassabis D. A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play.
- {{cite key="ref6" label="6." text="6."}}  (1998). Sutton RS, Barto AG. Reinforcement Learning: An Introduction. Cambridge, MA: MIT Press; 1998.
- {{cite key="ref7" label="7." text="7."}}  (2019). Sadler M, Regan N. Game Changer: AlphaZero's Groundbreaking Chess Strategies and the Promise of AI. Alkmaar, Netherlands: New In Chess; 2019.
- {{cite key="ref8" doi="10.1038/s41586-020-03051-4" pmid="33361790" label="8." text="8."}}  (2020). Schrittwieser J, Antonoglou I, Hubert T, Simonyan K, Sifre L, Schmitt S, Guez A, Lockhart E. Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model. arXiv. [2020-11-30]. https://arxiv.org/abs/1911.08265.
- {{cite key="ref9" doi="10.3233/icg-1986-9302" label="9." text="9."}}  (1986). Thompson K. Retrograde Analysis of Certain Endgames. ICGA J. 1986 Sep 01;9(3):131–139. doi: 10.3233/icg-1986-9302.
- {{cite key="ref10" label="10." text="10."}}  (2018). Somers J. How the Artificial-Intelligence Program AlphaZero Mastered Its Games. The New Yorker. 2018. Dec 28, [2020-11-25]. https://www.newyorker.com/science/elements/how-the-artificial-intelligence-program-alphazero-mastered-its-games.
- {{cite key="ref11" label="11." text="11."}}  (2020). Schormann C. Can online chess overcome cheating? ChessTech. 2020. May 24, [2020-12-07]. https://www.chesstech.org/2020/can-online-chess-overcome-cheating/
