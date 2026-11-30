"""The featured strip for a sale day."""
from datetime import date
import amazon_perks, sitegen


def d(**kw):
    base = dict(deal_hash="h", store_name="S", store_domain="s.com", summary="A deal",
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


def test_a_deal_with_no_summary_still_renders():
    """91 live rows have no summary, so the strip must cope with them."""
    html = sitegen.featured_section([d(summary="", niches="tools", store_domain="a.com")])
    assert "Cyber Monday picks" in html
    assert "deal" in html.lower()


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
