"""A 'was' price that isn't above the price now is not a discount."""
from alerts import drop_impossible_was, price_safe


def test_the_real_case_from_the_site():
    # VEVOR floor jack rendered as "$50.03 (was $50)"
    assert drop_impossible_was("$50.03 (was $50)") == "$50.03"


def test_equal_prices_are_not_a_discount():
    assert drop_impossible_was("$99 (was $99)") == "$99"


def test_a_real_discount_is_left_alone():
    assert drop_impossible_was("$62.50 (was $89)") == "$62.50 (was $89)"
    assert drop_impossible_was("$499 (was $1,099)") == "$499 (was $1,099)"


def test_commas_and_decimals_are_read_properly():
    assert drop_impossible_was("$1,200 (was $1,100)") == "$1,200"
    assert drop_impossible_was("$1,100 (was $1,200)") == "$1,100 (was $1,200)"


def test_text_with_no_was_is_untouched():
    for v in ("20% off", "", "Free shipping", "$39"):
        assert drop_impossible_was(v) == v


def test_it_never_returns_an_empty_price():
    # if stripping would leave nothing, keep what was there
    assert drop_impossible_was("was $5") == "was $5"


def test_price_safe_applies_it_to_a_non_amazon_deal():
    d = {"store_domain": "vevor.com", "discount_value": "$50.03 (was $50)",
         "summary": "VEVOR floor jack"}
    assert price_safe(d)["discount_value"] == "$50.03"


def test_price_safe_does_not_mutate_the_caller_s_deal():
    d = {"store_domain": "vevor.com", "discount_value": "$50.03 (was $50)"}
    price_safe(d)
    assert d["discount_value"] == "$50.03 (was $50)"


def test_a_was_clause_that_says_more_than_a_price_is_left_alone():
    """Half-stripping "(was $280+ value with port-in)" leaves gibberish."""
    v = "$280 total (was $280+ value with port-in)"
    assert drop_impossible_was(v) == v


def test_a_was_clause_at_the_end_without_brackets_still_works():
    assert drop_impossible_was("$50.03 was $50") == "$50.03"
    assert drop_impossible_was("$50.03 was $90") == "$50.03 was $90"
