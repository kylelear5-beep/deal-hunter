"""Old deals get re-tagged when the niche rules change."""
from niches import match_niches


async def test_old_junk_leaves_astro_and_real_gear_stays(db):
    rows = [("h1", "Roland FP-40 88-Key Digital Piano"),
            ("h2", "ZWO ASI533MC cooled camera astrophotography bundle"),
            ("h3", "Manfrotto telescope tripod with fluid head")]
    for h, summ in rows:
        await db.conn.execute(
            "INSERT INTO deals (deal_hash, store_name, store_domain, summary, discount_value, "
            "category, source_url, created_at, niches) VALUES (?,?,?,?,?,?,?,?,?)",
            (h, "Adorama", "adorama.com", summ, "", "PRICE_ERROR", "https://x.test",
             "2026-11-30T00:00:00+00:00", "astro"))
    await db.conn.commit()
    changed = await db.retag_niches(match_niches)
    cur = await db.conn.execute("SELECT deal_hash, niches FROM deals")
    got = {r["deal_hash"]: r["niches"] for r in await cur.fetchall()}
    assert "astro" not in got["h1"]
    assert "astro" in got["h2"] and "astro" in got["h3"]
    assert changed == 1
