import amazon_perks
import sitegen
from config import settings


def test_perk_links_carry_store_id(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    links = amazon_perks.perk_links()
    assert len(links) >= 6
    assert all("tag=dealhunte0120-20" in link for *_, link in links)


def test_perks_post_texts(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    assert "Audible" in amazon_perks.perks_telegram()
    assert "eligible" in amazon_perks.perks_discord("Everyday")["embeds"][0]["description"]


def test_free_trials_page(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    html = sitegen.free_trials_html()
    assert "Free trials" in html and "tag=dealhunte0120-20" in html


def test_cyber_monday_banner_shows_then_ends(monkeypatch):
    from datetime import date
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    on = amazon_perks.active_events(date(2026, 11, 30))
    assert on and "cybermonday" in on[0][1] and "tag=dealhunte0120-20" in on[0][1]
    # it takes itself down the next day, with no code change
    assert amazon_perks.active_events(date(2026, 12, 1)) == []


def test_every_event_carries_the_affiliate_tag(monkeypatch):
    """A banner that forgets the tag is free advertising for Amazon."""
    from datetime import date
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    for _, link, until, _name in amazon_perks.EVENTS:
        tagged = amazon_perks.active_events(date.fromisoformat(until))
        assert any("tag=dealhunte0120-20" in t_link for _, t_link in tagged), link


def test_best_sellers_in_menu(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    html = sitegen.free_trials_html()
    assert "gp/bestsellers/?tag=dealhunte0120-20" in html and "Best Sellers" in html
