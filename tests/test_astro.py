"""Astro: a general shop needs the product to match, not just the shop."""
from niches import load_niches

A = [n for n in load_niches() if n.id == "astro"][0]


def test_a_general_shop_alone_is_not_enough():
    """Adorama sells astrophotography bundles AND digital pianos."""
    assert "adorama.com" in A.broad_stores
    assert "adorama.com" not in A.stores
    assert not A.matches("adorama.com", "Roland FP-40 88-Key Digital Piano")
    assert not A.matches("adorama.com", "Sonos Arc Ultra Soundbar and Sub 4")
    assert not A.matches("adorama.com", "Energy ESW-C8 240W Powered Subwoofer")


def test_real_astro_gear_from_that_shop_still_counts():
    for t in ["ZWO ASI533MC Pro cooled camera astrophotography bundle",
              "Sky-Watcher Star Adventurer GTi star tracker",
              "Manfrotto telescope tripod with fluid head",
              "Celestron 8-24mm zoom eyepiece",
              "Optolong L-eXtreme dual band filter",
              "Smartphone telescope adapter universal phone mount"]:
        assert A.matches("adorama.com", t), t


def test_a_dedicated_astro_shop_still_matches_on_the_shop_alone():
    assert A.matches("highpointscientific.com", "Clearance bundle")
    assert A.matches("agenaastro.com", "anything at all")


def test_the_hunting_optics_traps_are_shut():
    """'binoculars' and 'night vision' pulled in Vortex hunting glass and a
    security camera. 8 and 1 of the 29 astro deals over ten days."""
    assert "binoculars" not in A.keywords
    assert "night vision" not in A.keywords
    for t in ["Vortex Diamondback HD Binoculars 10x42mm",
              "Nikon Prostaff P3 Binoculars with free bonus item",
              "eufy Security C31 Outdoor Color Night Vision Camera",
              "4K Night Vision Goggles Infrared Binoculars"]:
        assert not A.matches("basspro.com", t), t


def test_astronomy_binoculars_still_count():
    assert A.matches("", "Celestron SkyMaster astronomy binoculars 25x70")


def test_the_groups_kyle_asked_for_are_covered():
    for t in ["Dobsonian telescope 8 inch",
              "ZWO ASI camera cooled",
              "telescope tripod with geared head",
              "UHC filter for nebula",
              "2x barlow and focal reducer",
              "T-ring and t-adapter for a DSLR",
              "phone telescope adapter"]:
        assert A.matches("", t), t
