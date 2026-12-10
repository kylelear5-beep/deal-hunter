"""Amazon code deals with no usable link should still land on the product page when the
post shows the product number (ASIN), not on an Amazon search."""
from datetime import datetime, timezone

import main
from affiliate import amazon_product_url, best_link, link_kind
from config import settings
from parser import Category, Deal, ExtractedDeal, build_deal
from scraper import RawItem


def _ex(**kw):
    base = dict(store_name="Amazon", store_domain="amazon.com", merchant_url=None,
                promo_code="40OFFNOW", discount_value="40% off", category=Category.COUPON,
                expiration_date=None, summary="Anker USB-C charger 40% off with code")
    base.update(kw)
    return ExtractedDeal(**base)


def test_amazon_product_url_finds_asin():
    assert amazon_product_url("https://www.amazon.com/Anker-Charger/dp/B0C1234567?th=1") == \
        "https://www.amazon.com/dp/B0C1234567"
    assert amazon_product_url("see amazon.com/gp/product/b0c1234567/ref=x") == \
        "https://www.amazon.com/dp/B0C1234567"
    assert amazon_product_url("https://www.amazon.com/Anker-Ch...dp/B0C1234567") == \
        "https://www.amazon.com/dp/B0C1234567"
    # ASIN cut short, or no product link at all -> nothing
    assert amazon_product_url("https://www.amazon.com/dp/B0C12...") is None
    assert amazon_product_url("https://www.amazon.com/s?k=charger", None, "") is None


def test_build_deal_uses_asin_from_post(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunter-20")
    item = RawItem(text="Anker charger 40% off with code 40OFFNOW\n"
                        "Link: https://www.amazon.com/Anker-Charger-Fast...dp/B0C1234567",
                   url="https://slickdeals.net/f/1", source="rss:slickdeals")
    deal = build_deal(_ex(merchant_url="https://www.amazon.com/Anker-Ch...B0C1234567"), item)
    assert deal.merchant_url == "https://www.amazon.com/dp/B0C1234567"
    d = {"merchant_url": deal.merchant_url, "store_domain": "amazon.com",
         "summary": deal.summary, "deal_hash": deal.deal_hash}
    assert link_kind(d) == "product"
    assert best_link(d).startswith("https://www.amazon.com/dp/B0C1234567")
    assert "tag=dealhunter-20" in best_link(d)


def test_build_deal_without_asin_unchanged():
    item = RawItem(text="Amazon: 20% off socks with code SOCKS20", url="u", source="s")
    assert build_deal(_ex(), item).merchant_url is None
    # Other stores never get an Amazon link from text
    other = build_deal(_ex(store_name="Target", store_domain="target.com"),
                       RawItem(text="amazon.com/dp/B0C1234567", url="u", source="s"))
    assert other.merchant_url is None


async def test_recheck_keeps_amazon_asin(db):
    await db.insert_deal(Deal(deal_hash="c" * 64, store_name="Amazon", store_domain="amazon.com",
                              discount_value="$10 off", category=Category.COUPON, promo_code="TEN",
                              source_url="https://slickdeals.net/f/9",
                              created_at=datetime.now(timezone.utc),
                              merchant_url="https://www.amazon.com/Long-Na...dp/B0C7654321",
                              affiliate_url="", summary="Desk lamp"))
    fixed = await main.recheck_saved_deals(db)
    assert fixed["broken_links"] == 1
    d = await db.get_deal("c" * 64)
    assert d["merchant_url"] == "https://www.amazon.com/dp/B0C7654321"
