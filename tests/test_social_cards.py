"""A shared link must show a card, not bare text."""
import sitegen
from config import settings


def test_social_head_has_the_tags_facebook_and_telegram_read():
    h = sitegen.social_head("Deal Hunter", "Deals every 30 minutes", "/")
    for tag in ('property="og:title"', 'property="og:description"',
                'property="og:image"', 'property="og:type"',
                'property="og:site_name"', 'property="og:image:width"',
                'name="twitter:card" content="summary_large_image"',
                'name="twitter:image"'):
        assert tag in h, tag


def test_image_is_absolute_so_other_sites_can_fetch_it(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    h = sitegen.social_head("T", "D", "/")
    assert 'content="https://example.com/deal-hunter/og.png"' in h


def test_url_and_canonical_only_when_a_path_is_given(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    with_path = sitegen.social_head("T", "D", "/open-box/")
    assert 'content="https://example.com/deal-hunter/open-box/"' in with_path
    assert 'rel="canonical"' in with_path
    without = sitegen.social_head("T", "D")
    assert 'property="og:url"' not in without
    assert 'rel="canonical"' not in without


def test_every_page_carries_a_card(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    html = sitegen.page("Title here", "<p>body</p>", "A description", path="/")
    assert 'property="og:image"' in html
    assert 'name="twitter:card"' in html
    assert html.count('rel="canonical"') == 1
    assert 'content="https://example.com/deal-hunter/og.png"' in html


def test_description_falls_back_to_the_title():
    h = sitegen.social_head("Only a title", "")
    assert 'content="Only a title"' in h


def test_quotes_in_a_title_cannot_break_the_tag():
    h = sitegen.social_head('He said "cheap"', "D")
    assert 'content="He said &quot;cheap&quot;"' in h or "&#34;" in h


def test_the_share_image_ships_with_the_site():
    from pathlib import Path
    img = Path(sitegen.__file__).resolve().parent / "static" / "og.png"
    assert img.is_file() and img.stat().st_size > 5000
