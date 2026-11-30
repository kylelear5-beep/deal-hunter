# Deal Hunter website design

The one place that says how the website looks. `sitegen.py` (the `CSS` string) follows it.

## Feel
Clean tech look: flat surfaces, thin borders, one accent colour, no pastel gradients.
Deals come first. On a phone the first deal shows on the first screen.

## Rules for Kyle's visitors (and Kyle)
- Never show meaning with colour alone. Every badge also has words ("Verified", "50% off").
- Colour-blind safe: blue for actions, amber for savings. No red/green pairs.
- Text contrast at least 4.5:1 in light and dark.
- Easy-reading font: Atkinson Hyperlegible. Codes use JetBrains Mono (0 and O look different).
- Short lines (max about 70 characters for paragraphs), 17px body text, plenty of space.
- Every button and link shows a thick blue outline when reached with the keyboard.
- Dark mode follows the device setting (`prefers-color-scheme`). No switch to find.

## Tokens
| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | `#f6f7f9` | `#0b0f17` | page |
| `--surface` | `#ffffff` | `#121826` | cards, bars |
| `--surface-2` | `#f1f3f6` | `#1a2233` | inputs, chips |
| `--text` | `#0b1220` | `#e8edf5` | main text |
| `--muted` | `#4a5568` | `#a3adbf` | dates, notes |
| `--line` | `#dde1e7` | `#263045` | borders |
| `--accent` | `#2563eb` | `#2563eb` | buttons (white text) |
| `--accent-text` | `#1d4ed8` | `#8ab4ff` | links, focus, active tab |
| `--accent-soft` | `#e8efff` | `#172442` | code box, selected |
| `--save-bg` / `--save-text` | `#fde68a` / `#3b2500` | `#3a2a05` / `#fcd34d` | "% off" badge |

Radius: 12px cards and bars, 999px pills, 8px chips. Spacing steps: 4, 8, 12, 16, 24, 32.

## Parts
- **Top bar:** logo, search, Stores menu (dropdown with search), Watchlist. Below: the category tabs
  (kept as Kyle's workshop picked them).
- **Deal card:** store + type + date, title, big price with old price crossed out and a "% off"
  badge, code copy box, small Share and Save, one full-width "Get deal" button.
- **Telegram and paid-channel links** live in their own labelled section low on the page
  ("opens Telegram"), never in the top area, so nobody mistakes them for tabs.
