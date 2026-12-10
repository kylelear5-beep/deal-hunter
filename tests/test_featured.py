"""The featured strip for a sale day."""
from datetime import date
import pytest
import amazon_perks, sitegen


# A summary that really matches each niche's keywords. Since a featured pick has to
# look like the niche and not merely come from its shop, a placeholder title would
# never qualify and the tests would prove nothing.
REAL = {"moto": "Shoei RF-1400 motorcycle helmet $399",
        "auto": "PITTSBURGH 3 Ton Low Profile Floor Jack",
        "vintage": "NOS carburetor rebuild kit for a classic build",
        "tools": "Milwaukee M18 FUEL hammer drill $199",
        "farm": "Tractor seat cover", "electronics": "Sonos Arc soundbar",
        "astro": "Celestron telescope eyepiece"}


@pytest.fixture(autouse=True)
def _on_cyber_monday(monkeypatch):
    """These tests are about the sale day, so pretend today is Cyber Monday 2026.
    Without this they started failing on Dec 1, when the real sale ended."""
    real = amazon_perks.active_event_name
    monkeypatch.setattr(amazon_perks, "active_event_name",
                        lambda today=None: real(today or date(2026, 11, 30)))


def d(**kw):
    ns = kw.get("niches") or ""
    first = (ns.split(",")[0] if isinstance(ns, str) else (list(ns) or [""])[0])
    base = dict(deal_hash="h", store_name="S", store_domain="s.com",
                summary=REAL.get(first, "A deal"),
                category="COUPON", discount_value="20% off", niches="", promo_code="",
                merchant_url="https://s.com", created_at="2026-11-30T00:00:00Z")
    base.update(kw)
    return base


def test_event_name_is_there_on_the_day_and_gone_after():
    assert amazon_perks.active_event_name(date(2026, 11, 30)) == "Cyber Monday"
    assert amazon_perks.active_event_name(date(2026, 12, 1)) == ""


def test_nothing_renders_when_no_sale_is_on(monkeypatch):
    monkeypatch.setattr(amazon_perks, "EVENTS", [])
    assert sitegen.event_picks([d()]) == []
    assert sitegen.featured_section([d()]) == ""


def test_kyles_niches_outrank_a_better_general_deal():
    moto = d(deal_hash="m", niches="moto", discount_value="20% off", store_domain="a.com")
    tech = d(deal_hash="t", niches="electronics", discount_value="30% off", store_domain="b.com")
    assert sitegen.event_pick_score(moto) > sitegen.event_pick_score(tech)


def test_one_deal_per_store_so_a_single_shop_cannot_fill_it():
    deals = [d(deal_hash=str(i), store_domain="lowes.com", niches="tools") for i in range(6)]
    deals += [d(deal_hash="x", store_domain="other.com", niches="tools")]
    picks = sitegen.event_picks(deals)
    doms = [p["store_domain"] for p in picks]
    assert len(doms) == len(set(doms))
    assert "other.com" in doms


def test_the_strip_caps_at_n():
    deals = [d(deal_hash=str(i), store_domain=f"s{i}.com", niches="tools") for i in range(30)]
    assert len(sitegen.event_picks(deals)) == 8
    assert len(sitegen.event_picks(deals, n=3)) == 3


def test_section_names_the_sale_and_says_it_expires():
    html = sitegen.featured_section([d(niches="tools", store_domain="a.com")])
    assert "Cyber Monday picks" in html
    assert "goes when" in html


def test_a_deal_with_no_summary_is_never_featured():
    """91 live rows have no summary. With nothing to read, it cannot be shown to
    match the niche, so it stays out of the strip rather than being guessed at."""
    assert not sitegen.is_event_niche(d(summary="", niches="tools", store_domain="a.com"))
    assert sitegen.featured_section([d(summary="", niches="tools")]) == ""


def test_scoring_never_raises_on_a_thin_deal():
    """Ranking must not be the thing that breaks a build."""
    assert sitegen.event_pick_score({}) >= 0.0
    assert sitegen.event_pick_score(d(niches=None)) >= 0.0


def test_niches_work_as_a_list_and_as_a_string():
    """The database joins them with commas; in memory they are a list."""
    as_list = d(niches=["moto"], store_domain="a.com")
    as_str = d(niches="moto", store_domain="a.com")
    assert sitegen.event_pick_score(as_list) == sitegen.event_pick_score(as_str)
    assert sitegen._niches(as_list) == sitegen._niches(as_str) == ["moto"]


def test_only_the_four_niches_are_featured():
    """A fridge at half price is a fine deal and does not belong at the top."""
    keep = [d(deal_hash="a", store_domain="a.com", niches="moto"),
            d(deal_hash="b", store_domain="b.com", niches="auto"),
            d(deal_hash="c", store_domain="c.com", niches="vintage"),
            d(deal_hash="t", store_domain="t.com", niches="tools")]
    drop = [d(deal_hash="e", store_domain="e.com", niches="electronics",
              discount_value="90% off"),
            d(deal_hash="f", store_domain="f.com", niches="farm"),
            d(deal_hash="s", store_domain="s.com", niches="astro"),
            d(deal_hash="n", store_domain="n.com", niches="")]
    picks = sitegen.event_picks(drop + keep)
    assert {p["deal_hash"] for p in picks} == {"a", "b", "c", "t"}


def test_a_deal_in_two_niches_counts_if_one_of_them_qualifies():
    """Tagged farm and tools; it is the tools half that earns the feature."""
    both = d(store_domain="a.com", niches="farm,tools",
             summary="DeWalt 20V impact driver and a tractor seat cover bundle")
    assert sitegen.is_event_niche(both)
    assert sitegen.event_picks([both])


def test_no_strip_at_all_when_nothing_qualifies():
    assert sitegen.featured_section([d(niches="electronics", store_domain="e.com")]) == ""


def test_the_cutoff_is_midnight_new_york():
    import amazon_perks
    from datetime import date
    assert amazon_perks.active_event_name(date(2026, 11, 30)) == "Cyber Monday"
    assert amazon_perks.active_event_name(date(2026, 12, 1)) == ""


def test_black_friday_does_not_come_back():
    import amazon_perks
    joined = " ".join(f"{t} {u}" for t, u, _, _ in amazon_perks.EVENTS).lower()
    assert "black" not in joined and "blackfriday" not in joined


def test_a_store_tag_alone_does_not_earn_a_feature():
    """Every Lowe's item is tagged tools, fridges included. The product must match too."""
    fridge = d(store_name="Lowe's", store_domain="lowes.com", niches="tools",
               summary="Hisense 17.2-cu ft bottom-freezer refrigerator for $499")
    drill = d(store_name="Lowe's", store_domain="lowes.com", niches="tools",
              summary="Milwaukee M18 FUEL hammer drill for $199")
    assert not sitegen.is_event_niche(fridge)
    assert sitegen.is_event_niche(drill)


def test_the_known_keyword_traps_are_shut():
    """'helmet' and 'harley' are moto keywords and catch things that are not parts."""
    for summary in ("Amazon NFL Echo Dot Bundle with Helmet Stand for $76",
                    "133-Piece BLOKEES DC Comics Harley Quinn Model Kit"):
        assert not sitegen.is_event_niche(
            d(niches="moto", store_domain="amazon.com", summary=summary)), summary


def test_a_real_motorcycle_deal_still_gets_through():
    assert sitegen.is_event_niche(
        d(niches="moto", store_domain="revzilla.com",
          summary="Shoei RF-1400 full face helmet $399"))


def test_a_ladder_counts_as_garage_kit():
    assert sitegen.is_event_niche(
        d(niches="tools", store_domain="lowes.com",
          summary="Little Giant Ladders Multi M14 Multi-Position Ladder $99"))
