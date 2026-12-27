"""Cover art: six of the book's own simulations in one strip."""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

rng = np.random.default_rng(12)
INK, BG = "#ffd27a", "#14303c"
N = 90
near = lambda a: sum(np.roll(a, s, ax) for s in (1, -1) for ax in (0, 1))

rock = rng.random((N, N)) < 0.61
wet = np.zeros((N, N), bool); wet[0] = rock[0]
while True:
    grown = rock & (wet | np.pad(wet, 1)[2:, 1:-1] | np.pad(wet, 1)[:-2, 1:-1] | np.pad(wet, 1)[1:-1, 2:] | np.pad(wet, 1)[1:-1, :-2])
    if (grown == wet).all(): break
    wet = grown

board = np.indices((N, N)).sum(0) % 2
spins = rng.choice([-1, 1], (N, N))
for _ in range(500):
    for k in (0, 1):
        spins[(rng.random((N, N)) < np.exp(-2 * spins * near(spins) / 2.3)) & (board == k)] *= -1

pile = np.zeros((N + 1, N + 1), int); pile[N // 2, N // 2] = 16000
while (pile >= 4).any():
    t = pile // 4; pile -= 4 * t
    pile[1:] += t[:-1]; pile[:-1] += t[1:]; pile[:, 1:] += t[:, :-1]; pile[:, :-1] += t[:, 1:]

fig, ax = plt.subplots(2, 3, figsize=(9, 6), facecolor=BG)
ax = ax.ravel()
ax[0].plot(np.cumsum(rng.choice([-1, 1], (40, 300)), 1).T, color=INK, lw=0.7, alpha=0.6)
ax[1].imshow(rock.astype(int) + wet, cmap=plt.matplotlib.colors.ListedColormap([BG, "#2f5a6b", INK]))
ax[2].imshow(spins, cmap=plt.matplotlib.colors.ListedColormap(["#2f5a6b", INK]))
ax[3].imshow(pile, cmap=plt.matplotlib.colors.ListedColormap([BG, "#2f5a6b", "#c98b3c", INK]))
module = np.repeat(range(4), 14)
x = rng.normal(size=(4, 150))[module] + 1.1 * rng.normal(size=(56, 150))
c = np.corrcoef(x)
ax[4].imshow(c, cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list("", [BG, "#2f5a6b", INK]), vmin=-0.1, vmax=0.8)
angle = module * np.pi / 2 + rng.normal(0, 0.28, 56); radius = rng.uniform(0.6, 1.1, 56)
px, py = radius * np.cos(angle), radius * np.sin(angle)
for i, j in zip(*np.where(np.triu(c > 0.42, 1))): ax[5].plot(px[[i, j]], py[[i, j]], color=INK, lw=0.35, alpha=0.6)
for k in range(4):
    i, j = rng.choice(np.flatnonzero(module == k)), rng.choice(np.flatnonzero(module == (k + 1) % 4))
    ax[5].plot(px[[i, j]], py[[i, j]], color="#7fb0c2", lw=1)
ax[5].scatter(px, py, s=14, color=INK, zorder=3); ax[5].set_aspect("equal")
for a in ax: a.axis("off")
ax[0].set_box_aspect(1); fig.subplots_adjust(0, 0, 1, 1, 0.05, 0.05)
out = Path(__file__).resolve().parent.parent / "assets"; out.mkdir(exist_ok=True)
fig.savefig(out / "cover.png", dpi=170, facecolor=BG)
