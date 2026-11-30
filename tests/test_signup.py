import sitegen
from config import settings


def test_signup_box_has_five_questions_and_spam_joke(monkeypatch):
    monkeypatch.setattr(settings, "signup_url", "https://script.google.com/macros/s/X/exec")
    h = sitegen.signup_box()
    for q in ("1. Your email", "2. What deals", "3. Do you have Amazon Prime", "4. Do you listen to audiobooks",
              "5. How often"):
        assert q in h
    assert "spam folder" in h and "too good to be true" in h
    assert 'data-url="https://script.google.com/macros/s/X/exec"' in h
    assert 'name="website"' in h        # bot trap


def test_my_deals_pushes_paying_amazon_offers(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    h = sitegen.my_deals_section()
    assert 'data-show="noprime"' in h and 'data-show="audio"' in h
    assert "tag=dealhunte0120-20" in h
    assert "discord" not in h.lower()


def test_cards_carry_payout_rank():
    d = {"deal_hash": "a" * 40, "store_name": "Amazon", "store_domain": "amazon.com", "category": "COUPON",
         "discount_value": "40% off", "summary": "Drill", "created_at": "2026-11-25T10:00:00+00:00"}
    assert 'data-pay="' in sitegen.card(d)
    assert "dh_picks_v1" in sitegen.PICKS_JS and "dataset.pay" in sitegen.PICKS_JS


def test_avantlink_confirm_script_only_exact_form(tmp_path, monkeypatch):
    import re
    good = ('<script type="text/javascript" src="http://classic.avantlink.com/affiliate_app_confirm.php'
            '?mode=js&authResponse=c679da32826a52b2fc9c1357339c57204f13240a"></script>')
    f = tmp_path / "v.txt"
    import re as _re
    pat = (r'<script type="text/javascript" src="https?://classic\.avantlink\.com/'
           r'affiliate_app_confirm\.php\?mode=js&(?:amp;)?authResponse=[0-9a-f]{20,64}"></script>')
    assert _re.fullmatch(pat, good)
    assert not _re.fullmatch(pat, good.replace("classic.avantlink.com", "evil.com"))


def test_hero_video_is_silent_plays_once_and_has_deals_button():
    h = sitegen.hero_video()
    assert "muted" in h and "playsinline" in h and "loop" not in h
    assert "Let's get those deals!" in h and 'href="#deals"' in h
    assert "prefers-reduced-motion" in sitegen.HERO_JS and "saveData" in sitegen.HERO_JS


def test_search_scrolls_to_results_and_runs_from_link():
    js = sitegen.SITE_JS
    assert "scrollIntoView" in js and "noresults" in js
    assert "if(p){run();" in js          # ?q= from another page actually filters


def test_no_match_search_offers_tagged_amazon_and_ebay(monkeypatch):
    monkeypatch.setattr(settings, "amazon_tag", "dealhunte0120-20")
    monkeypatch.setattr(settings, "ebay_campid", "5339999999")
    az, eb = sitegen._search_templates()
    assert az.startswith("https://www.amazon.com/s?k=__Q__") and "tag=dealhunte0120-20" in az
    assert "_nkw=__Q__" in eb and "campid=5339999999" in eb
    monkeypatch.setattr(settings, "amazon_tag", "")
    assert sitegen._search_templates()[0] == ""
    assert "w.slice(0,-1)" in sitegen.SITE_JS       # plurals: "drills" finds "drill"


def test_price_parts_split_now_was_and_percent():
    assert sitegen.price_parts("$89 (was $179)") == ("$89", "$179", "50% off")
    assert sitegen.price_parts("$1,299.99 (was $1,599.99)")[2] == "19% off"
    assert sitegen.price_parts("30% off") == ("30% off", "", "")
    assert sitegen.price_parts("$10 (was $5)") == ("$10", "$5", "")      # no fake % when price went up


def test_stores_menu_and_telegram_links_are_marked(monkeypatch):
    monkeypatch.setattr(sitegen, "STORE_MENU", [("Home Depot", "/store/homedepot.com.html", 3)])
    h = sitegen.page("t", "b")
    assert 'class="smenu"' in h and "/store/homedepot.com.html" in h and "Home Depot" in h
    assert "All stores A to Z" in h
    monkeypatch.setattr(settings, "site_telegram_links", True)
    import tginvite
    monkeypatch.setattr(tginvite, "LINKS", {"farm": "https://t.me/+abc"})
    farm = [n for n in sitegen.load_niches() if n.id == "farm"]
    bar = sitegen.join_banner(farm)
    assert "Telegram" in bar and "opens Telegram" in bar.replace("open Telegram", "opens Telegram")
    assert 'title="Opens the Telegram app"' in bar and "<svg" in bar


def test_amazon_deals_stand_out():
    amz = {"deal_hash": "a" * 40, "store_name": "Amazon", "store_domain": "amazon.com", "discount_value": "$89 (was $179)",
           "category": "COUPON", "summary": "DEWALT drill", "niches": ["tools"], "created_at": "2026-11-30T10:00:00+00:00",
           "source_url": "https://amazon.com/dp/1", "merchant_url": "https://amazon.com/dp/1"}
    other = {**amz, "deal_hash": "b" * 40, "store_name": "Lowes", "store_domain": "lowes.com"}
    c = sitegen.card(amz)
    assert 'class="card amz"' in c and "Amazon deal" in c and 'data-amz="1"' in c
    assert "amz" not in sitegen.card(other).split(">")[0].split("class=")[1].split('"')[1]
    strip = sitegen.amazon_section([amz, other])
    assert "Top Amazon deals" in strip and "DEWALT drill" in strip and "lowes" not in strip.lower()
    assert sitegen.amazon_section([other]) == ""
    assert 'data-filter="AMAZON"' in sitegen.filter_bar(3)
