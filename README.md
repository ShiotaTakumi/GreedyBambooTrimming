# Greedy Bamboo Trimming

**Akitoshi Kawamura** (Kyoto University), **Hirotaka Ono** (Nagoya University), and **Takumi Shiota**
(University of Hyogo)

In *Bamboo Garden Trimming* [GKL+17], every stalk of bamboo grows at its own constant rate, and we cut
one stalk to the ground each day. The greedy strategy *Reduce-Max* [GKL+17] always cuts the tallest
stalk. D'Emidio et al. [DDN19] conjectured that the tallest stalk then stays below twice the sum of the
growth rates. This conjecture is already known to fail in general [JKL26, JK26, Jun26]. We give twelve
more counterexamples, with 12 to 3371046 stalks, in which the tallest stalk reaches from 2.026 to 2.2045
times the sum. We also show that the approximation ratio of Reduce-Max is at least 2, improving the lower
bound 40/21 of [KOS26a]. A short Python program checks all of them exactly, in about ten minutes, most of it for
the 3371046 stalks. The conjecture does hold for at most three stalks: we stated this in [KOS26a] and proved it in [KOS26b]. The
details are in our [paper](#paper), which we will also post on arXiv.

**The paper: [paper/Backlog_of_Greedy_Bamboo_Garden_Trimming.pdf](paper/Backlog_of_Greedy_Bamboo_Garden_Trimming.pdf)**
(preprint, in English, 19 pages).

![Reduce-Max on the 12 stalks, day by day: the tallest stalk turns red and is cut, and on day 96 a stalk reaches height 2, above twice the sum of the rates](docs/img/reduce_max_12.svg)

All examples on this page that are ours, except the one with 3371046 stalks, can be played in the [simulator](https://shiotatakumi.github.io/GreedyBambooTrimming/), day by day.

| Stalks | Fast stalks (one of each rate) | Mob stalks | A stalk reaches height 2 on | 2 / sum of the rates |
|---:|---|---|---:|---:|
| [**12**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=12) | 1/2, 3/20, 27/200, 1/9 | 8 of rate 1/88 | day 96 | 39600/19543 = **2.026…** |
| [**1077**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=1077) | 2/5, 8/55, 16/231, 320/4851, 3200/53361 | 1072 of rate 1/6178 | day 7454 | 7849149/3587737 = **2.187…** |
| [**3426**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=3426) | the same five rates as above | 3421 of rate 1/20007 | day 24047 | 33891858/15448645 = **2.193…** |
| [**170250**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=170250) | the same five rates as above | 170245 of rate 1/1000000 | day 1200111 | 1016400000/462918509 = **2.195…** |
| [**150965**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=150965) | 0.4, 0.088888893, 0.083950623, 0.064870936, 0.061922258, 0.05897358 | 150959 of rate 1/1000000 | day 1179481 | 200000000/90956529 = **2.198…** |
| [**149942**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=149942) | 0.4, 0.1066666667, 0.0995561113, 0.0633538893, 0.0604743847, 0.0294996999 | 149936 of rate 1/1000000 | day 1180171 | 20000000000/9094867519 = **2.1990…** |
| [**1498748**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=1498748) | 0.4, 0.1066666667, 0.0995555556, 0.0633535355, 0.0604738451, 0.029499453 | 1498742 of rate 1/10000000 | day 11799998 | 20000000000/9094232559 = **2.1991…** |
| [**149339**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=149339) | 0.4, 0.1066666668, 0.0711111113, 0.0677267145, 0.0645026251, 0.0490237144 | 149333 of rate 1/1000000 | day 1176676 | 20000000000/9083638321 = **2.2017…** |
| [**1492784**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=1492784) | 0.4, 0.1066666678, 0.0711114119, 0.0677252407, 0.0645002699, 0.0490213089 | 1492778 of rate 1/10000000 | day 11765221 | 1250000000/567689187 = **2.2019…** |
| [**134988**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=134988) | 0.4, 0.1000000017, 0.0882354466, 0.0643194656, 0.0613910545, 0.0584771691 | 134982 of rate 1/1000000 | day 1169602 | 160000000/72592411 = **2.2040…** |
| [**1348861**](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=1348861) | 0.4, 0.1000000986, 0.0882356923, 0.0643049607, 0.061381933, 0.058460529 | 1348855 of rate 1/10000000 | day 11692182 | 625000000/283521473 = **2.2044…** |
| **3371046** | 0.4, 0.1000005313105756, 0.0882359101431008, 0.0643047740516712, 0.06138178704577, 0.0584591160373244 | 3371040 of 36 slightly different rates (listed below) | day 29233899 | 1250000000000000/567009700533167 = **2.2045…** |

*Mob stalks* are slow stalks. They all have the same rate, except in the last counterexample, where their
rates are adjusted slightly. All stalks start at height 0, and heights are measured just after the stalks
grow. When several stalks are tallest, we cut the slowest of them. The counterexamples do not depend on
this rule: if the rates are increased very slightly, stalks with different rates never tie before that
day, and the ratio stays almost the same.

<details>
<summary>The 36 rates of the mob stalks in the counterexample with 3371046 stalks</summary>

The rates are in units of 10<sup>−8</sup>. For example, 12602 mob stalks have rate 0.0000000399999928.

| Rate | Mob stalks | Rate | Mob stalks | Rate | Mob stalks |
|---|---:|---|---:|---|---:|
| 3.99999928 | 12602 | 3.99985468 | 134134 | 3.99970252 | 58955 |
| 3.99996376 | 150247 | 3.99985312 | 2023 | 3.99969872 | 313071 |
| 3.99995828 | 121982 | 3.99985056 | 158871 | 3.99969588 | 62572 |
| 3.99995808 | 18408 | 3.99982348 | 116205 | 3.99966652 | 45032 |
| 3.99995104 | 9191 | 3.99980904 | 291069 | 3.99960344 | 242 |
| 3.99991684 | 32 | 3.99980028 | 95985 | 3.99954836 | 58 |
| 3.99991660 | 28 | 3.99979556 | 99208 | 3.99954016 | 53394 |
| 3.99990168 | 122834 | 3.99979368 | 58 | 3.99953784 | 351946 |
| 3.99989576 | 126200 | 3.99977076 | 51237 | 3.99951396 | 99691 |
| 3.99989504 | 161609 | 3.99975632 | 38 | 3.99945456 | 85935 |
| 3.99987516 | 123727 | 3.99971544 | 49 | 3.99945268 | 29079 |
| 3.99986292 | 39402 | 3.99970288 | 435575 | 3.99941288 | 351 |

</details>

## Approximation ratio

The *approximation ratio* of Reduce-Max compares its largest height with that of the best schedule. It was
known to be at least 12/7 = 1.714… [GJK+24], and then at least 40/21 = 1.904… [KOS26a] (the simulator shows
this with [106 stalks](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=106)). The following 457 stalks show that it is **at least 2**.

| Fast stalks (one of each rate) | Mob stalks | Reduce-Max | Best schedule |
|---|---|---|---|
| 0.5, 0.075, 0.059375, 0.05690105, 0.04636382, 0.0448254 | 451 of rate 1/3000 | reaches height 2 on day 3456 | keeps every height at most 1 |

The best schedule cuts the fastest stalk on odd days. On days 2, 6, 10, …, it cuts the second fastest stalk,
a mob stalk, and another mob stalk in turn, and on days 4, 8, 12, …, the third, fourth, fifth, and sixth
fastest stalks in turn. The mob stalks are cut one after another. So the six fast stalks are cut every 2,
12, 16, 16, 16, and 16 days, and every mob stalk at least once in 2708 days, which keeps every height at
most 1. The [simulator](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=457) plays both side
by side.

No schedule keeps every height below 1: the stalk of rate 1/2 would have to be cut every day, and then the
others would grow forever.

## Counterexamples so far

The *ratio* is the largest height divided by the sum of the growth rates. The table lists the
counterexamples that we know of, that is, those with a ratio above 2, in the order in which they were
posted or presented. For Jung, it lists the one with the fewest stalks and the one with the largest
ratio.

| Date | Counterexample | Stalks | Ratio |
|---|---|---:|---:|
| 20 February 2026 | Jasińska, Kuszmaul, and Lee [JKL26]; see also [JK26] | 2702 | 2.076 |
| 18 August 2026 | Kawamura, Ono, and Shiota [KOS26a] | more and more | approaches 2.142… |
| 27 August 2026 | Kawamura, Ono, and Shiota [KOS26b] | [15](https://shiotatakumi.github.io/GreedyBambooTrimming/?example=15) | 2.0006… |
| 3 September 2026 | Kawamura, Ono, and Shiota [KOS26a, KOS26b], in the talks | 12 | 2.026… |
| 24 December 2026 | AlyciaBHZ [Aly26a] (a claim that we have not checked) | more and more | approaches 2.083… |
| 24 December 2026 | AlyciaBHZ [Aly26b] | 32 | 2.001… |
| 25 December 2026 | Jung [Jun26] | 10 | 2.021…, later 2.028… |
| 25 December 2026 | Jung [Jun26] | 5903 | 2.180… |
| 26 December 2026 | Wang and Boundless Research Team [WB26] | 33 | 2.015… |
| 30 December 2026 | **here** | **1077** | **2.187…** |
| 30 December 2026 | **here** | **3426** | **2.193…** |
| 30 December 2026 | RoboterAtlas Research [Rob26] | 8 | 2.038… |
| 30 December 2026 | **here** | **170250** | **2.195…** |
| 30 December 2026 | **here** | **150965** | **2.198…** |
| 30 December 2026 | **here** | **149942** | **2.1990…** |
| 30 December 2026 | **here** | **1498748** | **2.1991…** |
| 30 December 2026 | **here** | **149339** | **2.2017…** |
| 30 December 2026 | **here** | **1492784** | **2.2019…** |
| 31 December 2026 | **here** | **134988** | **2.2040…** |
| 31 December 2026 | **here** | **1348861** | **2.2044…** |
| 31 December 2026 | **here** | **3371046** | **2.2045…** |

RoboterAtlas Research [Rob26] also gives a computer-assisted proof that the ratio is always below 2 for at
most seven stalks, and that 1710/839 = 2.038… is the largest ratio for eight stalks.

## Paper

A. Kawamura, H. Ono, and T. Shiota. On the Backlog of the Greedy Strategy for Bamboo Garden Trimming.
Preprint, 31 December 2026: [PDF](paper/Backlog_of_Greedy_Bamboo_Garden_Trimming.pdf) (19 pages). It will also be
posted on arXiv.

The paper shows that the approximation ratio of Reduce-Max is at least 2 (its Theorem 2, with the 457
stalks above) and that the ratio can exceed 2.2044 (its Theorem 3, with the 1348861 stalks above). It also
contains the proof of [KOS26b] that the conjecture holds for at most three stalks. Its Table 8 lists the
counterexamples with 12, 1077, 149339, 1492784, 134988, and 1348861 stalks, and its Table 11 the one with
3371046 stalks.

## Talks

The counterexample with 12 stalks was presented at the 209th meeting of the IPSJ Special Interest Group
on Algorithms (3 September 2026) and at JCDCG³ 2026 (9 September 2026), together with a construction
whose ratio approaches 263250/122893 = 2.142…. The other eleven counterexamples were found after
the talks.

## Use of AI

The program, the simulator, the figure, and the documents of this repository were written with the help
of an AI assistant (Claude, Anthropic). The rates and the numbers of the mob stalks in the
counterexamples with 1077 or more stalks, and the 457 stalks and their schedule for the approximation
ratio, were also chosen with its help. The authors checked all of them. Takumi Shiota takes full
responsibility for the contents of this repository. For the paper, see its acknowledgements.

## Citation, licence

- To cite this repository: [CITATION.cff](CITATION.cff) (GitHub shows it under "Cite this
  repository"). Archived at Zenodo: [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25780116.svg)](https://doi.org/10.5281/zenodo.25780116)
  - All versions: <https://doi.org/10.5281/zenodo.25780116>
  - Version 0.4.1 (2026-12-31): <https://doi.org/10.5281/zenodo.25822164>
  - Version 0.4.0 (2026-12-31): <https://doi.org/10.5281/zenodo.25798863>
  - Version 0.3.0 (2026-12-30): <https://doi.org/10.5281/zenodo.25793123>
  - Version 0.2.0 (2026-12-30): <https://doi.org/10.5281/zenodo.25792882>
  - Version 0.1.3 (2026-12-30): <https://doi.org/10.5281/zenodo.25791702>
  - Version 0.1.2 (2026-12-30): <https://doi.org/10.5281/zenodo.25790887>
  - Version 0.1.1 (2026-12-30): <https://doi.org/10.5281/zenodo.25781879>
  - Version 0.1.0 (2026-12-30): <https://doi.org/10.5281/zenodo.25780117>
- Licence: MIT ([LICENSE](LICENSE)). It covers the program, the simulator, the figure, and the documents,
  but not the paper in [`paper/`](paper), for which no licence is granted.

## References

- [Aly26a] AlyciaBHZ. Greedy bamboo trimming between 75600/36293 and e, with arbitrarily many peaks above
  2.083. GitHub issue, 24 December 2026.
  <https://github.com/the-omega-institute/trureturing-research/issues/276>
- [Aly26b] AlyciaBHZ. Three distinct rates are necessary and sufficient for greedy bamboo trimming to
  exceed two, with a 32-bamboo witness. GitHub issue, 24 December 2026.
  <https://github.com/the-omega-institute/trureturing-research/issues/292>
- [DDN19] M. D'Emidio, G. Di Stefano, and A. Navarra. Bamboo garden trimming problem: priority
  schedulings. *Algorithms* 12(4):74, 2019. <https://doi.org/10.3390/a12040074>
- [GJK+24] L. Gąsieniec, T. Jurdziński, R. Klasing, C. Levcopoulos, A. Lingas, J. Min, and T. Radzik.
  Perpetual maintenance of machines with different urgency requirements. *Journal of Computer and System
  Sciences* 139:103476, 2024. <https://doi.org/10.1016/j.jcss.2023.103476>
- [GKL+17] L. Gąsieniec, R. Klasing, C. Levcopoulos, A. Lingas, J. Min, and T. Radzik. Bamboo garden
  trimming problem (perpetual maintenance of machines with different attendance urgency factors). In
  *SOFSEM 2017: Theory and Practice of Computer Science*, LNCS 10139, pages 229–240, 2017.
  <https://doi.org/10.1007/978-3-319-51963-0_18>
- [JK26] K. Jasińska and J. Kuszmaul. Greedy is not optimal for bamboo garden trimming. arXiv:2612.39661,
  December 2026. <https://arxiv.org/abs/2612.39661>
- [JKL26] K. Jasińska, J. Kuszmaul, and G. Lee. Strengths and limitations of greedy in cup games.
  arXiv:2602.18610v1, February 2026. <https://arxiv.org/abs/2602.18610v1>
- [Jun26] H. C. Jung. Backlog lower bounds for greedy bamboo garden trimming. Preprint, Zenodo, December
  2026. <https://doi.org/10.5281/zenodo.25622564>
- [KOS26a] A. Kawamura, H. Ono, and T. Shiota. On the backlog of the greedy strategy for bamboo garden
  trimming. In *28th Japan Conference on Discrete and Computational Geometry, Graphs, and Games
  (JCDCG³ 2026)*, [book of abstracts](https://drive.google.com/file/d/1Q8neiLvYUTj0X5v4TLsO9Z6KhwoS-O_j/view),
  pages 152–153, posted on 18 August 2026.
  [Slides](https://shiotatakumi.github.io/MyPage/download/260909-JCDCGGG-2026-Slide.pdf) (posted on 28
  December 2026).
- [KOS26b] A. Kawamura, H. Ono, and T. Shiota. 竹叢伐採における貪欲戦略の残叢上界 (in Japanese). IPSJ SIG
  Technical Report, 2026-AL-209(9):1–8, posted on 27 August 2026. <https://ipsj.ixsq.nii.ac.jp/records/2011278>.
  The counterexample with 12 stalks is in the
  [slides](https://shiotatakumi.github.io/MyPage/download/260903-AL-209-Slide.pdf) (posted on 28 December
  2026).
- [Rob26] RoboterAtlas Research. Recurring peaks and sharp small-garden bounds for greedy bamboo trimming.
  Preprint, GitHub, 30 December 2026.
  <https://github.com/roboteratlas-research/greedy-bamboo-trimming>
- [WB26] S. Wang and Boundless Research Team. A thirty-three-bamboo counterexample refuting backlog two
  for the Reduce-Max trimming algorithm. Preprint, Zenodo, December 2026.
  <https://doi.org/10.5281/zenodo.25653865>
