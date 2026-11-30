"""The one-off sale-day email: no prices, no store links, right sender."""
import re
import emailer
from config import settings


def d(**kw):
    base = dict(deal_hash="abc123def456", store_name="Lowe's", store_domain="lowes.com",
                summary="Milwaukee M18 FUEL hammer drill for $199 (was $299)",
                discount_value="$199 (was $299)", category="COUPON", promo_code="",
                niches="tools", created_at="2026-11-30T00:00:00Z",
                merchant_url="https://lowes.com/x")
    base.update(kw)
    return base


def test_strip_money_takes_out_every_figure():
    assert "$" not in emailer.strip_money("Drill for $199 (was $299)")
    assert emailer.strip_money("Drill for $199 (was $299)") == "Drill"
    assert emailer.strip_money("Up to 70% off") == "Up to 70% off"   # percents stay
    assert emailer.strip_money("") == ""


def test_a_blast_row_carries_no_dollar_sign_for_any_store(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    row = emailer._deal_row(d(), hide_money=True)
    assert "$" not in row
    assert "199" not in row and "299" not in row


def test_the_daily_mail_is_unchanged_by_the_flag(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    normal = emailer._deal_row(d())
    assert "$199" in normal          # non-Amazon prices still shown in the daily mail


def test_every_link_goes_to_our_site_never_a_store(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    rows = emailer._deal_row(d(), hide_money=True)
    html = emailer.build_event_html("Cyber Monday", rows)
    links = re.findall(r'href="([^"]+)"', html)
    assert links
    for href in links:
        assert href.startswith("https://example.com/deal-hunter"), href
    assert "amazon.com" not in html and "lowes.com/x" not in html


def test_amazon_price_never_reaches_an_inbox(monkeypatch):
    monkeypatch.setattr(settings, "public_base_url", "https://example.com/deal-hunter")
    az = d(store_name="Amazon", store_domain="amazon.com",
           summary="AstroAI tire inflator for $22", discount_value="$22 (was $35)")
    row = emailer._deal_row(az, hide_money=True)
    assert "$" not in row and "22" not in row


def test_the_blast_names_the_sale_and_carries_the_disclosure():
    html = emailer.build_event_html("Cyber Monday", "<tr><td>x</td></tr>")
    assert "Cyber Monday picks" in html
    assert emailer.DISCLOSURE in html


def test_the_sale_list_is_what_gates_the_blast():
    """No sale listed means no blast, whatever the flag says. EVENT_BLAST=0 stops
    it even during a sale, so there are two ways to be sure nothing goes out."""
    from datetime import date
    import amazon_perks
    assert amazon_perks.active_event_name(date(2026, 12, 25)) == ""


def test_the_blast_is_skipped_when_no_sale_is_on(monkeypatch):
    import asyncio
    monkeypatch.setattr(amazon_perks_mod := __import__("amazon_perks"),
                        "EVENTS", [])
    out = asyncio.run(emailer.send_event_blast(db=None))
    assert "skipped" in out


def test_no_dangling_word_where_the_price_was():
    """'...drill for $199' must not become '...drill for'."""
    assert emailer.strip_money("Milwaukee drill for $199") == "Milwaukee drill"
    assert emailer.strip_money("Rolling tool chest for $89") == "Rolling tool chest"
    assert emailer.strip_money("Floor jack starting at $50") == "Floor jack"
    assert emailer.strip_money("Tire inflator only $22") == "Tire inflator"
    # a real word that merely ends the title is kept
    assert emailer.strip_money("Kit with charger") == "Kit with charger"
