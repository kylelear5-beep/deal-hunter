"""Codes page (approved by Kyle, Dec 10): every live deal with a code, newest first,
linked from the top menu and the home page."""
from datetime import datetime, timedelta, timezone

from parser import Category, Deal


async def test_codes_page(db, tmp_path):
    now = datetime.now(timezone.utc)
    for h, code, summ, age in (("a", "OLD10", "Old drill code", 2), ("b", "NEW20", "New charger code", 0),
                               ("c", None, "Plain sale no code", 0)):
        await db.insert_deal(Deal(deal_hash=h * 64, store_name="Amazon", store_domain="amazon.com",
                                  discount_value="20% off", category=Category.COUPON, promo_code=code,
                                  source_url="https://slickdeals.net/f/" + h,
                                  created_at=now - timedelta(hours=age), summary=summ,
                                  niches=["electronics"]))
    from sitegen import build_site
    await build_site(db, str(tmp_path))
    page = (tmp_path / "codes" / "index.html").read_text()
    assert "Today&#x27;s Promo Codes &amp; Discount Codes" in page or "Today's Promo Codes" in page
    assert 'data-code="NEW20"' in page and 'data-code="OLD10"' in page
    assert "Plain sale no code" not in page
    assert page.index("New charger code") < page.index("Old drill code")   # newest first
    assert "2 live codes" in page and 'class="copy"' in page
    home = (tmp_path / "index.html").read_text()
    assert "/codes/" in home and "🏷️ Codes</a>" in home
    assert "discord" not in page.lower()
