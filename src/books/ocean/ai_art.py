"""Glue between the traced Higgsfield line art and the book pipeline."""
import os
from lib import page
import linetrace as T
from books.ocean.pages import PAGES

ART = os.path.join(os.path.dirname(__file__), "art")


def art_path(name):
    return os.path.join(ART, f"{name}.png")


def _page_fn(i):
    def fn():
        return page([T.trace(art_path(f"{i:02d}"))])
    fn.__name__ = f"ocean_{i:02d}"
    return fn


def items_for(section):
    return [(title, _page_fn(i), fact) for i, (sec, title, fact, _) in enumerate(PAGES) if sec == section]


def spot(name, x, y, h):
    """Traced spot character, bottom-centred at (x, y), h units tall."""
    a = T.load_binary(art_path(name))
    ih, iw = a.shape
    w = h * iw / ih
    frag = T.trace(art_path(name), box_w=w, box_h=h)
    return f'<g transform="translate({x - w / 2:.1f} {y - h:.1f})">{frag}</g>'
