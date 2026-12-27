# From Random Walks to Brain Networks

![From Random Walks to Brain Networks: nine hands-on Python projects](assets/banner.png)

**A hands-on Python workbook for complex systems, built from my own projects.**

I studied statistical physics and complex systems, and now I work on the topology of brain networks. People often ask how one leads to the other, or how I made a certain simulation. This workbook is the long answer: nine chapters you can do yourself, from coin flips to the methods I used in my M.Sc. thesis.

Each chapter has a short explanation, a few functions to write, checks that tell you if they work, and an experiment to run and think about.

**[Download the PDF](workbook.pdf)** or start with a notebook:

| | Chapter | Run it | Level | Based on |
|---|---|---|---|---|
| 0 | [Warm-up: the drunkard's walk](notebooks/00_random_walk.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/00_random_walk.ipynb) | Beginner | [Computational-Physics](https://github.com/MohiMozaffari/Computational-Physics) |
| 1 | [An epidemic on a ring](notebooks/01_epidemic.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/01_epidemic.ipynb) | Beginner | [Disease transmission (C++)](https://github.com/MohiMozaffari/Simple_Disease_Transmission_Simulation) |
| 2 | [The voter model](notebooks/02_voter.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/02_voter.ipynb) | Beginner | [Voter-Model](https://github.com/MohiMozaffari/Voter-Model-Simulation) |
| 3 | [Percolation: when does water get through?](notebooks/03_percolation.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/03_percolation.ipynb) | Intermediate | [Percolation](https://github.com/MohiMozaffari/Percolation-Simulation) |
| 4 | [The Ising model: how a magnet forgets](notebooks/04_ising.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/04_ising.ipynb) | Intermediate | [2D Ising](https://github.com/MohiMozaffari/2D-Ising-Model-Simulation) |
| 5 | [The sandpile: small causes, any size of effect](notebooks/05_sandpile.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/05_sandpile.ipynb) | Intermediate | [Sandpile](https://github.com/MohiMozaffari/Sandpile-Simulation) |
| 6 | [When friends and friendships both change](notebooks/06_coevolution.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/06_coevolution.ipynb) | Advanced | [Coevolutionary](https://github.com/MohiMozaffari/Coevolutionary-Simulation) |
| 7 | [The shape of a brain network](notebooks/07_topology.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/07_topology.ipynb) | Advanced | [M.Sc. thesis and NeuroPHorm](https://github.com/MohiMozaffari/NeuroPHorm) |
| 8 | [Is the difference real?](notebooks/08_two_groups.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/08_two_groups.ipynb) | Advanced | [M.Sc. thesis and NeuroPHorm](https://github.com/MohiMozaffari/TDA-Brain-ASD-Thesis) |

## What you will build

- **Chapter 0:** a simulator for thousands of random walkers. Useful for diffusion, noise in measurements, simple models of prices.
- **Chapter 1:** an outbreak simulator that runs on any contact network. Useful for comparing vaccination plans, rumours, computer viruses.
- **Chapter 2:** a simulator of people who copy each other. Useful for a baseline for data on opinions, languages or fashions.
- **Chapter 3:** a flood fill that finds connected regions. Useful for porous rock, forest fires, finding objects in an image.
- **Chapter 4:** a Metropolis Monte Carlo sampler. Useful for magnets, optimisation, Bayesian statistics.
- **Chapter 5:** an avalanche simulator and a histogram for heavy-tailed data. Useful for earthquakes, city sizes, bursts of activity in the brain.
- **Chapter 6:** a network in which people and relations both change. Useful for social networks, alliances and rivalries between groups.
- **Chapter 7:** Betti curves, from scratch, for any correlation matrix. Useful for fMRI and EEG networks, gene expression, financial data.
- **Chapter 8:** a permutation test and a Holm correction you can reuse. Useful for A/B tests, clinical groups, any study that measures many things.

Chapters 5, 7 and 8 also show how to run the code on your own data.

## How to start

Click a Colab button. Nothing to install. On your own computer:

```bash
git clone https://github.com/MohiMozaffari/random-walks-to-brain-networks.git
cd random-walks-to-brain-networks
pip install -r requirements.txt
jupyter lab notebooks
```

Cells with `...` are for you. Solved versions of all chapters are in [`solutions/`](solutions). Try first, look later.

You need basic Python: loops, functions and a little NumPy. No physics or neuroscience.

## When you want more

These are other projects of mine. Read the code, then try the challenge.

| Project | Challenge |
|---|---|
| [Game of Life](https://github.com/MohiMozaffari/Game-of-Life-Simulation) | Add a little random noise. Does the grid still settle down? |
| [Catch the Fruits](https://github.com/MohiMozaffari/Catch-fruits) | A small game in ten steps, `S1.py` to `S10.py`. Add an eleventh. |
| [Oscar awards data](https://github.com/MohiMozaffari/Analyzing-Oscar-Academy-Awards-Data) | Ask one question the notebook doesn't, and answer it with one plot. |
| [Sarcasm detection](https://github.com/MohiMozaffari/Sarcasm_Detection) | Move the decision threshold. What happens to precision and recall? |
| [NeuroPHorm](https://github.com/MohiMozaffari/NeuroPHorm) | Redo chapter 7 with a real toolkit and its example data. |

## Good to know

- All brain data here are simulated. There are no real people in it.
- Code is under the MIT license, text and figures under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use it in your class, just say where it came from.
- The fonts in `build/fonts` are under the SIL Open Font License.
- Found a mistake, or an exercise that makes no sense? Please open an issue.
- The notebooks and the PDF are generated from `build/chapters`. To change a chapter, edit it there and run `python build/build.py --pdf`.

**Mohaddeseh Mozaffari** · [GitHub](https://github.com/MohiMozaffari)
