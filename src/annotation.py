import click
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import patheffects
from matplotlib.colors import to_rgba

import theme as Theme


matplotlib.use('MacOSX')
plt.style.use('classic')


def underline_annotation(text, color='k'):
    f, ax = plt.gcf(), plt.gca()

    # text isn't drawn immediately and must be given a renderer if one isn't cached.
    # tightbbox return units are in 'figure pixels', transformed to 'figure fraction'.
    tb = text.get_tightbbox(f.canvas.get_renderer()).transformed(f.transFigure.inverted())

    # Use arrowprops to draw a straight line anywhere on the axis.
    # fudging a bit here with the .1 and the 1.5 below
    x = .1 * (tb.xmax - tb.xmin)
    x0, x1, y = tb.xmin-1.5*x, tb.xmax +x, tb.y0
    ax.annotate('', xy=(x0, y), xytext=(x1, y),
               # xycoords="figure fraction",
                arrowprops=dict(arrowstyle="-", color=color, lw=6)
    )

def wobble(points, rng, amp=.006, step=.004):
    """A hand-drawn version of the polyline through points.

    Each segment is resampled every `step` and nudged sideways by smooth noise
    (a few sine waves with random phases) up to about `amp`, tapered to zero at
    the segment's ends so corners still meet. The fixed-seed rng makes every
    build identical.
    """
    out = []
    for (x0, y0), (x1, y1) in zip(points[:-1], points[1:]):
        length = np.hypot(x1 - x0, y1 - y0)
        t = np.linspace(0, 1, max(int(length / step), 2))
        waves = [(.6, 1), (.3, 2.3), (.1, 5.1)]  # (share of amp, cycles per segment)
        offset = sum(a * np.sin(2 * np.pi * (c * t + rng.random())) for a, c in waves)
        offset *= amp * np.sin(np.pi * t) ** .5   # taper to 0 at the ends
        nx, ny = -(y1 - y0) / length, (x1 - x0) / length  # unit normal
        seg = np.column_stack([x0 + t * (x1 - x0) + offset * nx, y0 + t * (y1 - y0) + offset * ny])
        out.extend(seg if not out else seg[1:])
    return np.array(out)


def hand_drawn_box(ax, l, b, w, h, color, rng, bars=()):
    """A hand-drawn box with colored bars inside it.

    xkcd mode wiggles every patch independently, so a border and a bar meant
    to share an edge come out as two different wobbly lines. Here the outline
    is wobbled once, and that one path is both the border and the clip for
    the bars, which are drawn oversize: the bars' outer edges follow the
    border exactly and the stroke sits right on them. Each bar's inner edge
    gets its own wobble. bars: (y0, y1, facecolor, alpha) from bottom to top.
    """
    corners = [(l, b), (l + w, b), (l + w, b + h), (l, b + h), (l, b)]
    outline = patches.Polygon(wobble(corners, rng), closed=True, fill=False,
                              edgecolor=color, lw=1.5, zorder=3)
    outline.set_sketch_params(None)  # already hand-drawn; no second, independent wiggle
    ax.add_patch(outline)

    pad = .05  # oversize, so the clip (the outline) makes the outer edges
    for y0, y1, facecolor, alpha in bars:
        # The edge that's inside the box gets a wobble; the outer ones are clipped away.
        inner = y1 if y0 <= b else y0
        edge = wobble([(l - pad, inner), (l + w + pad, inner)], rng, amp=.005)
        outer = b - pad if y0 <= b else b + h + pad
        poly = np.vstack([edge, [(l + w + pad, outer), (l - pad, outer)]])
        bar = patches.Polygon(poly, closed=True, facecolor=facecolor, alpha=alpha, lw=0, zorder=1)
        bar.set_sketch_params(None)
        bar.set_clip_path(outline)
        ax.add_patch(bar)


@click.command()
@click.option('-o', '--outfile', type=click.Path(writable=True), required=True, help="output filename")
@click.option('-t', '--theme', type=click.Choice(sorted(Theme.THEMES)), default='light', show_default=True,
              help="dark draws light lines and text on a transparent background, for the dark card / poster")
def main(outfile, theme):
    t = Theme.get(theme)
    fg = t['text']
    with plt.xkcd():
        # Get rid of outlines around text (?)
        # https://stackoverflow.com/questions/50845646/matplotlib-xkcd-and-black-figure-background/54698065#54698065
        plt.rcParams['path.effects'] = [patheffects.withStroke(linewidth=0)]
        plt.rcParams['text.color'] = fg

        # Create a new figure with explicitly set size to make the square appear as intended.
        # The figure size is set to be square to ensure that our square also appears square.
        fig, ax = plt.subplots(figsize=(6, 6))

        b, l, w, h = .1, .1, .8, .8
        # A square with shaded bars at its top (nickname) and bottom (minuet).
        ht = .1
        bt = b + h - ht
        if theme == 'light':
            nickname_bar, minuet_bar = ('#FF00FF', .5), ('gray', .25)
        else:
            # Match the dark card: a near-solid opus-colored nickname bar, and
            # the minuet bar pre-blended over the background (drawn translucent,
            # it comes out lighter than the table's once embedded).
            magenta = to_rgba('#f032e6')
            f = t['nick_strength']
            nickname_bar = (tuple(c * f + (1 - f) for c in magenta[:3]), 1)
            r, g, bl, a = to_rgba(t['minuet'])
            under = to_rgba(t['bg'])
            minuet_bar = (tuple(u * (1 - a) + c * a for u, c in zip(under[:3], (r, g, bl))), 1)
        hand_drawn_box(ax, l, b, w, h, fg, np.random.default_rng(55),
                       bars=[(b, b + ht, *minuet_bar), (bt, b + h, *nickname_bar)])

        arrow = dict(facecolor=fg, edgecolor=fg, arrowstyle='->')
        al = -.15 # annotation left
        ts = 20
        # Nickname Text
        plt.text(l + w/2, bt + .25*ht, 'The Razor', ha='center', fontsize=20, color=t['nick_text'])
        fx, fy = .25, .02 # fudge factors to accomodate the fact that I am not measuring text extents
        ax.annotate('Nickname', xy=(l + fx, bt + .25*ht + fy), xytext=(al, bt + .25*ht), arrowprops=arrow, ha='center', size=ts)

        # Peters Text
        space = .02
        plt.text(l + w - space, bt - space, 'III', ha='right', va='top', fontsize=20)
        fx, fy = .08, .02  # stop the arrow short of the "III"
        ax.annotate('Peters Volume', xy=(l + w - 2*space - fx , bt - space - fy), xytext=(al, bt - space - fy), arrowprops=arrow, ha='center', size=ts)

        # Opus Text
        text = plt.text(l + w/2, b + h/2, '55 #2', ha='center', va='center', fontsize=80)
        underline_annotation(text, fg)
        ax.annotate('Opus Number', xy=(l + w/8, b + h/2), xytext=(al, b + h/2 + 4*fy), arrowprops=arrow, ha='center', size=ts)
        fx, fy = .02, .1

        ax.annotate('Underlined\nIf Minor Key', xy=(l + w/8 - fx, b + h/2 - fy), xytext=(al, b + h/2 - 1.5*fy), arrowprops=arrow, ha='center', size=ts)

        # Key
        plt.text(l + space, b + space, 'f   2 / 2', ha='left', va='bottom', fontsize=20)
        #ax.add_patch(patches.Circle((0.5, 0.5), 0.1, fill=False, edgecolor=t['circle'], lw=2))
        fy = .02
        ax.annotate('Key', xy=(l + space, b + space + fy), xytext=(al, b + 4*space), arrowprops=arrow, ha='center', size=ts)
        fx = .07
        tfy = -2*space
        ax.annotate('# quartet in Key', xy=(l + space + fx, b + space + fy), xytext=(al, b + tfy), arrowprops=arrow, ha='center', size=ts)
        fx = .1
        fy = .04
        ax.add_patch(patches.Circle((l + space + fx, b + space + fy), 0.04, fill=False, edgecolor=t['circle'], lw=2))

        fx = .18
        fy = .02
        ax.annotate('Total quartets in Key', xy=(l + space + fx, b + space + fy), xytext=(al+fx, -fy), arrowprops=arrow, ha='center', size=ts)

        # Gray Bar
        ax.annotate('Gray Highlight \n Means Minuet \n is Third', xy=(l + w/2, b + ht/2), xytext=(.7, -.02), arrowprops=arrow, ha='center', va='center',size=ts)

        # Adjust the axis limits to make sure all elements are visible without distortion
        # The limits are set from 0 to 1 in both axes to match our elements' coordinate system.
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')  # Hide the axis for visual clarity
        ax.set_title("Cell Anatomy", fontsize=45, loc='center', x=.45)

        # Dark: transparent, so the card's background shows through.
        plt.savefig(outfile, bbox_inches='tight', transparent=(theme != 'light'))
        plt.close()


if __name__ == '__main__':
    main()
