"""Generate the figures for docs/research/primer-cells-to-fields.md.

Every figure here is either a schematic or a simulation with made-up parameters. None reproduces a
figure or data from a published paper. Run from anywhere:

    python docs/assets/research/primer/make_figures.py

Requires numpy, matplotlib and pillow (for the GIF).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import animation  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle  # noqa: E402

OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(1)

plt.rcParams.update({
    "font.size": 11,
    "svg.fonttype": "path",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

BLUE = "#3b6fb6"
RED = "#c8443c"
YELLOW = "#e3b23c"
GREY = "#8a8a8a"
GREEN = "#4a9a5b"
PURPLE = "#7b5ea7"
ORANGE = "#e07b39"
TEAL = "#2a9d8f"
INK = "#222222"


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def blank_axes(ax):
    ax.set_axis_off()
    ax.set_aspect("equal")


# ---------------------------------------------------------------------------------------------
# Part 1
# ---------------------------------------------------------------------------------------------

def french_flag():
    x = np.linspace(0, 1, 400)
    c = np.exp(-x / 0.3)
    t1, t2 = np.exp(-(1 / 3) / 0.3), np.exp(-(2 / 3) / 0.3)

    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(8, 4.6), height_ratios=[3, 1], sharex=True)
    ax.plot(x, c, color=INK, lw=2)
    for t, lab in [(t1, "threshold 1"), (t2, "threshold 2")]:
        ax.axhline(t, color=GREY, ls="--", lw=1)
        ax.text(1.0, t + 0.02, lab, ha="right", va="bottom", color=GREY, fontsize=9)
    ax.axvspan(0, 1 / 3, color=BLUE, alpha=0.15)
    ax.axvspan(2 / 3, 1, color=RED, alpha=0.15)
    ax.text(1 / 6, 0.92, "above threshold 1:\nfate A", ha="center", va="top", fontsize=9)
    ax.text(0.5, 0.92, "between thresholds:\nfate B", ha="center", va="top", fontsize=9)
    ax.text(5 / 6, 0.92, "below threshold 2:\nfate C", ha="center", va="top", fontsize=9)
    ax.set_ylabel("morphogen\nconcentration")
    ax.set_ylim(0, 1.05)
    ax.annotate("source", xy=(0, 1.0), xytext=(0.06, 0.55), fontsize=9,
                arrowprops=dict(arrowstyle="->", color=INK))

    n = 24
    for i in range(n):
        cx = (i + 0.5) / n
        colour = BLUE if cx < 1 / 3 else ("white" if cx < 2 / 3 else RED)
        ax2.plot(cx, 0.5, "o", ms=13, mfc=colour, mec=INK, mew=1)
    ax2.set_ylim(0, 1)
    ax2.set_yticks([])
    ax2.spines["left"].set_visible(False)
    ax2.set_xlabel("distance from the source (a line of cells)")
    ax2.set_xticks([])
    ax.set_title("Positional information: one gradient, two thresholds, three fates (schematic)", fontsize=11)
    save(fig, "french-flag.svg")


def turing_gif():
    """Activator-inhibitor (FitzHugh-Nagumo type) reaction-diffusion, from a nearly uniform start."""
    a, b, tau, k = 2.8e-4, 5e-3, 0.1, -0.005
    size = 100
    dx = 2.0 / size
    dt = 0.001
    steps = 15000
    u0 = np.cbrt(k)  # the uniform steady state: u = v and u^3 = k
    U = u0 + 0.05 * RNG.standard_normal((size, size))
    V = u0 + 0.05 * RNG.standard_normal((size, size))

    def lap(Z):
        return (Z[:-2, 1:-1] + Z[1:-1, :-2] - 4 * Z[1:-1, 1:-1] + Z[1:-1, 2:] + Z[2:, 1:-1]) / dx ** 2

    frames = [U.copy()]
    for i in range(steps):
        dU, dV = lap(U), lap(V)
        Uc, Vc = U[1:-1, 1:-1], V[1:-1, 1:-1]
        U[1:-1, 1:-1], V[1:-1, 1:-1] = (Uc + dt * (a * dU + Uc - Uc ** 3 - Vc + k),
                                        Vc + dt * (b * dV + Uc - Vc) / tau)
        for Z in (U, V):  # no-flux boundaries
            Z[0, :], Z[-1, :], Z[:, 0], Z[:, -1] = Z[1, :], Z[-2, :], Z[:, 1], Z[:, -2]
        if (i + 1) % 500 == 0:
            frames.append(U.copy())

    fig, ax = plt.subplots(figsize=(3.6, 3.9))
    ax.set_axis_off()
    im = ax.imshow(frames[0], cmap="magma", vmin=-1, vmax=1, interpolation="bilinear")
    title = ax.set_title("", fontsize=9)

    def draw(j):
        f = frames[min(j, len(frames) - 1)]
        im.set_data(f)
        title.set_text(f"activator concentration (simulated)\nstep {min(j, len(frames) - 1) * 500}")
        return im, title

    hold = 8  # pause on the final pattern before looping
    anim = animation.FuncAnimation(fig, draw, frames=len(frames) + hold, interval=120)
    anim.save(OUT / "turing-pattern.gif", writer=animation.PillowWriter(fps=5), dpi=60)
    plt.close(fig)
    print("wrote turing-pattern.gif; final spread", float(frames[-1].std()))


def germ_layers():
    fig, ax = plt.subplots(figsize=(9, 3.6))
    blank_axes(ax)
    layers = [("Ectoderm (outer)", BLUE, "Skin (epidermis), the whole nervous system,\nand the neural crest"),
              ("Mesoderm (middle)", RED, "Muscle, bone, heart, blood, kidneys,\nand the notochord"),
              ("Endoderm (inner)", YELLOW, "Lining of the gut and lungs, and the\nglands that come from them (liver, pancreas)")]
    for i, (name, col, derivs) in enumerate(layers):
        y = 2 - i * 1.0
        ax.add_patch(FancyBboxPatch((0, y), 4, 0.8, boxstyle="round,pad=0.02,rounding_size=0.3",
                                    fc=col, ec=INK, alpha=0.85))
        ax.text(2, y + 0.4, name, ha="center", va="center", color="white", fontsize=11, weight="bold")
        ax.annotate("", xy=(5.0, y + 0.4), xytext=(4.15, y + 0.4), arrowprops=dict(arrowstyle="->", color=INK))
        ax.text(5.15, y + 0.4, derivs, va="center", fontsize=10)
    ax.text(2, 3.05, "Embryonic disc after gastrulation,\nabout 3 weeks after fertilization", ha="center", fontsize=10)
    ax.text(7.5, 3.05, "What each layer becomes", ha="center", fontsize=10)
    ax.set_xlim(-0.2, 10.5)
    ax.set_ylim(-0.2, 3.5)
    ax.set_title("The three germ layers (schematic)", fontsize=11)
    save(fig, "germ-layers.svg")


def neural_induction():
    fig, ax = plt.subplots(figsize=(10, 4.2))
    blank_axes(ax)
    n = 16
    for i in range(n):
        neural = 5 <= i <= 10
        ax.add_patch(Rectangle((i, 0), 0.95, 0.9, fc=PURPLE if neural else BLUE, ec=INK, alpha=0.85))
    ax.text(8, 1.65, "BMP signalling is present across the whole ectoderm", ha="center", fontsize=10)
    for i in range(n):
        for dxp in (0.25, 0.7):
            blocked = 5 <= i <= 10
            ax.plot(i + dxp, 1.15, "o", ms=4, color=GREY if blocked else INK, alpha=0.35 if blocked else 1)
    ax.text(2.5, -0.45, "BMP received:\nbecomes epidermis (skin)", ha="center", va="top", fontsize=9.5)
    ax.text(13.5, -0.45, "BMP received:\nbecomes epidermis (skin)", ha="center", va="top", fontsize=9.5)
    ax.add_patch(Ellipse((8, -1.95), 6.4, 1.0, fc=RED, ec=INK, alpha=0.8))
    ax.text(8, -1.95, "dorsal mesoderm (the organizer)", ha="center", va="center", color="white", fontsize=9.5)
    for xx in (6.3, 8, 9.7):
        ax.annotate("", xy=(xx, -0.05), xytext=(xx, -1.4), arrowprops=dict(arrowstyle="->", color=RED, lw=1.8))
    ax.text(8, -0.75, "BMP blocked by noggin, chordin, follistatin:\nbecomes neural plate", ha="center",
            va="center", fontsize=9.5, bbox=dict(fc="white", ec="none", alpha=0.9))
    ax.set_xlim(-0.3, 16.3)
    ax.set_ylim(-2.5, 2.0)
    ax.set_title("Neural induction in the 'default model' (schematic; frog. Other signals also matter in mammals)",
                 fontsize=11)
    save(fig, "neural-induction.svg")


def neurulation():
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.8))
    titles = ["1. Neural plate", "2. Neural folds rise", "3. Folds meet", "4. Tube closes, crest leaves"]
    radii = [None, 1.1, 0.55, 1 / np.pi]
    for ax, title, R in zip(axes, titles, radii):
        blank_axes(ax)
        ax.set_title(title, fontsize=10.5)
        ax.add_patch(Circle((0, -0.55), 0.22, fc=GREY, ec=INK))
        if R is None:
            xs, ys = np.linspace(-1, 1, 50), np.zeros(50)
        else:
            th = min(1.0 / R, np.pi)
            t = np.linspace(-th, th, 200)
            xs, ys = R * np.sin(t), R - R * np.cos(t)
        if title.startswith("4"):
            ax.plot(xs, ys, color=PURPLE, lw=9, solid_capstyle="round")
            ytop = 2 * R + 0.45
            ax.plot([-2.2, 2.2], [ytop, ytop], color=BLUE, lw=5, solid_capstyle="round")
            for s in (-1, 1):
                ax.plot(s * 0.55, ytop - 0.22, "o", color=GREEN, ms=9)
                ax.annotate("", xy=(s * 1.6, ytop - 0.75), xytext=(s * 0.7, ytop - 0.3),
                            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6))
        else:
            ax.plot(xs, ys, color=PURPLE, lw=9, solid_capstyle="round")
            xe, ye = xs[-1], ys[-1]
            for s in (-1, 1):
                ax.plot([s * xe, s * 2.2], [ye, ye], color=BLUE, lw=5, solid_capstyle="round")
                ax.plot(s * xe, ye + 0.02, "o", color=GREEN, ms=9)
        ax.set_xlim(-2.3, 2.3)
        ax.set_ylim(-0.9, 1.6)
    handles = [plt.Line2D([], [], color=PURPLE, lw=6, label="neural plate / tube"),
               plt.Line2D([], [], color=BLUE, lw=4, label="surface ectoderm (future skin)"),
               plt.Line2D([], [], color=GREEN, marker="o", lw=0, ms=8, label="neural crest"),
               plt.Line2D([], [], color=GREY, marker="o", lw=0, ms=10, label="notochord")]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=9.5)
    fig.suptitle("Neurulation, in cross-section (schematic)", fontsize=11)
    fig.subplots_adjust(bottom=0.15)
    save(fig, "neurulation.svg")


def neural_tube_patterning():
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.8), width_ratios=[1, 2.1])
    blank_axes(a)
    blank_axes(b)

    # (a) cross-section
    bands = [("roof plate", "#bdbdbd"), ("sensory relay neurons", "#9fd3c7"),
             ("interneurons", "#cdb8e6"), ("motor neurons", "#f2b88a"), ("floor plate", "#bdbdbd")]
    heights = [0.35, 1.0, 1.0, 1.0, 0.35]
    y = 3.7
    for (name, col), h in zip(bands, heights):
        y -= h
        a.add_patch(Rectangle((0, y), 1.6, h, fc=col, ec="white"))
        a.text(1.75, y + h / 2, name, va="center", fontsize=9)
    a.add_patch(Ellipse((0.8, 1.85), 0.18, 2.6, fc="white", ec="none"))
    a.add_patch(Circle((0.8, -0.45), 0.25, fc=GREY, ec=INK))
    a.text(1.15, -0.45, "notochord", va="center", fontsize=9)
    grad = np.linspace(0, 1, 100).reshape(-1, 1)
    a.imshow(grad, extent=(-0.9, -0.6, 0, 3.7), origin="upper", cmap="Oranges", aspect="auto")
    a.imshow(grad, extent=(-0.45, -0.15, 0, 3.7), origin="lower", cmap="GnBu", aspect="auto")
    a.text(-0.75, -0.15, "Shh", ha="center", va="top", fontsize=9, rotation=90)
    a.text(-0.3, 3.85, "BMP\nWnt", ha="center", va="bottom", fontsize=9)
    a.set_xlim(-1.1, 4.2)
    a.set_ylim(-0.9, 4.5)
    a.set_title("(a) Cross-section: two opposing gradients\nmake stripes of neuron types", fontsize=10)

    # (b) side view
    b.add_patch(Ellipse((1.0, 1.0), 2.0, 1.7, fc="#cdb8e6", ec=INK))
    b.add_patch(Ellipse((2.75, 1.0), 1.3, 1.3, fc="#cdb8e6", ec=INK))
    x0, x1 = 3.4, 7.4
    b.add_patch(FancyBboxPatch((x0, 0.45), x1 - x0, 1.1, boxstyle="round,pad=0,rounding_size=0.2",
                               fc="#cdb8e6", ec=INK))
    seg = (x1 - x0) / 8
    for i in range(8):
        if i:
            b.plot([x0 + i * seg] * 2, [0.45, 1.55], color=INK, lw=0.8)
        b.text(x0 + (i + 0.5) * seg, 1.0, f"r{i + 1}", ha="center", va="center", fontsize=8.5)
    b.add_patch(Rectangle((x1, 0.72), 3.3, 0.56, fc="#cdb8e6", ec=INK))
    for xx, lab in [(1.0, "forebrain"), (2.75, "midbrain"), ((x0 + x1) / 2, "hindbrain (rhombomeres r1-r8)"),
                    (x1 + 1.65, "spinal cord")]:
        b.text(xx, -0.05, lab, ha="center", va="top", fontsize=9)

    def bracket(r_from, r_to, text, level):
        xa, xb = x0 + (r_from - 1) * seg + 0.05, x0 + r_to * seg - 0.05
        yb = 1.7 + level * 0.55
        b.plot([xa, xa, xb, xb], [yb - 0.08, yb, yb, yb - 0.08], color=INK, lw=1)
        b.text((xa + xb) / 2, yb + 0.06, text, ha="center", va="bottom", fontsize=8.5)

    bracket(2, 3, "V: jaw", 0)
    bracket(4, 4, "VII: face, lips", 1)
    bracket(7, 8, "XII: tongue;\nbreathing rhythm", 0)
    yb = -0.6
    xa, xb = x0 + seg + 0.05, x1 + 3.3
    b.plot([xa, xa, xb, xb], [yb + 0.08, yb, yb, yb + 0.08], color=INK, lw=1)
    b.text((xa + xb) / 2, yb - 0.06, "Hox genes give each segment an identity", ha="center", va="top", fontsize=9)
    b.set_xlim(-0.2, 11)
    b.set_ylim(-1.2, 3.2)
    b.set_title("(b) Side view: brain vesicles, and the hindbrain's segments with the motor\n"
                "neurons for feeding (approximate positions)", fontsize=10)
    fig.suptitle("Patterning the neural tube (schematic)", fontsize=11)
    save(fig, "neural-tube-patterning.svg")


# ---------------------------------------------------------------------------------------------
# Part 3
# ---------------------------------------------------------------------------------------------

def landscape_pitchfork():
    x = np.linspace(-1.9, 1.9, 400)
    fig, axes = plt.subplots(1, 4, figsize=(14, 3.4), width_ratios=[1, 1, 1, 1.3])
    labels = [(-1.0, "light push: one valley\n(ruler stays straight)"),
              (0.0, "near the critical push:\nthe valley flattens"),
              (1.0, "hard push: two valleys\n(bent left or bent right)")]
    for ax, (r, lab) in zip(axes[:3], labels):
        V = x ** 4 / 4 - r * x ** 2 / 2
        ax.plot(x, V, color=INK, lw=2)
        mins = [0.0] if r <= 0 else [-np.sqrt(r), np.sqrt(r)]
        for m in mins:
            ax.plot(m, m ** 4 / 4 - r * m ** 2 / 2 + 0.12, "o", ms=11, color=RED)
        ax.set_title(lab, fontsize=9.5)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_ylim(-0.6, 2.3)
        ax.set_xlabel("state (how far the ruler bends)")
    axes[0].set_ylabel("potential (the landscape)")
    ax = axes[3]
    r = np.linspace(-1.5, 1.5, 300)
    ax.plot(r[r <= 0], 0 * r[r <= 0], color=INK, lw=2.2, label="stable (an attractor)")
    ax.plot(r[r >= 0], 0 * r[r >= 0], color=INK, lw=1.6, ls="--", label="unstable")
    rp = r[r >= 0]
    ax.plot(rp, np.sqrt(rp), color=INK, lw=2.2)
    ax.plot(rp, -np.sqrt(rp), color=INK, lw=2.2)
    ax.set_xlabel("control parameter (how hard you push)")
    ax.set_ylabel("resting states")
    ax.axvline(0, color=GREY, lw=0.8, ls=":")
    ax.text(0.05, -1.15, "bifurcation", color=GREY, fontsize=9)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.set_title("Bifurcation diagram", fontsize=9.5)
    fig.suptitle("A pitchfork bifurcation, as in a ruler pushed from both ends (schematic; "
                 r"$V(x) = x^4/4 - r\,x^2/2$)", fontsize=11)
    fig.subplots_adjust(top=0.78, wspace=0.3)
    save(fig, "pitchfork.svg")


def hkb():
    phi = np.linspace(-np.pi / 2, 3 * np.pi / 2, 500)
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.4), width_ratios=[1, 1.25])
    ratios = [1.0, 0.5, 0.25, 0.1]
    for i, ba in enumerate(ratios):
        V = -np.cos(phi) - ba * np.cos(2 * phi)
        off = -i * 1.6
        V = V - V.min() + off
        a.plot(phi, V, color=INK, lw=1.8)
        a.text(-np.pi / 2 - 0.1, V[0], f"b/a = {ba}", ha="right", va="center", fontsize=9)
        for p in (0, np.pi):
            stable = p == 0 or ba > 0.25
            vv = np.interp(p, phi, V)
            if stable:
                a.plot(p, vv + 0.18, "o", ms=9, color=RED if p else BLUE)
    a.set_xticks([0, np.pi])
    a.set_xticklabels(["0\nin-phase", "π\nanti-phase"])
    a.set_yticks([])
    a.spines["left"].set_visible(False)
    a.set_xlim(-np.pi / 2 - 1.3, 3 * np.pi / 2)
    a.set_title("(a) The HKB landscape as movement frequency rises\n(b/a falls): the anti-phase valley disappears",
                fontsize=10)
    a.set_xlabel("relative phase φ")

    dt, T, Q = 0.01, 160.0, 0.12
    n = int(T / dt)
    ba_t = np.linspace(1.0, 0.05, n)
    p = np.empty(n)
    p[0] = np.pi
    noise = RNG.standard_normal(n) * np.sqrt(Q * dt)
    for i in range(1, n):
        x = p[i - 1]
        p[i] = x + dt * (-np.sin(x) - 2 * ba_t[i] * np.sin(2 * x)) + noise[i]
    t = np.arange(n) * dt
    b.plot(t, p, color=INK, lw=0.7)
    crit = t[np.argmin(np.abs(ba_t - 0.25))]
    b.axvline(crit, color=GREY, ls="--", lw=1)
    b.text(crit - 3, 2 * np.pi + 1.3, "b/a = 0.25: anti-phase\nstops being an attractor", ha="right", va="top",
           fontsize=8.5, color=GREY)
    b.set_yticks([0, np.pi, 2 * np.pi])
    b.set_yticklabels(["0 (in-phase)", "π (anti-phase)", "2π (in-phase)"])
    b.set_ylim(-1.2, 2 * np.pi + 1.4)
    b.set_xticks([])
    b.set_xlabel("time; movement frequency rising steadily →")
    b.set_title("(b) Simulated relative phase, with noise: fluctuations grow before the switch\n"
                "(made-up parameters, not data)", fontsize=10)
    save(fig, "hkb.svg")


def population_field():
    th = np.linspace(0, 360, 721)
    pref = np.arange(0, 360, 30) + 7
    planned = 120.0

    def tuning(theta, p):
        return np.clip(20 + 25 * np.cos(np.deg2rad(theta - p)), 0, None)

    rates = np.clip(tuning(planned, pref) + RNG.normal(0, 3, len(pref)), 0, None)
    fig, axes = plt.subplots(1, 3, figsize=(14, 3.7))
    a, b, c = axes
    cmap = plt.get_cmap("twilight")
    for i, p in enumerate(pref):
        a.plot(th, tuning(th, p), color=cmap(i / len(pref)), lw=1.4)
    a.set_title("(a) Each neuron's tuning curve:\nits firing rate for each reach direction", fontsize=10)
    a.set_xlabel("reach direction (degrees)")
    a.set_ylabel("firing rate (spikes/s)")
    b.bar(pref, rates, width=14, color=[cmap(i / len(pref)) for i in range(len(pref))], ec=INK)
    b.axvline(planned, color=RED, ls="--", lw=1)
    b.text(planned + 4, rates.max() * 1.02, "planned reach", color=RED, fontsize=9)
    b.set_title("(b) Their firing rates right now,\nplotted at each neuron's preferred direction", fontsize=10)
    b.set_xlabel("preferred direction (degrees)")
    act = np.zeros_like(th)
    for p, r in zip(pref, rates):
        bump = np.exp(-0.5 * (((th - p + 180) % 360 - 180) / 30) ** 2)
        act += r * bump
    act /= act.max()
    c.plot(th, act, color=PURPLE, lw=2.2)
    c.fill_between(th, act, color=PURPLE, alpha=0.15)
    c.axvline(planned, color=RED, ls="--", lw=1)
    c.set_title("(c) The population's activation over\nthe feature dimension: a peak", fontsize=10)
    c.set_xlabel("reach direction x (degrees)")
    c.set_ylabel("activation u(x) (normalized)")
    for ax in axes:
        ax.set_xlim(0, 360)
        ax.set_xticks([0, 90, 180, 270, 360])
    fig.suptitle("From single neurons to a field (simulated neurons, made-up numbers)", fontsize=11)
    fig.subplots_adjust(top=0.78, wspace=0.3)
    save(fig, "population-to-field.svg")


def field_equation():
    fig = plt.figure(figsize=(12.5, 2.9))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()
    seq = [
        (r"$\tau\,\dot{u}(x,t)$", "rate of change\n(scaled by the\ntime constant τ)", GREY),
        (r"$=$", None, None),
        (r"$-u(x,t)$", "relaxation:\npulls activation\nback to rest", BLUE),
        (r"$+$", None, None),
        (r"$h$", "resting\nlevel\n(negative)", TEAL),
        (r"$+$", None, None),
        (r"$s(x,t)$", "input from the\nsenses or from\nother fields", ORANGE),
        (r"$+$", None, None),
        (r"$\int w(x-x^{\prime})\,\sigma(u(x^{\prime},t))\,dx^{\prime}$",
         "interaction: each above-threshold site\nexcites near neighbours and inhibits\ndistant ones (local excitation,\nlateral inhibition)", PURPLE),
        (r"$+$", None, None),
        (r"$\mathrm{noise}$", "noise", RED),
    ]
    renderer = fig.canvas.get_renderer()
    x = 0.015
    for tex, label, col in seq:
        kw = dict(fontsize=21, va="center", ha="left")
        if col:
            kw["bbox"] = dict(boxstyle="round,pad=0.35", fc=col, ec=col, alpha=0.22)
        t = ax.text(x, 0.72, tex, **kw)
        bb = t.get_window_extent(renderer).transformed(ax.transData.inverted())
        if label:
            cx = (bb.x0 + bb.x1) / 2
            ax.annotate(label, xy=(cx, bb.y0 - 0.06), xytext=(cx, 0.2), ha="center", va="center", fontsize=9.5,
                        color=INK, arrowprops=dict(arrowstyle="->", color=col if col != GREY else INK, lw=1.4))
        x = bb.x1 + (0.022 if col else 0.012)
    save(fig, "field-equation.svg")


def relaxation():
    t = np.linspace(0, 5, 300)
    h = -3.0
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    for u0 in (3, 1, -1, -5, -8):
        ax.plot(t, h + (u0 - h) * np.exp(-t), color=BLUE, lw=1.8)
    ax.axhline(h, color=TEAL, ls="--", lw=1.4)
    ax.text(5, h + 0.25, "resting level h", ha="right", color=TEAL, fontsize=9.5)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.text(5, 0.2, "threshold (u = 0)", ha="right", color=GREY, fontsize=9)
    u0 = 3
    ax.plot([1, 1], [h, h + (u0 - h) * np.exp(-1)], color=GREY, ls=":", lw=1)
    ax.annotate("after one τ, the gap to h\nhas shrunk to 37%", xy=(1, h + (u0 - h) * np.exp(-1)), xytext=(1.6, 2.0),
                fontsize=9, arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set_xlabel("time (in units of τ)")
    ax.set_ylabel("activation u")
    ax.set_title(r"$\tau\dot{u} = -u + h$ relaxes to $h$ from any start: $u(t) = h + (u_0 - h)\,e^{-t/\tau}$",
                 fontsize=10.5)
    save(fig, "relaxation.svg")


def sigmoid_kernel():
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 3.7))
    u = np.linspace(-4, 4, 400)
    for beta, ls in [(1, ":"), (4, "-"), (20, "--")]:
        a.plot(u, 1 / (1 + np.exp(-beta * u)), color=INK, ls=ls, lw=1.8, label=f"β = {beta}")
    a.axvline(0, color=GREY, lw=0.8)
    a.text(0.1, 0.05, "threshold", color=GREY, fontsize=9)
    a.set_xlabel("activation u")
    a.set_ylabel("output σ(u)")
    a.legend(frameon=False, fontsize=9)
    a.set_title(r"(a) The sigmoid $\sigma(u) = 1/(1+e^{-\beta u})$: off below threshold, on above", fontsize=10)
    d = np.linspace(-60, 60, 600)
    w = 3.0 * np.exp(-0.5 * (d / 6) ** 2) - 1.2 * np.exp(-0.5 * (d / 18) ** 2) - 0.15
    b.plot(d, w, color=PURPLE, lw=2)
    b.axhline(0, color=GREY, lw=0.8)
    b.fill_between(d, w, 0, where=w > 0, color=GREEN, alpha=0.2)
    b.fill_between(d, w, 0, where=w < 0, color=RED, alpha=0.2)
    b.text(8, 1.3, "near: excite", ha="left", color=GREEN, fontsize=9.5)
    b.text(32, -1.0, "farther: inhibit", ha="center", color=RED, fontsize=9.5)
    b.set_ylim(-1.15, 1.9)
    b.set_xlabel("distance in feature space, x − x′")
    b.set_ylabel("interaction w")
    b.set_title("(b) A 'Mexican hat' kernel: difference of Gaussians,\nplus weak global inhibition (made-up values)",
                fontsize=10)
    save(fig, "sigmoid-kernel.svg")


def a_not_b():
    """A one-dimensional field on a B trial, with a memory trace at A. Made-up parameters."""
    x = np.linspace(-90, 90, 181)
    dxg = x[1] - x[0]
    A, B = -30.0, 30.0

    def g(c, s):
        return np.exp(-0.5 * ((x - c) / s) ** 2)

    def run(c_exc, seed):
        rng = np.random.default_rng(seed)
        d = x[:, None] - x[None, :]
        W = (c_exc * np.exp(-0.5 * (d / 6) ** 2) - 0.6 * np.exp(-0.5 * (d / 20) ** 2) - 1.0) * dxg / 10
        tau, dt, h = 20.0, 1.0, -5.0
        T = 2600
        u = np.full_like(x, h)
        hist = np.empty((T, len(x)))
        task = 1.5 * (g(A, 8) + g(B, 8))
        trace = 2.2 * g(A, 8)
        for k in range(T):
            s = task + trace
            if 100 <= k < 400:
                s = s + 5.0 * g(B, 8)  # the toy is hidden at B
            boost = 3.2 if k >= 2100 else 0.0  # the infant is allowed to reach
            f = 1 / (1 + np.exp(-4 * u))
            u = u + dt / tau * (-u + h + boost + s + W @ f) + np.sqrt(dt) / tau * 0.4 * rng.standard_normal(len(x))
            hist[k] = u
        return hist

    young, old = run(2.5, 3), run(9.0, 3)
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6), sharey=True)
    for ax, hist, title in [(axes[0], young, "(a) Weaker interaction ('younger')"),
                            (axes[1], old, "(b) Stronger interaction ('older')")]:
        im = ax.imshow(hist.T, aspect="auto", origin="lower", extent=(0, hist.shape[0], x[0], x[-1]),
                       cmap="RdBu_r", vmin=-8, vmax=8)
        for xv in (100, 400, 2100):
            ax.axvline(xv, color=INK, ls=":", lw=1)
        for xc, lab in [(250, "toy\nhidden\nat B"), (1250, "delay"), (2350, "reach")]:
            ax.text(xc, 86, lab, fontsize=8.5, va="top", ha="center",
                    bbox=dict(fc="white", ec="none", alpha=0.75, pad=1))
        ax.set_yticks([A, B])
        ax.set_yticklabels(["A", "B"])
        ax.set_xticks([])
        ax.set_xlabel("time →")
        end = hist[-1]
        won = "A" if end[np.argmin(abs(x - A))] > end[np.argmin(abs(x - B))] else "B"
        ax.set_title(f"{title}: reaches to {won}", fontsize=10)
    axes[0].set_ylabel("reach direction x")
    fig.colorbar(im, ax=axes, label="activation u", shrink=0.85)
    fig.suptitle("The A-not-B error in a dynamic field, on a B trial after several A trials "
                 "(simulated, made-up parameters)", fontsize=11)
    save(fig, "a-not-b.svg")
    return young, old, x


if __name__ == "__main__":
    french_flag()
    turing_gif()
    germ_layers()
    neural_induction()
    neurulation()
    neural_tube_patterning()
    landscape_pitchfork()
    hkb()
    population_field()
    field_equation()
    relaxation()
    sigmoid_kernel()
    a_not_b()
