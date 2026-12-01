"""The background glow drifts slowly, and stops for people who ask for less motion."""
import sitegen


def test_glow_drifts_only_when_motion_is_allowed():
    css = open(sitegen.__file__, encoding="utf-8").read()
    assert "@keyframes glowdrift" in css
    assert "(prefers-reduced-motion:no-preference){body::before{animation:glowdrift" in css
    assert "bg-glow1" in css and "bg-glow2" in css and "bg-glow3" in css


def test_colour_is_on_the_page_itself():
    """Colour must not depend on the animated layer, so in-app browsers show it."""
    import sitegen
    assert "html{scroll-padding-top:150px;min-height:100%;background-color:var(--bg)" in sitegen.CSS
    assert "linear-gradient(180deg,var(--bg-glow1)" in sitegen.CSS
