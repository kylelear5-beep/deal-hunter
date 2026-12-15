"""Store link lookups: a browser failure says what went wrong, and a store page reached
mid-load is still used (Dec 15 check-up: 7 plain 'browser Error' fails)."""
import sys
import types

import linkresolve as lr


class PwError(Exception):
    pass


PwError.__name__ = "Error"


def test_browser_reason_is_short_and_has_no_address():
    exc = PwError("Page.goto: net::ERR_ABORTED at https://slickdeals.net/click?x=1\n"
                  "Call log:\n  - navigating to ...")
    why = lr.browser_reason(exc)
    assert why == "browser Error: net::ERR_ABORTED"
    assert "http" not in why
    assert lr.browser_reason(PwError("")) == "browser Error"
    assert len(lr.browser_reason(PwError("x" * 300))) < 80


def _fake_playwright(monkeypatch, script):
    """A tiny stand-in for Playwright. `script` maps a link to (url after load, error or None)."""
    class Page:
        url = "about:blank"

        async def goto(self, link, **kw):
            url, err = script[link]
            self.url = url
            if err:
                raise err

        async def wait_for_url(self, *a, **kw):
            return None

        async def evaluate(self, *a, **kw):
            return ""

    class Context:
        async def route(self, *a, **kw):
            return None

        async def new_page(self):
            return Page()

    class Browser:
        async def new_context(self, **kw):
            return Context()

        async def close(self):
            return None

    class PW:
        chromium = types.SimpleNamespace(launch=None)

        async def __aenter__(self):
            async def launch(**kw):
                return Browser()
            self.chromium = types.SimpleNamespace(launch=launch)
            return self

        async def __aexit__(self, *a):
            return False

    api = types.ModuleType("playwright.async_api")
    api.async_playwright = lambda: PW()
    monkeypatch.setitem(sys.modules, "playwright", types.ModuleType("playwright"))
    monkeypatch.setitem(sys.modules, "playwright.async_api", api)
    monkeypatch.setitem(sys.modules, "playwright_stealth", None)


async def test_store_page_reached_mid_load_is_kept(monkeypatch):
    a = "https://slickdeals.net/click?lno=1"
    b = "https://slickdeals.net/click?lno=2"
    c = "https://slickdeals.net/click?lno=3"
    _fake_playwright(monkeypatch, {
        a: ("https://www.walmart.com/ip/Thing/123", PwError("Page.goto: net::ERR_ABORTED")),
        b: ("https://slickdeals.net/click?lno=2", PwError("Page.goto: Timeout 15000ms exceeded.")),
        # failed before leaving: the page still shows the last store, which must not be reused
        c: ("https://www.walmart.com/ip/Thing/123", PwError("Page.goto: net::ERR_FAILED")),
    })
    out = await lr.browser_store_pages([a, c, b])
    assert out[a][0] and "walmart.com/ip/Thing/123" in out[a][0]
    assert out[b] == (None, "browser Error: Timeout 15000ms exceeded.")
    assert out[c][0] is None
