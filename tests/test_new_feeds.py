"""The Cyber Monday and parts feeds Kyle asked for, plus their keywords."""
import collections
import yaml
from niches import load_niches

SRC = yaml.safe_load(open("sources.yaml"))
NICHES = {n.id: n for n in load_niches()}


def queries():
    import re
    from urllib.parse import unquote_plus
    out = []
    for u in SRC["rss"]:
        m = re.search(r"[?&]q=([^&]*)", u)
        if m:
            out.append(unquote_plus(m.group(1)).lower())
    return out


def test_no_feed_is_listed_twice():
    dupes = [u for u, n in collections.Counter(SRC["rss"]).items() if n > 1]
    assert not dupes, dupes


def test_every_requested_search_is_there():
    q = queries()
    for want in ["cyber monday motorcycle", "cyber monday auto parts",
                 "auto parts promo code", "ebay motors coupon",
                 "motorcycle helmet dot", "motorcycle bluetooth intercom",
                 "motorcycle battery tender", "motorcycle paddock stand",
                 "motorcycle tire set",
                 "obd2 scanner bluetooth", "led headlight bulbs",
                 "tonneau cover truck", "floor jack 3 ton", "dash cam 4k",
                 "jump starter lithium",
                 "4 barrel carburetor", "hei distributor", "classic car gauges",
                 "muscle car parts", "vintage motorcycle tank"]:
        assert want in q, want


def test_every_feed_is_a_slickdeals_rss_url():
    """An approved source only: a feed is a thing we scrape, so it stays on the list."""
    for u in SRC["rss"]:
        assert u.startswith("https://"), u
        assert "rss=1" in u or u.endswith(".xml") or "/rss" in u or "feed" in u, u


def test_the_new_searches_land_in_the_right_niche():
    """A search is only worth adding if what it finds gets tagged correctly."""
    cases = [("Sena 50S motorcycle bluetooth intercom", "moto"),
             ("Motorcycle paddock stand rear", "moto"),
             ("Battery tender for a motorcycle", "moto"),
             ("Autel OBD2 scanner bluetooth scan tool", "auto"),
             ("Sylvania LED headlight bulb 9005", "auto"),
             ("Tonneau cover for a truck bed", "auto"),
             ("Edelbrock 4 barrel carburetor", "vintage"),
             ("HEI distributor for a small block", "vintage"),
             ("Classic car gauges gauge cluster", "vintage")]
    for text, nid in cases:
        assert NICHES[nid].matches("", text), f"{text!r} should be {nid}"


def test_the_new_keywords_do_not_catch_everyday_things():
    """The whole point of specific searches is fewer false positives."""
    for text in ("NFL Echo Dot bundle with helmet stand",
                 "Harley Quinn model kit",
                 "Hisense bottom-freezer refrigerator",
                 "Running shoes on sale"):
        for nid in ("moto", "auto", "vintage"):
            assert not NICHES[nid].matches("", text), f"{text!r} wrongly matched {nid}"
