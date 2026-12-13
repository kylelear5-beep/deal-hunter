"""Auto-generated public deals website (static HTML, rebuilt every hour).

Pages: / (home), /<niche>/ (one per niche), /store/<domain>.html, /about.html,
/privacy.html, /sitemap.xml, /robots.txt. Served by api.py from SITE_DIR.
"""
from __future__ import annotations

import html
import json
import logging
import os
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import urlparse

from affiliate import best_link, has_product_link, plain_url_for_extension, store_search
from alerts import CATEGORY_STYLE, DISCLOSURE, deal_label, price_safe, value_score
from config import settings
from niches import load_niches

log = logging.getLogger("sitegen")
e = html.escape

CSS = """
:root{color-scheme:light dark;
  --bg:#d6e0ff;--bg-glow1:rgba(37,99,235,.70);--bg-glow2:rgba(147,51,234,.60);--bg-glow3:rgba(255,153,0,.55);--surface:#fff;--surface-2:#f1f3f6;--text:#0b1220;--muted:#4a5568;--line:#dde1e7;
  --accent:#2563eb;--accent-h:#1d4ed8;--accent-text:#1d4ed8;--accent-soft:#e8efff;
  --save-bg:#fde68a;--save-text:#3b2500;--tg-bg:#e3f3fc;--tg-text:#0b4f72;
  --amz:#ff9900;--amz-ink:#131921;--amz-soft:#fff3df;--glow1:rgba(37,99,235,.22);--glow2:rgba(124,58,237,.18);--glow3:rgba(255,153,0,.16);
  --grid:rgba(11,18,32,.05);
  --c-moto:#7c3aed;--c-auto:#0891b2;--c-vintage:#a16207;--c-farm:#4d7c0f;--c-tools:#dc2626;--c-electronics:#2563eb;
  --c-astro:#4338ca;--c-other:#db2777;--shadow:0 1px 2px rgba(11,18,32,.06),0 8px 24px -12px rgba(11,18,32,.18);
  --font:"Atkinson Hyperlegible",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  --mono:"JetBrains Mono",ui-monospace,Consolas,"Courier New",monospace}
@media (prefers-color-scheme:dark){:root{
  --bg:#141c52;--bg-glow1:rgba(59,130,246,.95);--bg-glow2:rgba(168,85,247,.90);--bg-glow3:rgba(251,146,60,.70);--surface:#121826;--surface-2:#1a2233;--text:#e8edf5;--muted:#a3adbf;--line:#263045;
  --accent:#2563eb;--accent-h:#3b74f0;--accent-text:#8ab4ff;--accent-soft:#172442;
  --save-bg:#3a2a05;--save-text:#fcd34d;--tg-bg:#0f2a3a;--tg-text:#8fd3f5;
  --amz-soft:#2a1d07;--glow1:rgba(59,130,246,.28);--glow2:rgba(139,92,246,.24);--glow3:rgba(255,153,0,.14);--grid:rgba(255,255,255,.045);
  --c-moto:#a78bfa;--c-auto:#22d3ee;--c-vintage:#fbbf24;--c-farm:#a3e635;--c-tools:#f87171;--c-electronics:#60a5fa;
  --c-astro:#818cf8;--c-other:#f472b6;--shadow:0 1px 2px rgba(0,0,0,.4),0 10px 28px -14px rgba(0,0,0,.7)}}
*{box-sizing:border-box}
html{scroll-padding-top:150px;min-height:100%;background-color:var(--bg);
  background-image:linear-gradient(180deg,var(--bg-glow1) 0%,var(--bg-glow2) 50%,var(--bg-glow3) 100%)}
body{margin:0;background:transparent;color:var(--text);font:17px/1.55 var(--font);-webkit-font-smoothing:antialiased;position:relative}
body::before{content:"";position:fixed;inset:-18%;z-index:-1;pointer-events:none;
  background:radial-gradient(ellipse 90% 60% at 0% 0%,var(--bg-glow1),transparent 70%),
    radial-gradient(ellipse 90% 60% at 100% 35%,var(--bg-glow2),transparent 70%),
    radial-gradient(ellipse 100% 60% at 40% 100%,var(--bg-glow3),transparent 70%)}
@keyframes glowdrift{0%{transform:translate3d(-4%,-3%,0) rotate(0deg) scale(1)}50%{transform:translate3d(3%,4%,0) rotate(4deg) scale(1.08)}100%{transform:translate3d(5%,-3%,0) rotate(-3deg) scale(1.04)}}
@media (prefers-reduced-motion:no-preference){body::before{animation:glowdrift 40s ease-in-out infinite alternate;will-change:transform}}
a{color:var(--accent-text)}
:focus-visible{outline:3px solid var(--accent-text);outline-offset:2px;border-radius:8px}
.wrap{max-width:1200px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--surface) 88%,transparent);
  -webkit-backdrop-filter:saturate(1.4) blur(10px);backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line)}
.row1{display:flex;align-items:center;gap:10px;padding:10px 0}
.logo{display:flex;align-items:center;gap:9px;font-size:21px;font-weight:700;color:var(--text);
  text-decoration:none;white-space:nowrap;letter-spacing:-.01em}
.logo .mark{width:34px;height:34px;border-radius:9px;background:var(--accent);color:#fff;
  display:flex;align-items:center;justify-content:center}
.logo .mark svg{width:19px;height:19px}
.search{flex:1;display:flex;align-items:center;gap:8px;min-width:0;height:44px;padding:0 12px;
  border:1px solid var(--line);border-radius:12px;background:var(--surface-2);color:var(--muted)}
.search:focus-within{border-color:var(--accent-text);box-shadow:0 0 0 3px var(--accent-soft)}
.search svg{flex:none;width:18px;height:18px}
.search input{flex:1;min-width:0;border:0;background:transparent;font:inherit;font-size:17px;color:var(--text);outline:none}
.search input::placeholder{color:var(--muted)}
.hbtn{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 14px;border-radius:12px;
  font:700 15px var(--font);text-decoration:none;cursor:pointer;white-space:nowrap;
  border:1px solid var(--line);background:var(--surface);color:var(--text)}
.hbtn:hover{border-color:var(--accent-text)}
.hbtn.dark{background:var(--text);color:var(--bg);border-color:var(--text)}
.hbtn.green{background:var(--accent);color:#fff;border-color:var(--accent)}
.hbtn .n{background:var(--save-bg);color:var(--save-text);border-radius:999px;padding:0 8px;font-size:13px}
.smenu{position:relative}
.smenu>summary{list-style:none}.smenu>summary::-webkit-details-marker{display:none}
.smenu>summary .car{transition:transform .15s}.smenu[open]>summary .car{transform:rotate(180deg)}
.smenu-panel{position:absolute;right:0;top:calc(100% + 8px);width:340px;max-height:min(70vh,520px);display:flex;
  flex-direction:column;background:var(--surface);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);
  padding:10px;z-index:30}
.smenu-panel input{width:100%;height:42px;padding:0 12px;border:1px solid var(--line);border-radius:10px;
  background:var(--surface-2);color:var(--text);font:inherit}
.smenu-panel ul{list-style:none;margin:8px 0;padding:0;overflow:auto;flex:1}
.smenu-panel li a{display:flex;justify-content:space-between;gap:10px;padding:9px 10px;border-radius:8px;
  color:var(--text);text-decoration:none;font-weight:700}
.smenu-panel li a:hover{background:var(--surface-2)}
.smenu-panel li small{color:var(--muted);font-weight:700}
.smenu-panel .all{display:block;text-align:center;padding:10px;border-top:1px solid var(--line);font-weight:700;text-decoration:none}
nav.cats{display:flex;gap:8px;overflow-x:auto;padding:4px 0 12px;scrollbar-width:none}
nav.cats a{flex:none;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--surface);
  color:var(--text);font-weight:700;font-size:15px;text-decoration:none;white-space:nowrap}
nav.cats a:hover{border-color:var(--accent-text)}
nav.cats a.on{background:var(--text);color:var(--bg);border-color:var(--text)}
main.wrap{padding-top:20px;padding-bottom:10px}
h1{font-size:32px;line-height:1.15;margin:0 0 6px;letter-spacing:-.02em} h2{font-size:23px;line-height:1.25;margin:32px 0 12px;letter-spacing:-.01em}
.lead{color:var(--muted);font-size:18px;margin:0 0 14px;max-width:70ch}
.event{display:flex;align-items:center;justify-content:center;gap:8px;margin:0 0 16px;padding:11px 16px;border-radius:12px;
  background:var(--amz);color:var(--amz-ink);font-weight:700;text-decoration:none;box-shadow:0 6px 20px -10px var(--amz)}
.event:hover{background:#ffad33}
.hero{margin-bottom:18px}
.hero-row{display:flex;gap:24px;align-items:center}.hero-text{flex:1;min-width:0}
.hero-vid{flex:none;width:300px}
.hero-vid .frame{position:relative;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#000;box-shadow:var(--shadow)}
.hero-vid video{display:block;width:100%;height:auto;aspect-ratio:3/2}
.hero-vid .tag{position:absolute;left:8px;top:8px;background:rgba(11,15,23,.8);color:#fff;font-weight:700;
  font-size:13px;padding:3px 10px;border-radius:999px}
.hero-vid .replay{position:absolute;right:8px;bottom:8px;min-height:34px;padding:0 12px;border-radius:999px;
  border:0;background:rgba(11,15,23,.8);color:#fff;font:700 14px var(--font);cursor:pointer}
.hero-vid .go{display:none}
.stats{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 14px}
.stat{display:inline-flex;align-items:center;gap:6px;background:var(--surface);border:1px solid var(--line);border-radius:999px;
  padding:4px 12px;font-weight:700;font-size:14px}
.stat.live::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--accent-text)}
.tiles{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.tile{display:inline-flex;align-items:center;gap:8px;padding:8px 12px;background:var(--surface);border:1px solid var(--line);
  border-radius:12px;text-decoration:none;color:var(--text);font-weight:700;font-size:15px}
.tile:hover{border-color:var(--accent-text)}
.tile .em{font-size:18px} .tile small{color:var(--muted);font-weight:700;font-size:13px;margin-left:2px;font-family:var(--mono)}
.tile span span{display:inline}
.premium{display:inline-block;background:var(--save-bg);color:var(--save-text);font-weight:700;padding:10px 16px;
  border-radius:10px;text-decoration:none;margin:4px 6px 4px 0}
.channels{margin:32px 0 8px;padding:18px 20px;background:var(--surface);border:1px solid var(--line);border-radius:14px}
.channels h2{margin:0 0 4px}.channels .lead{margin-bottom:10px}
.join-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:8px 0}
.join-label{font-weight:700;font-size:14px;margin-right:2px}
.join-btn{display:inline-flex;align-items:center;gap:6px;background:var(--tg-bg);color:var(--tg-text);border:1px dashed var(--tg-text);
  font-weight:700;font-size:14px;padding:6px 12px;border-radius:10px;text-decoration:none}
.join-btn::after{content:"↗"}
.join-btn:hover{border-style:solid}
.tgnote{font-weight:400;color:var(--muted)}
.tgbox{margin:0 0 22px;padding:16px 18px;border-radius:16px;background:var(--tg-bg);border:2px solid #229ed9}
.tgbox .tg-head{display:flex;gap:12px;align-items:center}
.tgbox h2{margin:0;font-size:21px;color:var(--tg-text)}
.tgbox .tg-ic{flex:none;display:inline-flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:50%;
  background:#229ed9;color:#fff}.tgbox .tg-ic svg{width:22px;height:22px}
.tgbox .join-label{display:none}
.tgbox .join-btn{background:var(--surface);border-style:solid}
.filter-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:var(--surface);border:1px solid var(--line);
  border-radius:14px;padding:10px 12px;margin:0 0 14px;scroll-margin-top:150px}
.pill{font:700 15px var(--font);padding:7px 13px;border-radius:999px;cursor:pointer;
  border:1px solid var(--line);background:var(--surface);color:var(--text)}
.pill:hover{border-color:var(--accent-text)}
.pill.active{background:var(--accent);color:#fff;border-color:var(--accent)}
.filter-bar select{font:700 15px var(--font);padding:7px 10px;border-radius:10px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--text)}
.filter-count{margin-left:auto;color:var(--muted);font-weight:700;font-size:15px}
.signup{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:32px 0}
.signup h2{margin:0 0 2px;font-size:23px}
.signup .row{display:flex;gap:10px;flex-wrap:wrap}
.signup form>.q:first-child{margin-top:8px}
.signup input[type=email]{flex:1;min-width:220px;font:inherit;font-size:18px;padding:0 14px;min-height:50px;border:1px solid var(--line);
  border-radius:12px;background:var(--surface-2);color:var(--text)}
.signup .go{min-height:50px;padding:0 22px;border:0;border-radius:12px;background:var(--accent);
  color:#fff;font:700 18px var(--font);cursor:pointer}
.signup .go:hover{background:var(--accent-h)}
.signup details{margin-top:12px}
.signup summary{cursor:pointer;font-weight:700;color:var(--accent-text)}
.signup .q{font-weight:700;font-size:17px;margin:14px 0 6px}
.signup label{display:inline-flex;align-items:center;gap:8px;font-size:17px;min-height:40px;margin-right:16px}
.signup input[type=checkbox],.signup input[type=radio]{width:22px;height:22px;accent-color:var(--accent)}
.signup .done{border:2px solid var(--accent-text);border-radius:12px;padding:14px 16px;font-size:18px}
.signup .err{font-weight:700;color:var(--text);margin:8px 0 0}.signup .err:not(:empty)::before{content:"⚠ "}
.signup .hp{position:absolute;left:-9999px}
.featured{margin:0 0 22px}
.featured h2{margin:0 0 2px}
.featured .lead{margin-bottom:12px}
.mine{margin:0 0 22px}.mine h2{margin:0 0 6px}.mine .mine-top{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.mine .perks{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0}
.mine .perk{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:10px 14px;font-weight:700;
  text-decoration:none;color:var(--text)}
.mygrid,.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:14px}
.grid.list{grid-template-columns:1fr}
.card{display:flex;flex-direction:column;gap:8px;background:var(--surface);border:1px solid var(--line);
  border-radius:14px;padding:14px;transition:border-color .15s,box-shadow .15s}
.card:hover{border-color:color-mix(in srgb,var(--accent-text) 55%,var(--line));box-shadow:var(--shadow)}
.card-top{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:13px}
.chip{display:inline-flex;align-items:center;gap:4px;padding:2px 9px;border-radius:7px;font-weight:700;font-size:13px;text-decoration:none}
.chip.store{background:var(--text);color:var(--bg)}
.chip.store:hover{background:var(--accent);color:#fff}
.chip.type{background:var(--surface-2);color:var(--text);border:1px solid var(--line)}
.chip.ok{background:var(--accent-soft);color:var(--accent-text)}
.ago{margin-left:auto;color:var(--muted);font-weight:700}
.title{font-size:17px;font-weight:700;line-height:1.35;margin:2px 0 0}
.value{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px;font-size:24px;font-weight:700;letter-spacing:-.01em}
.value .was{font-size:16px;color:var(--muted);text-decoration:line-through;font-weight:700}
.value .off{font-size:14px;background:var(--save-bg);color:var(--save-text);padding:2px 8px;border-radius:7px;align-self:center}
.meta{color:var(--muted);font-size:14px}
.actions{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:auto;padding-top:10px;border-top:1px solid var(--line)}
button.copy{flex:1 1 100%;display:flex;justify-content:space-between;align-items:center;min-height:42px;padding:0 12px;
  border-radius:10px;border:1px dashed var(--accent-text);background:var(--accent-soft);color:var(--accent-text);
  font:700 16px var(--mono);letter-spacing:.04em;cursor:pointer}
button.share,button.save{min-height:40px;padding:0 11px;border-radius:10px;border:1px solid var(--line);background:var(--surface);
  color:var(--text);font:700 14px var(--font);cursor:pointer}
button.share:hover,button.save:hover{border-color:var(--accent-text)}
button.save.on{background:var(--save-bg);border-color:var(--save-bg);color:var(--save-text)}
.card.flash{outline:3px solid var(--accent-text);outline-offset:2px}
.btn{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:42px;padding:0 14px;border-radius:10px;white-space:nowrap;
  background:var(--accent);color:#fff;font-weight:700;font-size:16px;text-decoration:none}
.btn:hover{background:var(--accent-h)}
.empty{color:var(--muted);font-size:18px;background:var(--surface);border:1px solid var(--line);border-radius:14px;
  padding:24px;text-align:center}
.drawer{position:fixed;inset:0;z-index:40;background:rgba(5,8,14,.6);display:flex;justify-content:flex-end}
.drawer[hidden]{display:none}
.drawer .panel{background:var(--surface);width:min(420px,100%);height:100%;overflow:auto;padding:18px}
.noresults .srch{display:inline-block;margin:10px 10px 0 0;padding:10px 14px;border:1px solid var(--accent-text);border-radius:10px;font-weight:700;text-decoration:none}
.noresults{font-size:18px;font-weight:700;padding:14px 16px;border:1px dashed var(--line);border-radius:12px}
.drawer .item{border:1px solid var(--line);border-radius:12px;padding:10px;margin:10px 0}
ul.stores{list-style:none;padding:0;margin:14px 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}
ul.stores li a{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:12px 14px;background:var(--surface);
  border:1px solid var(--line);border-radius:12px;color:var(--text);font-weight:700;text-decoration:none}
ul.stores li a:hover{border-color:var(--accent-text)}
ul.stores small{color:var(--muted);font-family:var(--mono);font-size:13px;white-space:nowrap}
.findstore{width:100%;max-width:420px;height:46px;padding:0 14px;border:1px solid var(--line);border-radius:12px;
  background:var(--surface);color:var(--text);font:inherit}
footer{background:var(--surface);border-top:1px solid var(--line);margin-top:36px;padding:20px 0;color:var(--muted);font-size:15px}
/* hero: tech grid + soft colour glow */
.hero{position:relative;isolation:isolate;padding:24px 24px 20px;border-radius:20px;overflow:hidden;color:#fff;
  background:linear-gradient(125deg,#1d4ed8 0%,#6d28d9 55%,#be185d 100%);box-shadow:0 24px 60px -28px rgba(76,29,149,.8)}
.hero .lead{color:rgba(255,255,255,.92)}
.hero .stat{background:rgba(255,255,255,.16);border-color:rgba(255,255,255,.35);color:#fff}
a.stat{text-decoration:none}a.stat:hover{text-decoration:underline}
.hero .stat.live::before{background:#fde68a}
.hero .tile{background:rgba(255,255,255,.94);border-color:transparent;color:#0b1220}
.hero .tile small{color:#4a5568}
.hero-vid .frame{border-color:rgba(255,255,255,.4)}
.hero::before{content:"";position:absolute;inset:0;z-index:-2;
  background:radial-gradient(520px 260px at 8% 0%,rgba(96,165,250,.55),transparent 70%),
    radial-gradient(460px 260px at 75% 0%,rgba(244,114,182,.35),transparent 70%),
    radial-gradient(420px 240px at 100% 100%,rgba(255,153,0,.45),transparent 70%)}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;
  background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);
  background-size:28px 28px;-webkit-mask-image:linear-gradient(180deg,#000,transparent 85%);mask-image:linear-gradient(180deg,#000,transparent 85%)}
@media (prefers-reduced-motion:no-preference){.hero::before{animation:drift 18s ease-in-out infinite alternate}}
@keyframes drift{to{transform:translate3d(-3%,2%,0) scale(1.06)}}
.hero h1 .hl{color:#fde68a}
/* category colour */
.tile{position:relative;padding-left:10px}
.tile .em{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:9px;
  background:color-mix(in srgb,var(--cat,var(--accent)) 16%,transparent);border:1px solid color-mix(in srgb,var(--cat,var(--accent)) 40%,transparent)}
.tile:hover{border-color:var(--cat,var(--accent-text));box-shadow:0 0 0 3px color-mix(in srgb,var(--cat,var(--accent)) 18%,transparent)}
.card{position:relative;overflow:hidden}
.card::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cat,var(--line))}
/* Amazon deals stand out */
.card.amz{border:2px solid var(--amz);background:linear-gradient(180deg,var(--amz-soft),var(--surface) 55%)}
.card.amz::before{background:var(--amz)}
.card.amz .btn{background:var(--amz);color:var(--amz-ink)}
.card.amz .btn:hover{background:#ffad33}
.amzbadge{display:inline-flex;align-items:center;gap:5px;padding:2px 9px;border-radius:7px;background:var(--amz);color:var(--amz-ink);
  font-weight:700;font-size:13px}
.amz-strip{position:relative;isolation:isolate;overflow:hidden;margin:0 0 24px;padding:20px;border-radius:20px;
  background:#131921;color:#fff;border:2px solid var(--amz);
  box-shadow:0 0 0 6px rgba(255,153,0,.18),0 24px 60px -22px rgba(255,153,0,.75)}
.amz-strip::before{content:"";position:absolute;z-index:-1;right:-120px;top:-160px;width:460px;height:460px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,153,0,.55),transparent 65%)}
.amz-strip::after{content:"";position:absolute;z-index:-1;left:0;right:0;bottom:0;height:6px;
  background:linear-gradient(90deg,#ff9900,#ffd27a,#ff9900)}
.amz-strip .amz-head{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-bottom:12px}
.amz-strip h2{margin:0;display:flex;align-items:center;gap:10px;color:#fff;font-size:27px}
.amz-strip .lead{margin:0;color:#d5dbe3}
.amz-strip .amzbadge{font-size:15px;padding:4px 12px}
.amz-strip .all{margin-left:auto;display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:12px;
  background:var(--amz);color:#131921;font-weight:700;text-decoration:none}
.amz-strip .all:hover{background:#ffad33}
.amz-strip .card{color:var(--text)}
.amz-strip .row{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(280px,320px);gap:14px;overflow-x:auto;padding-bottom:6px;
  scroll-snap-type:x mandatory}
.amz-strip .row .card{scroll-snap-align:start}
.pill[data-filter=AMAZON]{border-color:var(--amz)}
.pill[data-filter=AMAZON].active{background:var(--amz);color:var(--amz-ink);border-color:var(--amz)}
@media (max-width:760px){.hero-vid{display:none}}
@media (max-width:640px){html{scroll-padding-top:200px}.filter-bar{scroll-margin-top:200px}
  .row1{flex-wrap:wrap}.search{order:3;flex-basis:100%}.hbtn .t{display:none}
  .smenu{position:static}.smenu-panel{left:12px;right:12px;width:auto;top:auto;margin-top:8px}
  h1{font-size:26px}.lead{font-size:17px}.filter-count{margin-left:0}
  .tiles{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 -16px;padding:0 16px}.tile{flex:none}
  .stats{margin-bottom:10px}.hero .lead{display:none}
  .tgbox{padding:12px 14px}.tgbox .meta{display:none}.tgbox h2{font-size:18px}.tgbox .tg-ic{width:34px;height:34px}
  .amz-strip{padding:16px}.amz-strip h2{font-size:22px}.amz-strip h2 .amzbadge{display:none}.amz-strip .all{margin-left:0}.event{padding:9px 12px;font-size:16px}
  .join-bar{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:8px -16px;padding:0 16px}
  .join-label{flex:none;max-width:150px;font-size:13px;line-height:1.3}.join-label .tgnote{display:block}.join-btn{flex:none}}
"""

SITE_JS = """<script>
(function(){
var LS='dh_watch_v1',watch={};
try{watch=JSON.parse(localStorage.getItem(LS)||'{}')||{}}catch(e){watch={}}
function keep(){try{localStorage.setItem(LS,JSON.stringify(watch))}catch(e){}}
var grid=document.querySelector('.grid'),cards=grid?[].slice.call(grid.querySelectorAll('.card')):[];
var q=document.getElementById('q'),bar=document.querySelector('.filter-bar'),mode='ALL';
var storeSel=bar&&bar.querySelector('[data-role=store]'),nicheSel=bar&&bar.querySelector('[data-role=niche]');
var sortSel=bar&&bar.querySelector('[data-role=sort]'),count=bar&&bar.querySelector('.filter-count');
if(storeSel){var st={};cards.forEach(function(c){st[c.dataset.store]=(st[c.dataset.store]||0)+1});
 Object.keys(st).sort(function(a,b){return a.localeCompare(b)}).forEach(function(s){
 var o=document.createElement('option');o.value=s;o.textContent=s+' ('+st[s]+')';storeSel.appendChild(o)})}
function words(t){return t.split(/\\s+/).filter(Boolean)}
function run(){var t=(q&&q.value||'').trim().toLowerCase(),n=0,s=storeSel&&storeSel.value,
 ni=nicheSel&&nicheSel.value;
 cards.forEach(function(c){var d=c.dataset,ok=
  (mode==='ALL'||(mode==='VERIFIED'?d.verified==='1':mode==='CODES'?d.code!=='':
   mode==='OPENBOX'?!!d.cond:mode==='AMAZON'?d.amz==='1':
   mode==='SAVED'?!!watch[d.hash]:d.cat===mode))&&(!s||d.store===s)&&
  (!ni||(','+d.niches+',').indexOf(','+ni+',')>-1)&&(!t||words(t).every(function(w){var x=d.text||'';return x.indexOf(w)>-1||
   (w.length>3&&w.slice(-1)==='s'&&x.indexOf(w.slice(0,-1))>-1)}));
  c.style.display=ok?'':'none';if(ok)n++});
 if(count)count.textContent=n+' shown';
 if(grid){var none=document.getElementById('noresults');if(!none){none=document.createElement('p');
  none.id='noresults';none.className='noresults';grid.parentNode.insertBefore(none,grid)}
  var raw=q.value.trim(),k=encodeURIComponent(raw),links='';
  if(t&&!n){[['az','Amazon'],['eb','eBay']].forEach(function(x){var tpl=q.dataset[x[0]];if(tpl)links+=
   ' <a class="srch" rel="sponsored nofollow" target="_blank" href="'+tpl.replace('__Q__',k)+'">Search '+x[1]+' for \u201c'+esc(raw)+'\u201d \u2197</a>'})}
  none.innerHTML=t&&!n?'No deals match \u201c'+esc(raw)+'\u201d right now.'+(links?'<br>'+links:' Try a shorter word, or check back soon.'):'';
  none.hidden=!(t&&!n)}}
function show(){if(!grid||!(q&&q.value.trim()))return;var top=(bar||grid).getBoundingClientRect().top;
 if(top>window.innerHeight*0.6||top<0)(bar||grid).scrollIntoView({behavior:'smooth',block:'start'})}
var qt;
function sort(){if(!grid||!sortSel)return;var v=sortSel.value;cards.sort(function(a,b){
 if(v==='store')return a.dataset.store.localeCompare(b.dataset.store);
 if(v==='codes')return (b.dataset.code?1:0)-(a.dataset.code?1:0)||(b.dataset.new>a.dataset.new?1:-1);
 return b.dataset.new>a.dataset.new?1:-1});cards.forEach(function(c){grid.appendChild(c)})}
if(bar){bar.addEventListener('click',function(ev){var p=ev.target.closest('.pill');if(p){
 bar.querySelectorAll('.pill').forEach(function(x){x.classList.remove('active')});p.classList.add('active');
 mode=p.dataset.filter;run()}var v=ev.target.closest('[data-view]');if(v&&grid){
 grid.classList.toggle('list',v.dataset.view==='list')}});
 [storeSel,nicheSel].forEach(function(x){x&&x.addEventListener('change',run)});
 sortSel&&sortSel.addEventListener('change',sort)}
if(q){var p=new URLSearchParams(location.search).get('q');if(p){q.value=p}
 q.addEventListener('input',function(){run();clearTimeout(qt);qt=setTimeout(show,900)});
 q.addEventListener('keydown',function(ev){if(ev.key!=='Enter')return;ev.preventDefault();
  if(!grid){location.href=q.dataset.home+'?q='+encodeURIComponent(q.value);return}
  clearTimeout(qt);run();show();q.blur()});
 if(p){run();setTimeout(show,300)}}
document.addEventListener('keydown',function(ev){var a=document.activeElement.tagName;
 if(ev.key==='/'&&q&&a!=='INPUT'&&a!=='SELECT'){ev.preventDefault();q.focus()}
 if(ev.key==='Escape')closeW()});
var wl=document.getElementById('wl'),wlList=document.getElementById('wl-list'),wlN=document.getElementById('wl-n');
function esc(s){var d=document.createElement('div');d.textContent=s||'';return d.innerHTML}
function paint(){var k=Object.keys(watch);if(wlN)wlN.textContent=k.length;
 cards.forEach(function(c){var b=c.querySelector('button.save'),on=!!watch[c.dataset.hash];
  if(b){b.classList.toggle('on',on);b.textContent=on?'\\u2605 Saved':'\\u2606 Save'}});
 if(wlList)wlList.innerHTML=k.length?k.map(function(h){var w=watch[h];return '<div class="item"><b>'+
  esc(w.s)+'</b> \\u2013 '+esc(w.v)+'<br>'+esc(w.t)+(w.c?'<br>Code: <b>'+esc(w.c)+'</b>':'')+
  '<br><a href="'+esc(w.l)+'" rel="nofollow sponsored" target="_blank">Get deal</a> \\u00b7 '+
  '<a href="#" data-unsave="'+esc(h)+'">Remove</a></div>'}).join(''):
  '<p class="meta">Nothing saved yet. Tap \\u2606 Save on any deal to keep it here (only on this device).</p>'}
function closeW(){if(wl)wl.hidden=true}
document.addEventListener('click',function(ev){
 var c=ev.target.closest('button.copy');if(c){var lab=c.dataset.label||c.textContent;c.dataset.label=lab;
  navigator.clipboard.writeText(c.dataset.code).then(function(){c.textContent='Copied \\u2713';
  setTimeout(function(){c.textContent=lab},1500)});return}
 var sh=ev.target.closest('button.share');if(sh){var url=new URL(sh.dataset.url,location.href).href,
  txt=sh.dataset.share+' - found on Deal Hunter';
  if(navigator.share){navigator.share({title:'Deal Hunter',text:txt,url:url}).catch(function(){});return}
  navigator.clipboard.writeText(txt+' '+url).then(function(){sh.textContent='Link copied \\u2713';
  setTimeout(function(){sh.textContent='\\u2197 Share'},1800)});return}
 var s=ev.target.closest('button.save');if(s){var cd=s.closest('.card').dataset;
  if(watch[cd.hash])delete watch[cd.hash];else watch[cd.hash]={t:cd.title,s:cd.store,v:cd.value,c:cd.code,l:cd.link};
  keep();paint();run();return}
 var u=ev.target.closest('[data-unsave]');if(u){ev.preventDefault();delete watch[u.dataset.unsave];keep();paint();run();return}
 if(ev.target.closest('#wl-open')){if(wl){paint();wl.hidden=false}return}
 if(ev.target.closest('#wl-close')||ev.target===wl)closeW()});
paint();run();
if(location.hash.indexOf('#d-')===0){var t=document.getElementById(location.hash.slice(1));
 if(t){t.classList.add('flash');t.scrollIntoView({block:'center'})}}
})();
</script>"""


def slug(domain: str) -> str:
    return re.sub(r"[^a-z0-9.-]", "-", domain.lower())


TG_ICON = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor">'
           '<path d="M21.4 3.6 2.9 10.7c-1.3.5-1.3 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.5'
           'l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.5c.3-1.3-.5-1.9-1.4-1.5ZM9.6 14.2l-.4 4 '
           '-1.4-4.5L18.6 7l-9 7.2Z"/></svg>')
LOGO_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0'
            'L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8Z"/><circle cx="8" cy="8" r="1.6" fill="currentColor"/></svg>')
SEARCH_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
              'stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' "
           "height='32' rx='8' fill='%232563eb'/%3E%3Cpath d='M25 17.5 17.5 25a2 2 0 0 1-2.8 0L7 17.3V7h10.3l7.7 7.7a2 2 0 0 1 0 2.8Z' "
           "fill='none' stroke='white' stroke-width='2.4' stroke-linejoin='round'/%3E%3Ccircle cx='12' cy='12' r='1.8' fill='white'/%3E%3C/svg%3E")
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700'
         '&family=JetBrains+Mono:wght@700&display=swap">')

# (name, page path, live deals) for the Stores menu. Filled by build_site before pages are written.
STORE_MENU: list[tuple[str, str, int]] = []

_WAS = re.compile(r"^\s*(\$[\d,]+(?:\.\d{1,2})?)\s*\(\s*was\s+(\$[\d,]+(?:\.\d{1,2})?)\s*\)\s*$", re.I)


def price_parts(value: str) -> tuple[str, str, str]:
    """'$89 (was $179)' -> ('$89', '$179', '50% off'). Anything else -> (value, '', '')."""
    m = _WAS.match(value or "")
    if not m:
        return value, "", ""
    now, was = (float(x[1:].replace(",", "")) for x in m.groups())
    pct = round((1 - now / was) * 100) if was > now > 0 else 0
    return m.group(1), m.group(2), (f"{pct}% off" if pct >= 1 else "")


def plural(n: int, word: str) -> str:
    return f"{n} {word}" + ("" if n == 1 else "s")


def stores_menu() -> str:
    """'Stores' dropdown in the top bar: find a store, click it to see its deals."""
    items = "".join(f'<li><a href="{u(rel)}"><span>{e(nm)}</span><small>{cnt}</small></a></li>'
                    for nm, rel, cnt in STORE_MENU)
    return ('<details class="smenu"><summary class="hbtn" aria-label="Stores">🏬<span class="t"> Stores</span>'
            '<span class="car" aria-hidden="true">▾</span></summary><div class="smenu-panel">'
            '<input type="search" data-findstore placeholder="Find a store" aria-label="Find a store">'
            f'<ul>{items}</ul><a class="all" href="{u("/stores/")}">All stores A to Z →</a></div></details>')


STORES_JS = """<script>
(function(){document.addEventListener('input',function(ev){var i=ev.target;if(!i.matches('[data-findstore]'))return;
 var t=i.value.trim().toLowerCase(),box=i.closest('.smenu-panel,.storepage')||document;
 box.querySelectorAll('li').forEach(function(li){li.hidden=t&&li.textContent.toLowerCase().indexOf(t)<0})});
var m=document.querySelector('.smenu');if(!m)return;
m.addEventListener('toggle',function(){if(m.open){var i=m.querySelector('input');i&&i.focus()}});
document.addEventListener('click',function(ev){if(m.open&&!m.contains(ev.target))m.open=false});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&m.open){m.open=false;m.querySelector('summary').focus()}});
})();
</script>"""


def base_path() -> str:
    """'' for a site at the root of its domain, '/deal-hunter' on GitHub project Pages."""
    return urlparse(settings.public_base_url).path.rstrip("/") if settings.public_base_url else ""


def u(path: str) -> str:
    """Site-internal link that also works when the site lives in a sub-folder."""
    return base_path() + path


CATS_JS = {"moto": "Motorcycle parts", "auto": "Car and truck parts", "vintage": "Vintage and classic parts",
           "farm": "Farm and ranch", "tools": "Tools", "electronics": "Tech", "astro": "Telescope and space",
           "other": "Home"}

PICKS_JS = """<script>
(function(){
var K='dh_picks_v1',p=null;
try{p=JSON.parse(localStorage.getItem(K)||'null')}catch(e){}
var qs=new URLSearchParams(location.search);
if(qs.get('for')){p=p||{};var add=qs.get('for').split(',');p.cats=(p.cats||[]).concat(add)
 .filter(function(x,i,a){return x&&a.indexOf(x)===i});
 if(qs.get('prime'))p.prime=qs.get('prime');if(qs.get('audio'))p.audio=qs.get('audio');
 try{localStorage.setItem(K,JSON.stringify(p))}catch(e){}}
var src=qs.get('src');try{if(src)sessionStorage.setItem('dh_src',src);src=sessionStorage.getItem('dh_src')}catch(e){}
var TW=document.body.dataset.tagWeb,TE=document.body.dataset.tagEmail;
if(src==='email'&&TW&&TE){var sw=function(u){return u.replace('tag='+TW,'tag='+TE).replace('customid=web-','customid=email-')};
 [].slice.call(document.querySelectorAll('a[href*="tag='+TW+'"],a[href*="customid=web-"]')).forEach(function(a){a.href=sw(a.href)});
 [].slice.call(document.querySelectorAll('[data-link]')).forEach(function(c){c.dataset.link=sw(c.dataset.link)})}
var box=document.getElementById('signup'),mine=document.getElementById('mine');
function showMine(){if(!mine||!p||!p.cats||!p.cats.length)return;
 var all=p.cats.indexOf('all')>-1,g=document.querySelector('.grid'),mg=mine.querySelector('.mygrid');
 if(!g||!mg)return;mg.innerHTML='';
 var cs=[].slice.call(g.querySelectorAll('.card')).filter(function(c){return all||
  c.dataset.niches.split(',').some(function(n){return p.cats.indexOf(n)>-1})});
 cs.sort(function(a,b){return parseFloat(b.dataset.pay||0)-parseFloat(a.dataset.pay||0)});
 cs.slice(0,9).forEach(function(c){var x=c.cloneNode(true);x.removeAttribute('id');mg.appendChild(x)});
 mine.querySelectorAll('[data-show]').forEach(function(a){var w=a.dataset.show;
  a.hidden=!((w==='noprime'&&p.prime==='no')||(w==='prime'&&p.prime==='yes')||(w==='audio'&&p.audio==='yes'))});
 mine.hidden=!cs.length;if(box&&cs.length)box.hidden=true}
showMine();
document.addEventListener('click',function(ev){if(ev.target.closest('[data-repick]')&&box){
 ev.preventDefault();box.hidden=false;box.scrollIntoView({block:'start'})}});
if(!box)return;var f=box.querySelector('form');
f&&f.addEventListener('submit',function(ev){ev.preventDefault();
 var err=box.querySelector('.err'),em=f.email.value.trim();
 if(!/^[^@\\s]+@[^@\\s]+\\.[a-z]{2,}$/i.test(em)){err.textContent='Enter your email first.';f.email.focus();return}
 err.textContent='';
 var cats=[].slice.call(f.querySelectorAll('[name=cat]:checked')).map(function(x){return x.value});
 var d={email:em,cats:cats.join(','),prime:(f.querySelector('[name=prime]:checked')||{}).value||'',
  audio:(f.querySelector('[name=audio]:checked')||{}).value||'',
  freq:(f.querySelector('[name=freq]:checked')||{}).value||'daily',website:f.website.value};
 p={cats:cats.length?cats:['all'],prime:d.prime,audio:d.audio};
 try{localStorage.setItem(K,JSON.stringify(p))}catch(e){}
 var url=box.dataset.url,btn=f.querySelector('.go');btn.disabled=true;btn.textContent='Signing you up\\u2026';
 function done(){f.hidden=true;box.querySelector('.done').hidden=false;showMine();if(mine&&!mine.hidden)box.hidden=false}
 if(!url){done();return}
 fetch(url,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain'},body:JSON.stringify(d)})
  .then(done,function(){btn.disabled=false;btn.textContent='Send me deals';
   err.textContent='That did not go through. Check your connection and try again.'})});
})();
</script>"""


def signup_box() -> str:
    """Email sign-up: 5 quick questions. Sent to the Sheet web app, which adds the person to Brevo."""
    cats = "".join(f'<label><input type="checkbox" name="cat" value="{k}"> {e(v)}</label>'
                   for k, v in CATS_JS.items())
    def yn(name):
        return (f'<label><input type="radio" name="{name}" value="yes"> Yes</label>'
                f'<label><input type="radio" name="{name}" value="no"> No</label>')
    return (f'<section class="signup" id="signup" data-url="{e(settings.signup_url, quote=True)}">'
            '<h2>Get deals in your inbox</h2>'
            '<p class="meta" style="font-size:17px">Free. Only the deals you care about.</p>'
            '<form novalidate><div class="q">1. Your email</div><div class="row">'
            '<input type="email" name="email" autocomplete="email" placeholder="you@email.com" '
            'aria-label="Your email">'
            '<button class="go" type="submit">Send me deals</button></div>'
            '<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
            '<p class="err" role="alert"></p>'
            '<details><summary>Pick which deals you get (optional)</summary>'
            f'<div class="q">2. What deals do you want?</div><div>{cats}'
            '<label><input type="checkbox" name="cat" value="all"> Everything</label></div>'
            f'<div class="q">3. Do you have Amazon Prime?</div><div>{yn("prime")}</div>'
            f'<div class="q">4. Do you listen to audiobooks?</div><div>{yn("audio")}</div>'
            '<div class="q">5. How often?</div><div>'
            '<label><input type="radio" name="freq" value="daily" checked> Every day</label>'
            '<label><input type="radio" name="freq" value="weekly"> Once a week</label></div></details>'
            '<p class="meta">No spam from us. Unsubscribe with one tap.</p></form>'
            '<div class="done" hidden><p style="margin:0 0 8px;font-size:22px;font-weight:800">✅ You\'re in!</p>'
            f'<p style="margin:0 0 8px">Your first deals arrive at {settings.email_hour} AM.</p>'
            '<p style="margin:0">🔍 Don\'t see us? Check your spam folder. Our deals are so good, '
            'your inbox thinks they\'re too good to be true. Tap "Not spam" and we\'ll behave.</p></div>'
            '</section>')


def hero_video() -> str:
    """Short silent clip from the Deal Hunter video. Plays once (no sound), then stops on its
    last frame. Skipped for people who ask for less motion or save data."""
    if not (Path(__file__).resolve().parent / "static" / "hero.mp4").is_file():
        return ""
    return ('<div class="hero-vid"><div class="frame">'
            f'<video id="hv" muted playsinline preload="none" poster="{u("/hero-poster.jpg")}" '
            f'data-src="{u("/hero.mp4")}" aria-label="Short clip: a happy Deal Hunter user and his dog"></video>'
            '<span class="tag">Me using Deal Hunter 😎</span>'
            '<button class="replay" type="button" hidden aria-label="Play the clip again">↻ Again</button></div>'
            '<a class="go" href="#deals">Let\'s get those deals! ↓</a></div>')


HERO_JS = """<script>
(function(){var v=document.getElementById('hv');if(!v)return;var b=v.parentNode.querySelector('.replay');
var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,
 slow=navigator.connection&&navigator.connection.saveData;
function play(){if(!v.src)v.src=v.dataset.src;v.currentTime=0;b.hidden=true;var p=v.play();
 if(p&&p.catch)p.catch(function(){b.hidden=false})}
v.addEventListener('ended',function(){b.hidden=false});b.addEventListener('click',play);
if(calm||slow){b.hidden=false;return}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){
 io.disconnect();play()}},{threshold:.5});io.observe(v)}else play()})();
</script>"""


def my_deals_section() -> str:
    """'Your deals': filled in the browser from the visitor's saved picks. Best-paying first."""
    from amazon_perks import perk_links
    want = {"Try Amazon Prime free": "noprime", "Prime Exclusive deals": "prime",
            "Try Audible free": "audio"}
    perks = "".join(f'<a class="perk" data-show="{want[t]}" hidden href="{e(link, quote=True)}" '
                    f'rel="sponsored nofollow" target="_blank">{e(em)} {e(t)} ↗</a>'
                    for em, t, _, link in perk_links() if t in want)
    return ('<section class="mine" id="mine" hidden><div class="mine-top"><h2>⭐ Your deals</h2>'
            '<a href="#signup" data-repick class="meta">Change my picks</a></div>'
            f'<div class="perks">{perks}</div><div class="mygrid"></div></section>')


def _search_templates() -> tuple[str, str]:
    """Affiliate search links for a search with no deals ('__Q__' = the words typed).
    Amazon only with a Store ID, eBay only with a campaign ID; empty otherwise."""
    from affiliate import build_affiliate_url
    az = build_affiliate_url("https://www.amazon.com/s?k=__Q__") if settings.amazon_tag else ""
    eb = build_affiliate_url("https://www.ebay.com/sch/i.html?_nkw=__Q__") if settings.ebay_campid else ""
    return (az if "tag=" in az else ""), (eb if "campid=" in eb else "")


def go_link(deal: dict) -> str:
    if settings.click_tracking:
        return u(f"/go/{deal['deal_hash'][:12]}?c=web")
    return best_link(deal)


def _found(iso: str | None) -> str:
    try:
        dt = datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
        return dt.strftime("%b %d").replace(" 0", " ")
    except (ValueError, TypeError):
        return ""


def _pay(deal: dict) -> float:
    """How good the deal is, weighted by how much the click pays (Amazon first, then eBay)."""
    from emailer import payout_score
    try:
        return payout_score(deal)
    except Exception:  # never let ranking break the page
        return 0.0


# The featured strip is only ever these four: motorcycle, auto, vintage and tools.
# Anything else, however good the price, belongs further down the page.
EVENT_NICHES = {"moto": 2.0, "auto": 2.0, "vintage": 2.0, "tools": 1.6}
EVENT_NICHE_BOOST = EVENT_NICHES  # kept: other code and tests read this name


def _niches(deal: dict) -> list[str]:
    """Niches of a deal. The database keeps them comma-joined, memory keeps a list."""
    ns = deal.get("niches") or []
    if isinstance(ns, str):
        ns = ns.split(",")
    return [n for n in ns if n]


# Keywords like "helmet" and "harley" catch things that are plainly not parts:
# an NFL helmet stand, a Harley Quinn model kit. This is a blocklist, so it only
# ever catches what is listed; it guards the featured strip, not the whole site.
NOT_A_PART = re.compile(
    r"(?<![a-z0-9])("
    r"harley quinn|model kit|funko|lego|playhouse|costume|"
    r"echo dot|alexa|nfl|nba|mlb|jersey|"
    r"refrigerator|freezer|dishwasher|patio furniture|mattress"
    r")(?![a-z0-9])", re.I)


def is_event_niche(deal: dict) -> bool:
    """True only for the four niches the strip is for, and only when the product
    itself looks like one of them.

    A deal is tagged with a niche when its *store* is in that niche, so every
    Lowe's item counts as tools, fridges and patio furniture included. That is
    right for the category pages and wrong at the top of a parts site, so a
    featured pick has to match the niche's own keywords as well.
    """
    ids = [n for n in _niches(deal) if n in EVENT_NICHES]
    if not ids:
        return False
    text = f"{deal.get('summary') or ''} {deal.get('store_name') or ''}"
    if NOT_A_PART.search(text):
        return False
    for niche in load_niches():
        if niche.id in ids and niche._pattern and niche._pattern.search(text):
            return True
    return False


def event_pick_score(deal: dict) -> float:
    """What a deal is worth in the featured strip: payout, tilted to Kyle's niches."""
    boost = max([EVENT_NICHES.get(n, 1.0) for n in _niches(deal)] or [1.0])
    return _pay(deal) * boost


def event_picks(deals: list[dict], n: int = 8) -> list[dict]:
    """The deals to feature while a sale runs. Empty on every other day.

    Motorcycle, auto, vintage and tools only. A fridge at half price is a fine
    deal and still has no business at the top of a parts site.

    At most one per store, or a single shop's doorbuster list fills the whole strip.
    Two shops carrying the same item can still both appear: matching that reliably
    needs more than the title, and a loose match would hide good deals.
    """
    from amazon_perks import active_event_name
    if not active_event_name():
        return []
    out: list[dict] = []
    stores: set[str] = set()
    for d in sorted((x for x in deals if is_event_niche(x)),
                    key=event_pick_score, reverse=True):
        dom = (d.get("store_domain") or "").lower()
        if dom and dom in stores:
            continue
        stores.add(dom)
        out.append(d)
        if len(out) >= n:
            break
    return out


def featured_section(deals: list[dict]) -> str:
    """Featured strip for a sale day. Renders nothing when no sale is on."""
    from amazon_perks import active_event_name
    name = active_event_name()
    picks = event_picks(deals)
    if not name or not picks:
        return ""
    return (f'<section class="featured"><h2>⚡ {e(name)} picks</h2>'
            f"<p class='lead'>The best of today's sales, parts and tools first. "
            f"This list goes when {e(name)} does.</p>"
            f"{deal_grid(picks)}</section>")


def _is_amazon(deal: dict) -> bool:
    dom = str(deal.get("store_domain") or "").lower()
    return dom == "amazon.com" or dom.endswith(".amazon.com")


def amazon_section(deals: list[dict], n: int = 10) -> str:
    """'Top Amazon deals' strip near the top of the home page. Nothing when there are none."""
    picks = [d for d in deals if _is_amazon(d)]
    if not picks:
        return ""
    picks = sorted(picks, key=value_score, reverse=True)[:n]
    return ('<section class="amz-strip" aria-labelledby="amz-h"><div class="amz-head"><div>'
            '<h2 id="amz-h"><span class="amzbadge">★ Amazon</span>Top Amazon deals</h2>'
            f'<p class="lead">{plural(len(picks), "hand-picked Amazon deal")} right now. Swipe for more.</p></div>'
            f'<a class="all" href="{u("/store/amazon.com.html")}">See all Amazon deals →</a></div>'
            '<div class="row">' + "".join(card(d) for d in picks) + "</div></section>")


def _store_label(deal: dict) -> str:
    """Same store name as the Stores menu ('The Home Depot', not 'Homedepot')."""
    try:
        import seo
        return seo.store_name(deal["store_domain"], deal["store_name"]) or deal["store_name"]
    except Exception:  # noqa: BLE001 - a name lookup must never break a card
        return deal["store_name"]


def _value_html(value: str) -> str:
    now, was, off = price_parts(value)
    return (f'<div class="value">{e(now)}'
            + (f'<s class="was" aria-label="was {e(was, quote=True)}">{e(was)}</s>' if was else "")
            + (f'<span class="off">{e(off)}</span>' if off else "") + "</div>")


def card(deal: dict) -> str:
    """One deal card. Only real data: store, what, the discount, code, dates, link."""
    deal = price_safe(deal)
    label, _ = deal_label(deal)
    verified = bool(deal.get("is_verified"))
    code = deal.get("promo_code") or ""
    title = deal.get("summary") or f"{deal['store_name']} deal"
    search_text = " ".join(str(deal.get(k) or "") for k in
                           ("store_name", "store_domain", "summary", "discount_value",
                            "promo_code")).lower()
    link = go_link(deal)
    attrs = {"data-cat": str(deal["category"]), "data-verified": "1" if verified else "0",
             "data-text": search_text, "data-store": deal["store_name"],
             "data-niches": ",".join(deal.get("niches") or []), "data-code": code,
             "data-cond": deal.get("condition") or "",
             "data-hash": deal["deal_hash"][:16], "data-new": str(deal.get("created_at") or ""),
             "data-title": title, "data-value": deal["discount_value"], "data-link": link,
             "data-pay": f"{_pay(deal):.2f}", "data-amz": "1" if _is_amazon(deal) else ""}
    attr = " ".join(f'{k}="{e(v, quote=True)}"' for k, v in attrs.items())
    store_url = u("/store/" + slug(deal["store_domain"]) + ".html")
    anchor = "d-" + deal["deal_hash"][:12]
    share_rel = "/store/" + slug(deal["store_domain"]) + ".html#" + anchor
    share_url = (settings.public_base_url.rstrip("/") + share_rel) if settings.public_base_url \
        else u(share_rel)
    share_text = f"{deal['store_name']}: {title} ({deal['discount_value']})"
    amz = _is_amazon(deal)
    cat = (deal.get("niches") or [""])
    cat = cat[0] if isinstance(cat, list) and cat else (str(cat).split(",")[0] if cat else "")
    style = f' style="--cat:var(--c-{e(cat, quote=True)})"' if cat else ""
    parts = [f'<article id="{anchor}" class="card{" verified" if verified else ""}{" amz" if amz else ""}"{style} {attr}>',
             '<div class="card-top">',
             '<span class="amzbadge">★ Amazon deal</span>' if amz else "",
             f'<a class="chip store" href="{store_url}">{e(_store_label(deal))}</a>',
             f'<span class="chip type">{e(label.title())}</span>',
             '<span class="chip ok">✔ Verified at checkout</span>' if verified else "",
             f'<span class="ago">Found {e(_found(deal.get("created_at")))}</span></div>',
             f'<h3 class="title">{e(title)}</h3>',
             _value_html(deal["discount_value"])]
    if deal.get("expiration_date"):
        parts.append(f'<div class="meta">Ends {e(str(deal["expiration_date"]))}</div>')
    search = None if has_product_link(deal) else store_search(deal)
    if search:
        parts.append(f'<div class="meta">Search {e(search[0])} for this item</div>')
    elif not has_product_link(deal) and not settings.click_tracking:
        host = urlparse(link).netloc.removeprefix("www.")
        if host and host != deal["store_domain"]:
            parts.append(f'<div class="meta">Opens the deal post on {e(host)}</div>')
    parts.append('<div class="actions">')
    if code:
        parts.append(f'<button class="copy" data-code="{e(code, quote=True)}" '
                     f'title="Copy code">{e(code)} ⧉</button>')
    parts.append(f'<button class="share" type="button" data-url="{e(share_url, quote=True)}" '
                 f'data-share="{e(share_text, quote=True)}" title="Share this deal">↗ Share</button>')
    parts.append('<button class="save" type="button">☆ Save</button>'
                 f'<a class="btn" href="{e(link, quote=True)}" rel="nofollow sponsored" '
                 f'target="_blank">{"Search " + e(search[0]) if search else "Get deal"} ↗</a>'
                 '</div></article>')
    return "".join(parts)


def social_head(title: str, description: str, path: str = "") -> str:
    """Open Graph and Twitter tags, so a shared link shows a card, not bare text.

    Without these, every link posted to Facebook, Telegram, Discord, iMessage or a
    TikTok bio renders as naked text and almost nobody clicks it.
    """
    base = settings.public_base_url.rstrip("/")
    img = f"{base}/og.png" if base else u("/og.png")
    desc = description or title
    tags = [f'<meta property="og:title" content="{e(title, quote=True)}">',
            f'<meta property="og:description" content="{e(desc, quote=True)}">',
            f'<meta property="og:site_name" content="{e(settings.site_name, quote=True)}">',
            '<meta property="og:type" content="website">',
            f'<meta property="og:image" content="{e(img, quote=True)}">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta property="og:image:alt" content="{e(settings.site_name, quote=True)} '
            '- stop paying full price">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{e(title, quote=True)}">',
            f'<meta name="twitter:description" content="{e(desc, quote=True)}">',
            f'<meta name="twitter:image" content="{e(img, quote=True)}">']
    if path and base:
        full = base + ("" if path.startswith("/") else "/") + path
        tags.append(f'<meta property="og:url" content="{e(full, quote=True)}">')
        tags.append(f'<link rel="canonical" href="{e(full, quote=True)}">')
    return "".join(tags)


def page(title: str, body: str, description: str = "", extra_head: str = "",
         active: str = "", search: bool = True, path: str = "") -> str:
    niches = load_niches()
    nav = "".join(f'<a href="{u("/" + n.id + "/")}"{" class=on" if n.id == active else ""}>'
                  f'{e(n.emoji)} {e(n.name.replace(" Deals", ""))}</a>' for n in niches)
    nav += (f'<a href="{u("/codes/")}"{" class=on" if active == "codes" else ""}>'
            '🏷️ Codes</a>')
    nav += (f'<a href="{u("/open-box/")}"{" class=on" if active == "open-box" else ""}>'
            '📦 Open Box</a>')
    nav += (f'<a href="{u("/free-trials/")}"{" class=on" if active == "free-trials" else ""}>'
            '🎁 Free trials</a>')
    from amazon_perks import shortcut_links
    nav += "".join(f'<a href="{e(link, quote=True)}" rel="sponsored nofollow" target="_blank">'
                   f'{e(t.replace("Amazon ", ""))}</a>' for t, link in shortcut_links())
    home_on = ' class=on' if active == "home" else ""
    pick = ""
    if settings.sovrn_pick_url.startswith("https://sovrn.co/"):
        pick = (f' · <a href="{e(settings.sovrn_pick_url, quote=True)}" rel="sponsored nofollow" '
                'target="_blank">Today\'s pick: DeWalt drills at Walmart</a>')
    share = ""
    if False:  # no Discord links on the website (Kyle's rule)
        share = (f'<a class="hbtn green" href="{e(settings.discord_invite_url, quote=True)}" '
                 'target="_blank" rel="noopener">＋<span class="t"> Share a deal</span></a>')
    az_tpl, eb_tpl = _search_templates()
    search_box = (f'<label class="search">{SEARCH_SVG}<input id="q" type="search" data-home="{u("/")}" '
                  f'data-az="{e(az_tpl, quote=True)}" data-eb="{e(eb_tpl, quote=True)}" '
                  'placeholder="Search stores, items or codes (press /)" '
                  'aria-label="Search deals"></label>') if search else '<div style="flex:1"></div>'
    year = datetime.now().year
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description or title, quote=True)}">
{social_head(title, description, path)}{extra_head}
<link rel="alternate" type="application/rss+xml" title="{e(settings.site_name)} RSS" href="{u('/rss.xml')}">
<link rel="icon" href="{FAVICON}">{FONTS}<meta name="theme-color" content="#2563eb">
<style>{CSS}</style>{analytics_html()}</head><body data-tag-web="{e(settings.amazon_tag_web, quote=True)}" data-tag-email="{e(settings.amazon_tag_email, quote=True)}">
<header class="top"><div class="wrap"><div class="row1">
<a class="logo" href="{u("/")}"><span class="mark">{LOGO_SVG}</span><span>{e(settings.site_name)}</span></a>
{search_box}{share}{stores_menu()}
<button class="hbtn dark" id="wl-open" type="button">☆<span class="t"> Watchlist</span> <span class="n" id="wl-n">0</span></button>
</div><nav class="cats" aria-label="Categories"><a href="{u("/")}"{home_on}>🏠 All deals</a>{nav}</nav></div></header>
<main class="wrap">{event_banner()}{body}</main>
<div class="drawer" id="wl" hidden><div class="panel"><div style="display:flex;justify-content:space-between;align-items:center">
<h2 style="margin:0">☆ Watchlist</h2><button class="save" id="wl-close" type="button">Close ✕</button></div>
<p class="meta">Saved on this device only. Prices and codes can change, so check before you buy.</p>
<div id="wl-list"></div></div></div>
<footer><div class="wrap">{e(DISCLOSURE)} ·
<a href="{u("/guides/")}">Buying guides</a> · <a href="{u("/stores/")}">All stores</a> · <a href="{u("/about.html")}">About &amp; disclosure</a> · <a href="{u("/privacy.html")}">Privacy</a> · <a href="{u("/rss.xml")}">RSS feed</a>{pick}
<br>© {year} {e(settings.site_name)}. Deals change fast; check the price before you buy.
</div></footer>{SITE_JS}{PICKS_JS}{STORES_JS}{HERO_JS if 'id="hv"' in body else ""}</body></html>"""


def event_banner() -> str:
    """Amazon sale banner (e.g. Black Friday) while the event is on; nothing otherwise."""
    from amazon_perks import active_events
    return "".join(
        f'<a class="event" href="{e(link, quote=True)}" rel="sponsored nofollow" '
        f'target="_blank">{e(t)} ↗</a>'
        for t, link in active_events())


def verification_meta() -> str:
    """Ownership tags (Impact, Pinterest, ...) from site_meta/verification.txt. Only <meta> tags."""
    f = Path(__file__).resolve().parent / "site_meta" / "verification.txt"
    if not f.is_file():
        return ""
    avant = (r'<script type="text/javascript" src="https?://classic\.avantlink\.com/'
             r'affiliate_app_confirm\.php\?mode=js&(?:amp;)?authResponse=[0-9a-f]{20,64}"></script>')
    tags = [ln.strip() for ln in f.read_text(encoding="utf-8").splitlines()
            if re.fullmatch(r"<meta\s[^<>]*>", ln.strip()) or re.fullmatch(avant, ln.strip())]
    return "".join(tags)


def analytics_html() -> str:
    """Optional free, cookie-less visitor counts (Cloudflare Web Analytics or GoatCounter)."""
    parts = []
    if settings.cloudflare_analytics_token:
        tok = json.dumps({"token": settings.cloudflare_analytics_token})
        parts.append("<script defer src='https://static.cloudflareinsights.com/beacon.min.js' "
                     f"data-cf-beacon='{e(tok, quote=True)}'></script>")
    site = re.sub(r"[^a-zA-Z0-9-]", "", settings.goatcounter_site)
    if site:
        parts.append(f'<script data-goatcounter="https://{site}.goatcounter.com/count" '
                     'async src="https://gc.zgo.at/count.js"></script>')
    return "".join(parts)


def join_banner(niches: list) -> str:
    """Telegram join buttons (free channels). Never Discord (Kyle's rule)."""
    if not settings.site_telegram_links:
        return ""
    from tginvite import LINKS
    links = []
    single = len(niches) == 1
    for n in niches:
        link = LINKS.get(n.id, "")
        if not link:
            tg = n.telegram_chat("free")
            link = f"https://t.me/{tg[1:]}" if tg.startswith("@") else ""
        if link:
            text = (f"Join {e(n.name)} on Telegram" if single
                    else f"{e(n.name.replace(' Deals', ''))} · Telegram")
            links.append(f'<a class="join-btn" href="{e(link, quote=True)}" target="_blank" rel="noopener" '
                         f'title="Opens the Telegram app">{TG_ICON}{text}</a>')
    if not links:
        return ""
    label = ('<span class="join-label">Free alerts in the Telegram app '
             '<span class="tgnote">(these links open Telegram, not this site)</span></span>')
    return '<div class="join-bar">' + label + "".join(links) + "</div>"


def telegram_box(niches: list) -> str:
    """Telegram channels in their own box, apart from the site's tabs and categories."""
    bar = join_banner(niches)
    if not bar:
        return ""
    return ('<section class="tgbox" aria-labelledby="tg-h"><div class="tg-head">'
            f'<span class="tg-ic">{TG_ICON}</span><div><h2 id="tg-h">Free deal alerts on Telegram</h2>'
            '<p class="meta">Get new deals on your phone. These buttons open the Telegram app, not this website.</p>'
            f'</div></div>{bar}</section>')


def filter_bar(count: int, niches: list | None = None) -> str:
    """Type tabs, store/category pickers, sort and list/grid switch. Works on the cards below."""
    if count < 2:
        return ""
    pills = [("ALL", "All"), ("AMAZON", "★ Amazon"), ("CODES", "Promo codes"), ("FREEBIE", "Freebies"),
             ("PRICE_ERROR", "Price errors"), ("CASHBACK_BONUS", "Cash bonuses"),
             ("OPENBOX", "📦 Open box"), ("VERIFIED", "Verified"), ("SAVED", "☆ Saved")]
    buttons = "".join(f'<button type="button" class="pill{" active" if k == "ALL" else ""}" '
                      f'data-filter="{k}">{label}</button>' for k, label in pills)
    niche_sel = ""
    if niches:
        niche_sel = ('<select data-role="niche" aria-label="Category"><option value="">All categories</option>'
                     + "".join(f'<option value="{e(n.id, quote=True)}">{e(n.emoji)} {e(n.name)}</option>'
                               for n in niches) + "</select>")
    return ('<div class="filter-bar">' + buttons + niche_sel
            + '<select data-role="store" aria-label="Store"><option value="">All stores</option></select>'
            '<select data-role="sort" aria-label="Sort"><option value="new">Newest first</option>'
            '<option value="codes">Promo codes first</option><option value="store">Store A–Z</option></select>'
            '<button type="button" class="pill" data-view="grid" title="Grid view">▦</button>'
            '<button type="button" class="pill" data-view="list" title="List view">☰</button>'
            f'<span class="filter-count">{count} shown</span></div>')


def deal_grid(deals: list[dict]) -> str:
    if not deals:
        return '<p class="empty">No active deals right now. New ones are added every 30 minutes.</p>'
    return '<div class="grid">' + "".join(card(d) for d in deals) + "</div>"


def premium_button(niche) -> str:
    if not settings.site_channel_links or not niche.premium_url:
        return ""
    return (f'<a class="premium" href="{e(niche.premium_url, quote=True)}">'
            f"⭐ Get {e(niche.name)} instantly + price errors</a>")


def _ts(iso) -> float:
    try:
        dt = datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
        return (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)).timestamp()
    except (ValueError, TypeError):
        return 0.0


def _visible(deals: list[dict]) -> list[dict]:
    if settings.paid_exclusive_price_errors:
        deals = [d for d in deals if d["category"] != "PRICE_ERROR"]
    return deals


def _rfc2822(iso_str: str | None) -> str:
    try:
        dt = datetime.fromisoformat(str(iso_str).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return format_datetime(dt)
    except (ValueError, TypeError):
        return format_datetime(datetime.now(timezone.utc))


def rss_xml(deals: list[dict]) -> str:
    base = settings.public_base_url or ""
    site_url = base + "/" if base else "/"
    items = []
    for d in deals[:50]:
        d = price_safe(d)
        title = f"{d['store_name']}: {d['discount_value']}"
        if d.get("summary"):
            title += f" - {d['summary']}"
        desc_parts = [d.get("summary") or "", f"Discount: {d['discount_value']}"]
        if d.get("promo_code"):
            desc_parts.append(f"Code: {d['promo_code']}")
        if d.get("is_verified"):
            desc_parts.append("Verified at checkout")
        desc = " | ".join(p for p in desc_parts if p)
        link = go_link(d)
        if link.startswith("/"):   # click-tracking links are site-relative; feeds need full URLs
            link = urlparse(base)._replace(path="", query="", fragment="").geturl() + link \
                if base else link
        items.append(
            f"<item><title>{e(title)}</title><link>{e(link)}</link>"
            f'<guid isPermaLink="false">{e(d["deal_hash"])}</guid>'
            f"<pubDate>{e(_rfc2822(d.get('created_at')))}</pubDate>"
            f"<description>{e(desc)}</description></item>"
        )
    now_rfc = format_datetime(datetime.now(timezone.utc))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel>'
        f'<title>{e(settings.site_name)}</title>'
        f'<link>{e(site_url)}</link>'
        f'<description>Latest deals, promo codes, and freebies from {e(settings.site_name)}.</description>'
        f'<lastBuildDate>{e(now_rfc)}</lastBuildDate>'
        + "".join(items)
        + '</channel></rss>'
    )


def tiktok_scripts_html(deals: list[dict]) -> str:
    """Mobile-friendly short-video scripts (TikTok / Shorts / Reels) for today's top deals."""
    cards = []
    for d in deals[:6]:
        d = price_safe(d)
        item = d.get("summary") or f"{d['store_name']} deal"
        disc = d["discount_value"]
        code_line = f" Use code {d['promo_code']} at checkout." if d.get("promo_code") else ""
        hook = f"{d['store_name']}: {disc} on {item}"
        spoken = (f"Heads up if you've been eyeing {item}: {d['store_name']} currently has it "
                  f"for {disc}.{code_line} I put the direct link on {settings.site_name}.")
        tags = "#deals #pricealert #clearance #savingmoney"
        niches = set(d.get("niches") or [])
        if "farm" in niches:
            tags += " #homestead #tractorsupply"
        if "moto" in niches:
            tags += " #motorcycle #motorcyclegear"
        if "tools" in niches:
            tags += " #tools #tooldeals"
        if "auto" in niches:
            tags += " #truck #carmods"
        if "electronics" in niches:
            tags += " #techdeals #electronics"
        if "astro" in niches:
            tags += " #astrophotography #telescope"
        caption = f"{hook} - {d.get('promo_code') or 'Link in bio'} {tags}"
        full_copy = f"HOOK (on screen):\n{hook}\n\nSAY THIS:\n{spoken}\n\nCAPTION:\n{caption}"
        cards.append(
            f'<div class="card">'
            f'<div class="store">{e(d["store_name"])} · {e(disc)}</div>'
            f'<p><b>On-screen hook:</b> {e(hook)}</p>'
            f'<p><b>15-sec script:</b> {e(spoken)}</p>'
            f'<p class="meta"><b>Caption:</b> {e(caption)}</p>'
            f'<button type="button" class="copy" style="padding:10px 14px;margin-top:8px" '
            f'data-code="{e(full_copy, quote=True)}">Copy script &amp; caption</button>'
            f'<a class="btn" href="{e(go_link(d), quote=True)}" rel="nofollow sponsored">Open deal →</a>'
            f'</div>'
        )
    grid = '<div class="grid">' + "".join(cards) + "</div>" if cards else '<p class="empty">No deals yet.</p>'
    body = ("<h1>Short-video deal scripts</h1>"
            "<p class='lead'>Ready-to-record 15-second scripts for TikTok, YouTube Shorts, and Reels.</p>"
            + grid)
    return page(f"Video scripts | {settings.site_name}", body,
                "Short-video deal scripts",
                extra_head='<meta name="robots" content="noindex,nofollow">')


# ---------------------------------------------------------------- buying guides
# Evergreen tips per category; the deal list under them refreshes every run.
GUIDE_TIPS = {
    "farm": ("Farm, ranch & outdoor gear", [
        "Tractor Supply and Rural King run their biggest sales around spring planting and "
        "Black Friday. Feed, fencing and chicken supplies drop most in late winter.",
        "Buy chainsaws, log splitters and generators in spring or summer, not right before a "
        "storm when prices and demand jump.",
        "Check the store's own brand (like Tractor Supply's in-house lines). It's often the same "
        "quality for less.",
        "Sign up for store reward programs. Many give a coupon on your birthday or after a few "
        "purchases."]),
    "moto": ("Motorcycle gear & parts", [
        "Helmets, jackets and gloves go on sale at the end of riding season (fall) and when new "
        "colors come out in early spring.",
        "RevZilla, Cycle Gear and Motorcycle Superstore often price-match each other, so check "
        "all three.",
        "Never buy a used helmet. A helmet that has been dropped may not protect you.",
        "Closeout colors are the same gear for less. If you don't care about the color, save."]),
    "tools": ("Power tools & hand tools", [
        "The best tool deals come around Father's Day, Black Friday and the holidays, when "
        "brands add a free battery or tool.",
        "Stay with one battery brand (DeWalt, Milwaukee, Ryobi...). Bare tools without a "
        "battery are much cheaper once you own batteries.",
        "Kits with 2 batteries are often cheaper than buying the batteries alone.",
        "Factory-reconditioned tools usually have a warranty and cost far less than new."]),
    "auto": ("Auto & truck parts", [
        "Auto parts stores have online-only codes, often 20% off or more. Order online and pick "
        "up in store the same day.",
        "Check your vehicle's exact year, engine and trim before buying. Returns on wrong "
        "parts are a hassle.",
        "Oil, filters and wipers are cheapest during holiday weekend sales. Stock up then.",
        "Many stores test batteries, alternators and check-engine codes for free."]),
    "vintage": ("Vintage & classic parts", [
        "eBay Motors has the biggest pick of vintage, NOS (new old stock) and used parts. "
        "Check the seller's rating and photos of the actual part.",
        "Match part numbers, not just the year: many classic parts changed mid-year.",
        "Reproduction parts are often cheaper and easier to find than original NOS parts.",
        "Carburetor rebuild kits and gaskets are cheap wins. Buy two if the price is good."]),
    "electronics": ("Electronics & tech", [
        "Compare the exact model number. Black Friday TVs are sometimes cheaper 'special' models "
        "with fewer features.",
        "Open-box and refurbished items from Best Buy, Amazon and Apple often have the same "
        "warranty as new. See our Open Box page.",
        "Prices on last year's phones, laptops and headphones drop when new models come out.",
        "Price-tracking helps: if an item was cheaper last month, it will probably drop again."]),
    "astro": ("Telescopes, binoculars & astro gear", [
        "Telescope sales come around Black Friday, the holidays and big sky events like "
        "eclipses and meteor showers.",
        "For beginners, a smart telescope or a simple Dobsonian gives the most views per dollar.",
        "Check the mount, not just the telescope. A shaky mount ruins the view.",
        "Astro shops like High Point Scientific and Agena often bundle free eyepieces or "
        "filters, which adds real value."]),
    "other": ("Everyday & home", [
        "Walmart, Target and Amazon match each other on big sale days. Check all three.",
        "Target Circle and Walmart+ deals can stack with sale prices.",
        "Household basics are cheapest with subscribe-and-save or bulk club packs.",
        "Kitchen gadgets like air fryers drop most around Prime Day and Black Friday."]),
}


def guide_html(niche, deals: list[dict]) -> str:
    """'Best <category> deals this week' guide: tips + the top 10 live deals."""
    topic, tips = GUIDE_TIPS.get(niche.id, (niche.name, []))
    month = datetime.now().strftime("%B %Y")
    tip_html = "".join(f"<li>{e(t)}</li>" for t in tips)
    body = (f"<h1>{e(niche.emoji)} Best {e(topic.lower())} deals: {month} buying guide</h1>"
            f"<p class='lead'>How to save on {e(topic.lower())}, plus the top {len(deals)} live "
            f"deals right now. Updated {datetime.now().strftime('%B %d, %Y')}.</p>"
            f"<h2>Money-saving tips</h2><ul>{tip_html}</ul>"
            f"<h2>Top deals this week</h2>{deal_grid(deals)}"
            f'<p><a class="btn" href="{u("/" + niche.id + "/")}">See all {e(niche.name.lower())} →</a></p>')
    return page(f"Best {topic.lower()} deals ({month}): buying guide | {settings.site_name}", body,
                f"How to save on {topic.lower()} in {month}, with the best live deals and "
                "coupon codes, updated every 30 minutes.", active=niche.id)


def guides_index_html(niches) -> str:
    items = "".join(
        f'<a class="tile" href="{u("/guides/" + n.id + ".html")}"><span class="em">{e(n.emoji)}</span>'
        f'<span>{e(GUIDE_TIPS.get(n.id, (n.name,))[0])}<small>Buying guide</small></span></a>'
        for n in niches)
    return page(f"Buying guides | {settings.site_name}",
                "<h1>📚 Buying guides</h1><p class='lead'>When to buy, what to look for, and "
                f"the best live deals in each category.</p><div class='tiles'>{items}</div>",
                "Buying guides with money-saving tips and the best live deals by category.")


def free_trials_html(first: list[str] | None = None) -> str:
    from amazon_perks import NOTE, perk_links
    cards = "".join(
        f'<div class="card"><div class="store">{e(em)} {e(t)}</div><p>{e(b)}</p>'
        f'<a class="btn" href="{e(link, quote=True)}" rel="sponsored nofollow" '
        f'target="_blank">See it on Amazon →</a></div>' for em, t, b, link in perk_links(first))
    body = ("<h1>🎁 Free trials &amp; Amazon perks</h1><p class='lead'>Free trials and "
            "money-saving Amazon programs worth knowing about.</p>"
            f"<div class='grid'>{cards}</div><p class='meta'>{e(NOTE)}</p>")
    return page(f"Free trials & Amazon perks | {settings.site_name}", body,
                "Free Amazon trials and money-saving programs: Prime, Audible, Kindle "
                "Unlimited, Prime Access, Amazon Business and more.", active="free-trials")


def _write(root: Path, rel: str, content: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    if rel.endswith((".html", ".xml")):
        from affiliate import retag_amazon
        content = retag_amazon(content, "web")       # website sales show as the web tracking ID
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)


async def build_site(db, out_dir: str | None = None) -> int:
    """Regenerate every page. Returns the number of files written."""
    root = Path(out_dir or settings.site_dir)
    root.mkdir(parents=True, exist_ok=True)
    niches = load_niches()
    if settings.site_telegram_links:
        try:
            import tginvite
            await tginvite.ensure(db, niches)
        except Exception as exc:  # noqa: BLE001 - join buttons must never stop the site
            log.warning("Telegram invite links skipped: %s", exc)
    aud: dict = {}
    try:  # what the email sign-ups want: their categories lead the home page tiles
        import audience
        aud = await audience.load(db)
        w = audience.weights(aud)
        niches = sorted(niches, key=lambda n: -w.get(n.id, 1.0))
    except Exception as exc:  # noqa: BLE001
        log.warning("Audience order skipped: %s", exc)
    written = 0
    urls = ["/"]

    # Niche deals (also feed the homepage and store pages)
    stores: dict[str, list[dict]] = {}
    by_niche: dict[str, list[dict]] = {}
    for n in niches:
        deals = _visible(await db.niche_deals(n.id, hours=24 * 30, limit=500))
        by_niche[n.id] = deals
        for d in deals:
            stores.setdefault(d["store_domain"], []).append(d)

    import seo
    STORE_MENU[:] = sorted(((seo.store_name(dom, ds[0]["store_name"]), f"/store/{slug(dom)}.html",
                             len({d["deal_hash"] for d in ds})) for dom, ds in stores.items()),
                           key=lambda x: x[0].lower())

    # Home: every live deal from the last week, newest first, filterable in the browser
    recent_all: dict[str, dict] = {}
    for deals in by_niche.values():
        for d in deals:
            recent_all.setdefault(d["deal_hash"], d)
    week_ago = (datetime.now(timezone.utc).timestamp() - 7 * 86400)
    home_deals = sorted((d for d in recent_all.values()
                         if _ts(d.get("created_at")) >= week_ago),
                        key=lambda d: str(d.get("created_at") or ""), reverse=True)[:240]
    n_codes = sum(1 for d in home_deals if d.get("promo_code"))
    n_stores = len({d["store_domain"] for d in home_deals})
    tiles = "".join(
        f'<a class="tile" style="--cat:var(--c-{e(n.id, quote=True)})" href="{u("/" + n.id + "/")}"><span class="em">{e(n.emoji)}</span>'
        f'<span>{e(n.name.replace(" Deals", ""))}<small>{len(by_niche.get(n.id, []))}</small>'
        "</span></a>" for n in niches if by_niche.get(n.id))
    premiums = "".join(premium_button(n) for n in niches)
    body = (f'<section class="hero"><div class="hero-row"><div class="hero-text">'
            f'<h1>Today\'s <span class="hl">best deals</span></h1>'
            f"<p class='lead'>Coupon codes, freebies and price drops, found automatically and "
            f"updated every 30 minutes.</p>"
            f'<div class="stats"><span class="stat live">{len(home_deals)} live deals</span>'
            f'<a class="stat" href="{u("/codes/")}">{n_codes} promo codes →</a><span class="stat">{n_stores} stores</span></div>'
            f'<div class="tiles">{tiles}</div>'
            f'</div>{hero_video()}</div></section>{telegram_box(niches)}{premiums}'
            f"{amazon_section(home_deals)}{featured_section(home_deals)}"
            f'{my_deals_section()}<div id="deals"></div>{filter_bar(len(home_deals), niches)}'
            f"{deal_grid(home_deals)}{signup_box()}")
    _write(root, "index.html", page(f"{settings.site_name}: today's best deals, coupon codes & freebies",
                                    body, "Live coupon codes, freebies and price drops for farm, "
                                    "motorcycle, tools, auto, electronics and more. Updated every "
                                    "30 minutes.", extra_head=verification_meta(), active="home", path="/"))
    written += 1

    # Niche pages
    for n in niches:
        recent = sorted(by_niche[n.id], key=lambda d: d["created_at"], reverse=True)[:120]
        body = (f"<h1>{e(n.emoji)} {e(n.name)}</h1><p class='lead'>Updated "
                f"{datetime.now().strftime('%B %d, %Y')}. {len(recent)} live deals.</p>"
                f"{join_banner([n])}{premium_button(n)}{filter_bar(len(recent))}{deal_grid(recent)}")
        _write(root, f"{n.id}/index.html", page(f"{n.name} | {settings.site_name}", body,
                                                f"Latest {n.name.lower()}: coupon codes, "
                                                f"sales and freebies.", active=n.id, path=f"/{n.id}/"))
        urls.append(f"/{n.id}/")
        written += 1

    # Codes page: every live deal with a promo code, newest first (Kyle, Dec 10)
    codes = sorted((d for d in recent_all.values() if d.get("promo_code")),
                   key=lambda d: str(d.get("created_at") or ""), reverse=True)[:300]
    body = ("<h1>🏷️ Today's Promo Codes &amp; Discount Codes</h1><p class='lead'>Every working "
            "code we have right now, newest first. Tap a code to copy it, then use it at "
            f"checkout. Updated every 30 minutes. {plural(len(codes), 'live code')}.</p>"
            f"{filter_bar(len(codes), niches)}{deal_grid(codes)}")
    _write(root, "codes/index.html",
           page(f"Today's Promo Codes & Discount Codes | {settings.site_name}", body,
                "Today's working promo codes and discount codes for Amazon and other stores, "
                "newest first. Copy a code and save. Updated every 30 minutes.",
                active="codes", path="/codes/"))
    urls.append("/codes/")
    written += 1

    # Open box & refurbished page (across every category)
    open_box = sorted((d for d in recent_all.values() if d.get("condition")),
                      key=lambda d: str(d.get("created_at") or ""), reverse=True)[:240]
    body = ("<h1>📦 Open Box &amp; Refurbished Deals</h1><p class='lead'>Open-box, refurbished "
            "and renewed items, often much cheaper than new. Check the condition and warranty "
            f"before you buy. {len(open_box)} live deals.</p>"
            f"{filter_bar(len(open_box), niches)}{deal_grid(open_box)}")
    _write(root, "open-box/index.html",
           page(f"Open box & refurbished deals | {settings.site_name}", body,
                "Open-box, refurbished and renewed deals from Amazon, Best Buy, Walmart and "
                "more, updated every 30 minutes.", active="open-box", path="/open-box/"))
    urls.append("/open-box/")
    written += 1

    # Buying guides: tips + the top 10 deals of the last week in each category
    for n in niches:
        week = [d for d in by_niche[n.id] if _ts(d.get("created_at")) >= week_ago]
        top = sorted(week, key=value_score, reverse=True)[:10]
        _write(root, f"guides/{n.id}.html", guide_html(n, top))
        urls.append(f"/guides/{n.id}.html")
        written += 1
    _write(root, "guides/index.html", guides_index_html(niches))
    urls.append("/guides/")
    written += 1

    _write(root, "free-trials/index.html", free_trials_html(__import__("audience").perk_order(aud)))
    urls.append("/free-trials/")
    written += 1

    # Store pages: every store with deals, plus every store in our categories (so Google
    # always finds a page for "<store> coupon"), with intro text, Q&A and structured data.
    import seo
    from alerts import price_safe as _ps
    all_domains = set(stores)
    for n in niches:
        all_domains |= set(n.stores)
    base_url = (settings.public_base_url or "").rstrip("/")
    now_local = datetime.now()
    month = now_local.strftime("%B %Y")
    store_index = []
    for domain in sorted(all_domains):
        deals = stores.get(domain, [])
        name = seo.store_name(domain, deals[0]["store_name"] if deals else "")
        deals = sorted({d["deal_hash"]: d for d in deals}.values(),
                       key=lambda d: str(d["created_at"]), reverse=True)
        deals.sort(key=lambda d: not d.get("is_verified"))      # verified codes first
        safe = [_ps(d) for d in deals]
        s = seo.summary(domain, safe)
        qa = seo.faq(name, s)
        rel = f"/store/{slug(domain)}.html"
        page_url = base_url + rel if base_url else rel
        related = ""
        if not deals:
            niche_ids = [n.id for n in niches if domain in n.stores]
            pool = [d for nid in niche_ids for d in by_niche.get(nid, [])][:12]
            if pool:
                related = "<h2>Similar deals right now</h2>" + deal_grid(pool)
        body = (f"<h1>{e(name)} coupon codes &amp; promo codes</h1>"
                f"<p class='lead'>{e(seo.intro(name, s, now_local))}</p>"
                f"{filter_bar(len(deals)) if deals else ''}{deal_grid(deals) if deals else ''}"
                f"{related}{seo.faq_html(qa)}")
        head = (f'<link rel="canonical" href="{e(page_url, quote=True)}">'
                + seo.jsonld(name, page_url, (base_url + "/") if base_url else "/", safe, qa,
                             [go_link(d) for d in deals]))
        count = f"{s['codes']} codes" if s["codes"] else f"{s['deals']} deals"
        _write(root, f"store/{slug(domain)}.html",
               page(f"{name} Coupon Codes & Promo Codes ({month}) | {settings.site_name}", body,
                    f"{name} coupon codes and deals for {month}: {count}, updated every 30 "
                    f"minutes. Copy a working {name} promo code and save.", extra_head=head))
        urls.append(rel)
        store_index.append((name, rel, s["deals"]))
        written += 1
    links = "".join(f'<li><a href="{u(rel)}"><span>{e(nm)}</span>'
                    f'<small>{plural(cnt, "deal") if cnt else "no deals now"}</small></a></li>'
                    for nm, rel, cnt in sorted(store_index, key=lambda x: (not x[2], x[0].lower())))
    _write(root, "stores/index.html",
           page(f"All stores: coupon codes A to Z | {settings.site_name}",
                f"<div class='storepage'><h1>All stores</h1><p class='lead'>Coupon codes and deals for "
                f"{len(store_index)} stores, updated every 30 minutes. Stores with live deals come first.</p>"
                "<input class='findstore' type='search' data-findstore placeholder='Find a store' "
                f"aria-label='Find a store'><ul class='stores'>{links}</ul></div>",
                "Coupon codes and promo codes for farm, tool, motorcycle, auto, electronics and "
                "telescope stores, A to Z."))
    urls.append("/stores/")
    written += 1

    # About / disclosure + privacy
    contact = (f'<p>Contact: <a href="mailto:{e(settings.site_contact_email)}">'
               f"{e(settings.site_contact_email)}</a></p>" if settings.site_contact_email else "")
    _write(root, "about.html", page(f"About & affiliate disclosure | {settings.site_name}",
        f"<h1>About &amp; affiliate disclosure</h1><p>{e(settings.site_name)} automatically "
        "collects public deals, coupon codes and freebies, and tests some codes at a real "
        "checkout before marking them verified.</p><p><b>Affiliate disclosure:</b> some links "
        "on this site and in our channels are affiliate links. If you buy through them we may "
        "earn a commission at no extra cost to you. This never changes which deals we list."
        f"</p><p>Prices and codes change fast. Always check the final price at checkout.</p>"
        f"{contact}"))
    _write(root, "privacy.html", page(f"Privacy policy | {settings.site_name}",
        "<h1>Privacy policy</h1><p>We don't use accounts, ads trackers or analytics cookies. "
        + ("We count visits with a privacy-friendly, cookie-free counter (no personal data). "
           if settings.cloudflare_analytics_token or settings.goatcounter_site else "")
        + "When you click a deal we count the click (which deal, which page or channel, and the "
        "time) to know which deals are popular. We don't store your IP address with that "
        "count.</p><p>Our server keeps standard technical logs for security, deleted "
        "regularly.</p><p>Your Watchlist is saved only in your own browser on your own "
        "device. We never see it.</p><h2>Deals by email</h2><p>If you sign up for deal emails we "
        "keep your email address and the answers you picked (deal types, Prime, audiobooks, how "
        "often) so we only send what you asked for. Our email service, Brevo, stores and sends "
        "them. Every email has a one-tap unsubscribe link. We never sell or share your email. "
        "Your picks are also saved in your own browser so the site can show your deals first.</p>"
        "<p>When you leave for a store through an affiliate link, that store "
        "and its affiliate network may set their own cookies under their own privacy "
        "policies.</p>"
        "<h2>Browser extension</h2><p>Our Deal Hunter browser extension looks at the web "
        "address of the tab you're on only to find that store's name (for example "
        "tractorsupply.com). It then downloads the public deal list for that store from this "
        "website. It never reads page content, passwords or forms, and it doesn't keep a "
        "history of the sites you visit. Your extension settings are saved in your own "
        "browser. We don't sell or share any data.</p>" + contact))
    written += 2
    urls += ["/about.html", "/privacy.html"]

    # Static deal files for the Chrome extension: api/deals/<domain>.json
    public_keys = ("deal_hash", "store_name", "store_domain", "promo_code", "discount_value",
                   "category", "expiration_date", "source_url", "affiliate_url", "is_verified",
                   "created_at")
    all_active = await db.niche_deals(None, hours=24 * 60, limit=5000)
    extra, _ = await db.query_deals(verified_only=False, limit=5000)
    by_domain: dict[str, dict[str, dict]] = {}
    for d in all_active + extra:
        by_domain.setdefault(d["store_domain"], {})[d["deal_hash"]] = d
    for domain, deals in by_domain.items():
        rows = sorted(deals.values(), key=lambda d: (not d.get("is_verified"), d["created_at"]))
        payload = {"domain": domain, "count": len(rows),
                   "deals": [{**{k: price_safe(d).get(k) for k in public_keys},
                             "extension_url": plain_url_for_extension(d)} for d in rows]}
        _write(root, f"api/deals/{slug(domain)}.json", json.dumps(payload))
        written += 1
    _write(root, "api/index.json", json.dumps({
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "domains": sorted(by_domain)}))
    written += 1

    unique_deals = {d["deal_hash"]: d for domain_deals in by_domain.values()
                    for d in domain_deals.values()}
    rss_deals = sorted(_visible(list(unique_deals.values())),
                       key=lambda d: d.get("created_at") or "", reverse=True)
    _write(root, "rss.xml", rss_xml(rss_deals))
    written += 1

    top_video_deals = sorted(rss_deals, key=value_score, reverse=True)
    _write(root, "scripts.html", tiktok_scripts_html(top_video_deals))
    written += 1

    base = settings.public_base_url
    bp = base_path()
    robots = f"User-agent: *\nAllow: /\nDisallow: {bp}/go/\nDisallow: {bp}/api/\nDisallow: {bp}/scripts.html\n"
    if base:
        robots += f"Sitemap: {base}/sitemap.xml\n"
        today = datetime.now(timezone.utc).date().isoformat()
        sm = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
        sm += [f"<url><loc>{e(base + url)}</loc><lastmod>{today}</lastmod></url>" for url in urls]
        sm.append("</urlset>")
        _write(root, "sitemap.xml", "\n".join(sm))
        written += 1
    _write(root, "robots.txt", robots)
    written += 1

    # Files to publish as-is, e.g. Google/Bing site-ownership files: static/<name> -> /<name>
    static = Path(__file__).resolve().parent / "static"
    if static.is_dir():
        for f in static.iterdir():
            if f.is_file() and not f.name.startswith("."):
                (root / f.name).write_bytes(f.read_bytes())
                written += 1
    log.info("Website rebuilt: %d files", written)
    return written
