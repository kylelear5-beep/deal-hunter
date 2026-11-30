"""Central configuration: reads .env and sources.yaml once and exposes typed settings."""
from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, "") or default)
    except ValueError:
        return default


def _float(name: str, default: float) -> float:
    try:
        return float(os.getenv(name, "") or default)
    except ValueError:
        return default


def _str(name: str, default: str = "") -> str:
    """Blank values in .env count as 'not set'."""
    return (os.getenv(name) or "").strip() or default


def _json_dict(name: str) -> dict[str, str]:
    """AFFILIATE_TEMPLATES_JSON={"homedepot.com": "https://...{url}...", ...}"""
    raw = os.getenv(name, "").strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        logging.getLogger("config").warning("%s is not valid JSON; ignoring it", name)
        return {}
    if not isinstance(data, dict):
        return {}
    return {str(k).strip().lower().removeprefix("www."): str(v).strip()
            for k, v in data.items() if str(k).strip() and str(v).strip()}


def _list(name: str) -> list[str]:
    raw = os.getenv(name, "")
    return [p.strip() for p in raw.split(",") if p.strip()]


@dataclass
class Settings:
    # LLM
    llm_provider: str = _str("LLM_PROVIDER", "gemini").lower()
    gemini_api_key: str = _str("GEMINI_API_KEY", "")
    gemini_model: str = _str("GEMINI_MODEL", "gemini-3.5-flash-lite")
    openai_api_key: str = _str("OPENAI_API_KEY", "")
    openai_base_url: str = _str("OPENAI_BASE_URL", "")
    openai_model: str = _str("OPENAI_MODEL", "gpt-4o-mini")
    llm_max_rpm: int = _int("LLM_MAX_RPM", 10)
    # Backup AI (free Groq by default): reads more posts after Gemini's share is used up.
    # Switched off when GROQ_API_KEY is empty.
    # Deals email (Brevo). Off when BREVO_API_KEY is empty.
    brevo_api_key: str = _str("BREVO_API_KEY", "")
    email_from_name: str = _str("EMAIL_FROM_NAME", "Deal Hunter")
    # Deals emails come only from this address (never Kyle's personal Gmail).
    email_from: str = _str("EMAIL_FROM", "alertsdealhunter@gmail.com")
    email_hour: int = _int("EMAIL_HOUR", 7)          # New York time
    # One extra email on a sale day, on top of the daily one. The EVENTS list in
    # amazon_perks.py is the real switch: no sale listed, no blast. Set EVENT_BLAST=0
    # to stop it even while a sale is on.
    event_blast: bool = _bool("EVENT_BLAST", True)
    # Google Sheet web app that passes website sign-ups to Brevo (Deploy > Web app URL).
    signup_url: str = _str("SIGNUP_URL", "https://script.google.com/macros/s/"
                           "AKfycbz7R77qp8YYJRip5U4PRFdjQpSq4SX8b1UA-svu3pECSZjbBSnjOtUWD4L3Ht3ChVzh/exec")
    backup_api_key: str = _str("GROQ_API_KEY", "")
    backup_base_url: str = _str("BACKUP_AI_BASE_URL", "https://api.groq.com/openai/v1")
    # Tried in order; each Groq model has its own free daily limit, so the next one takes over
    # when a model is retired or used up.
    backup_models: list = field(default_factory=lambda: _list("BACKUP_AI_MODELS") or [
        "openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"])
    backup_max_rpm: int = _int("BACKUP_AI_MAX_RPM", 4)
    backup_max_chars: int = _int("BACKUP_AI_MAX_CHARS", 4000)
    backup_items_per_run: int = _int("BACKUP_AI_ITEMS_PER_RUN", 8)
    llm_max_chars: int = _int("LLM_MAX_CHARS", 12000)
    # Sovrn Commerce link shown in the site footer (needed for Sovrn's site review)
    sovrn_pick_url: str = _str("SOVRN_PICK_URL", "https://sovrn.co/aur26qj")
    # Most posts the AI reads in one run; the rest wait for the next run (free-tier friendly)
    max_ai_items_per_run: int = _int("MAX_AI_ITEMS_PER_RUN", 10)

    # Reddit (optional; public .json fallback is used without these)
    reddit_client_id: str = _str("REDDIT_CLIENT_ID", "")
    reddit_client_secret: str = _str("REDDIT_CLIENT_SECRET", "")
    reddit_user_agent: str = _str("REDDIT_USER_AGENT", "windows:deal-hunter:1.0 (personal use)")

    # Scraping
    proxies: list[str] = field(default_factory=lambda: _list("PROXIES"))
    min_delay: float = _float("SCRAPE_MIN_DELAY", 2.0)
    max_delay: float = _float("SCRAPE_MAX_DELAY", 5.0)
    max_retries: int = _int("SCRAPE_MAX_RETRIES", 4)
    respect_robots: bool = _bool("RESPECT_ROBOTS", True)
    headless: bool = _bool("HEADLESS", True)

    # Alerts
    discord_webhook_url: str = _str("DISCORD_WEBHOOK_URL", "")
    telegram_bot_token: str = _str("TELEGRAM_BOT_TOKEN", "")
    telegram_chat_id: str = _str("TELEGRAM_CHAT_ID", "")
    alert_min_dollars: float = _float("ALERT_MIN_DOLLARS", 50.0)
    alert_min_percent: float = _float("ALERT_MIN_PERCENT", 50.0)

    # Verifier
    verify_enabled: bool = _bool("VERIFY_ENABLED", True)
    verify_max_per_store_per_day: int = _int("VERIFY_MAX_PER_STORE_PER_DAY", 20)
    verify_delete_after_failures: int = _int("VERIFY_DELETE_AFTER_FAILURES", 2)

    # Affiliate links
    amazon_tag: str = _str("AMAZON_ASSOCIATE_TAG", "")
    # One Amazon tracking ID per channel, so Amazon's Tracking ID Report shows where sales come from.
    amazon_tag_web: str = _str("AMAZON_TAG_WEB", "dhweb00-20")
    amazon_tag_telegram: str = _str("AMAZON_TAG_TELEGRAM", "dhtelegram-20")
    amazon_tag_email: str = _str("AMAZON_TAG_EMAIL", "dhemail-20")
    ebay_campid: str = _str("EBAY_CAMPAIGN_ID", "")
    ebay_customid: str = _str("EBAY_CUSTOM_ID", "dealhunter")
    # Generic fallback, e.g. https://your.impact.link/c/123/456/789?u={url}&subId1={subid}
    affiliate_generic_template: str = _str("AFFILIATE_GENERIC_TEMPLATE", "")
    affiliate_templates: dict = field(
        default_factory=lambda: _json_dict("AFFILIATE_TEMPLATES_JSON"))
    # Only route these domains through the generic template (empty = every unmatched store)
    affiliate_generic_domains: list[str] = field(
        default_factory=lambda: [d.lower() for d in _list("AFFILIATE_GENERIC_DOMAINS")])
    affiliate_skip_in_extension: list[str] = field(
        default_factory=lambda: [d.lower() for d in _list("AFFILIATE_SKIP_IN_EXTENSION")])

    # Storage / API / loop
    db_path: str = _str("DB_PATH", str(BASE_DIR / "deals.db"))
    api_host: str = _str("API_HOST", "127.0.0.1")
    api_port: int = _int("API_PORT", 8000)
    master_api_key: str = _str("MASTER_API_KEY", "")
    free_per_day: int = _int("RATE_FREE_PER_DAY", 100)
    free_per_minute: int = _int("RATE_FREE_PER_MINUTE", 10)
    pro_per_day: int = _int("RATE_PRO_PER_DAY", 10000)
    pro_per_minute: int = _int("RATE_PRO_PER_MINUTE", 120)
    commercial_mode: bool = _bool("COMMERCIAL_MODE", False)
    cors_origins: list[str] = field(default_factory=lambda: _list("CORS_ORIGINS"))
    run_mode: str = _str("RUN_MODE", "all").lower()
    loop_minutes: int = _int("LOOP_MINUTES", 30)
    log_level: str = _str("LOG_LEVEL", "INFO").upper()

    # Autopilot (v3)
    personal_alerts: bool = _bool("PERSONAL_ALERTS", True)   # high-value deals to TELEGRAM_CHAT_ID
    public_base_url: str = _str("PUBLIC_BASE_URL", "").rstrip("/")  # e.g. https://farmdeals.example
    # false on GitHub Pages (no server to count clicks): links go straight to the store
    click_tracking: bool = _bool("CLICK_TRACKING", True)
    site_name: str = _str("SITE_NAME", "Deal Hunter")
    site_contact_email: str = _str("SITE_CONTACT_EMAIL", "")
    # Kyle (Nov 25 2026): Telegram join buttons yes; Discord links never; premium buttons off.
    site_telegram_links: bool = _bool("SITE_TELEGRAM_LINKS", True)
    site_channel_links: bool = _bool("SITE_CHANNEL_LINKS", False)    # premium buttons
    discord_invite_url: str = _str("DISCORD_INVITE_URL", "")      # public invite, NOT a webhook
    cloudflare_analytics_token: str = _str("CLOUDFLARE_ANALYTICS_TOKEN", "")
    goatcounter_site: str = _str("GOATCOUNTER_SITE", "")          # e.g. "farmmotodeals"
    timezone: str = _str("TIMEZONE", "America/New_York")
    free_delay_minutes: int = _int("FREE_DELAY_MINUTES", 60)
    paid_exclusive_price_errors: bool = _bool("PAID_EXCLUSIVE_PRICE_ERRORS", True)
    free_teasers: bool = _bool("FREE_TEASERS", True)
    digest_hour: int = _int("DIGEST_HOUR", 18)          # daily digest, local time
    weekly_top_day: int = _int("WEEKLY_TOP_DAY", 6)     # 0=Mon ... 6=Sun
    report_day: int = _int("REPORT_DAY", 0)             # owner report weekday (Monday)
    report_hour: int = _int("REPORT_HOUR", 9)
    backup_dir: str = _str("BACKUP_DIR", str(BASE_DIR / "backups"))
    backup_keep: int = _int("BACKUP_KEEP", 7)
    site_dir: str = _str("SITE_DIR", str(BASE_DIR / "site"))
    watchdog_no_deals_hours: int = _int("WATCHDOG_NO_DEALS_HOURS", 6)
    watchdog_repeat_hours: int = _int("WATCHDOG_REPEAT_HOURS", 6)


settings = Settings()


def load_sources(path: Path | None = None) -> dict:
    """Load sources.yaml (feeds, subreddits, websites). Missing file -> sensible defaults."""
    path = path or BASE_DIR / "sources.yaml"
    if not path.exists():
        return {"rss": [], "reddit": {"subreddits": [], "limit": 25}, "websites": [],
                "reveal_selectors": [], "commercial_safe_sources": []}
    with open(path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    data.setdefault("rss", [])
    data.setdefault("reddit", {})
    data["reddit"].setdefault("subreddits", [])
    data["reddit"].setdefault("limit", 25)
    data.setdefault("websites", [])
    data.setdefault("reveal_selectors", [])
    data["commercial_safe_sources"] = data.get("commercial_safe_sources") or []
    return data


def setup_logging() -> None:
    import sys

    # Windows consoles often can't print emoji/store names -> replace instead of erroring.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    log_dir = BASE_DIR / "logs"
    log_dir.mkdir(exist_ok=True)
    logging.basicConfig(
        level=getattr(logging, settings.log_level, logging.INFO),
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_dir / "deal_hunter.log", encoding="utf-8"),
        ],
    )
    # Third-party libraries are noisy at INFO.
    for noisy in ("httpx", "httpcore", "google_genai", "urllib3", "prawcore"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
