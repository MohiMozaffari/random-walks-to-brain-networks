# From Random Walks to Brain Networks

A Python workbook for complex systems, built from my own projects.

![Six simulations from the book](assets/cover.png)

I studied statistical physics and complex systems, and now I work on the topology of brain networks. People often ask how one leads to the other, or how I made a certain simulation. This workbook is the long answer: nine chapters you can do yourself, from coin flips to the methods I used in my M.Sc. thesis.

Each chapter has a short explanation, a few functions to write, checks that tell you if they work, and an experiment to run and think about.

**[Download the PDF](workbook.pdf)** or start with a notebook:

| | Chapter | Ideas | Level | Based on | |
|---|---|---|---|---|---|
| 0 | [Warm-up: the drunkard's walk](notebooks/00_random_walk.ipynb) | randomness, averages, scaling | Beginner | [Computational-Physics](https://github.com/MohiMozaffari/Computational-Physics) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/00_random_walk.ipynb) |
| 1 | [An epidemic on a ring](notebooks/01_epidemic.ipynb) | infection chains, shortcuts, small worlds | Beginner | [Simple_Disease_Transmission_Simulation (C++)](https://github.com/MohiMozaffari/Simple_Disease_Transmission_Simulation) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/01_epidemic.ipynb) |
| 2 | [The voter model](notebooks/02_voter.ipynb) | consensus, conservation on average | Beginner | [Voter-Model-Simulation](https://github.com/MohiMozaffari/Voter-Model-Simulation) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/02_voter.ipynb) |
| 3 | [Percolation: when does water get through?](notebooks/03_percolation.ipynb) | connected clusters, thresholds, finite size | Intermediate | [Percolation-Simulation](https://github.com/MohiMozaffari/Percolation-Simulation) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/03_percolation.ipynb) |
| 4 | [The Ising model: how a magnet forgets](notebooks/04_ising.ipynb) | energy, temperature, phase transitions | Intermediate | [2D-Ising-Model-Simulation](https://github.com/MohiMozaffari/2D-Ising-Model-Simulation) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/04_ising.ipynb) |
| 5 | [The sandpile: small causes, any size of effect](notebooks/05_sandpile.ipynb) | avalanches, self-organised criticality, heavy tails | Intermediate | [Sandpile-Simulation](https://github.com/MohiMozaffari/Sandpile-Simulation) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/05_sandpile.ipynb) |
| 6 | [When friends and friendships both change](notebooks/06_coevolution.ipynb) | networks, coevolution, symmetry | Advanced | [Coevolutionary-Simulation](https://github.com/MohiMozaffari/Coevolutionary-Simulation) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/06_coevolution.ipynb) |
| 7 | [The shape of a brain network](notebooks/07_topology.ipynb) | persistent homology, Betti curves | Advanced | [M.Sc. thesis and NeuroPHorm](https://github.com/MohiMozaffari/NeuroPHorm) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/07_topology.ipynb) |
| 8 | [Is the difference real?](notebooks/08_two_groups.ipynb) | permutation tests, multiple comparisons | Advanced | [M.Sc. thesis and NeuroPHorm](https://github.com/MohiMozaffari/TDA-Brain-ASD-Thesis) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MohiMozaffari/random-walks-to-brain-networks/blob/main/notebooks/08_two_groups.ipynb) |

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
- Found a mistake, or an exercise that makes no sense? Please open an issue.
- The notebooks and the PDF are generated from `build/chapters`. To change a chapter, edit it there and run `python build/build.py --pdf`.

**Mohaddeseh Mozaffari** · [GitHub](https://github.com/MohiMozaffari)
