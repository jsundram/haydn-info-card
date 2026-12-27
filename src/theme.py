"""Light and dark color themes for the printed card and poster.

Colors are hex strings so both reportlab (quartet-info-table.py) and
matplotlib (annotation.py) can use them. The dark palette follows the web
version's dark mode (web/index.html), nudged for print: a charcoal rather than
pure black background (large black fills print muddy), and reverse (light on
dark) text kept bright, since ink spread thins it on paper.
"""

THEMES = {
    'light': dict(
        bg=None,                 # leave the paper white
        text='#000000',          # opus numbers, keys, Peters volume
        muted='#808080',         # year, Haydn's age
        outline='#000000',       # cell borders, pentagon edges
        nick_text='#000000',     # text on the colored nickname bar
        nick_strength=.75,       # nickname bar = this much opus color, the rest white
        minuet='#80808033',      # "minuet is third" highlight (RGBA)
        footer='#000000',
        title='#000000',
        copyright='#9f9f9f',
        circle='blue',           # annotation: the circled "2" in "2/2"
    ),
    'dark': dict(
        bg='#1e2024',
        text='#f2f2f2',
        muted='#a0a0a0',
        outline='#74787f',      # ~3.7:1 on bg: dimmer grays vanished on a printed foam board
        nick_text='#141414',
        nick_strength=.85,
        minuet='#ffffff2e',
        footer='#b4b4b4',
        title='#f4f4f4',
        copyright='#868a92',    # ~4.7:1 on bg, same reason
        circle='#64b5f6',        # web dark mode's link blue
    ),
}


def get(name):
    return THEMES[name]
