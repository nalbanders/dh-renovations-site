# CONTEXT.md — DH Renovations
*Orientation file for any Claude session touching this site. Read first, then STATE.md.*

---

## The business
DH Renovations — Yans's renovation business, 15 years in Miami. Personal project managed by Armen Nalband (friend and repeat client, 6 houses). NOT part of Nalbana_FPA; do not apply its structure here.

- Phone / WhatsApp: 786-439-4194 (wa.me/17864394194)
- Lead email (form delivery only, NEVER shown on the site): kept in PRIVATE.md, which is local-only and git-ignored. This repo is PUBLIC.
- Domain: dhrenovation-mia.com (registered at Cloudflare 2026-12-28; DNS in Cloudflare, records set to DNS only). `CNAME` file in the repo; `SITE_URL` in build.py.
- Online presence today: word of mouth, very light IG/FB. This site is his first professional presence.

## Site's job
Turn South Florida homeowners into WhatsApp conversations and phone calls.

## Positioning
- High-end result at a fair price. No prices or ranges shown.
- Sell the outcome (the finished home), not "work".
- Headline (locked 2026-12-28): "Build the home you've always dreamed of." / "Haz realidad la casa que siempre soñaste." Price stays out of the headline for now; it can return as a supporting line.
- "DH" may be implied as "dream home" through copy; never state that it stands for it.
- Clientele mostly Latino; Spanish must read as natural Miami Spanish, written fresh, not translated.

## Services
- Lead: kitchens, bathrooms, flooring, interior framing / wall work.
- Also does: plumbing, paint, most other things (one "More" page).
- De-emphasized: additions needing a full architectural/permit stack (left off).
- Commercial: nav tab with a short inquiry page only; no commercial media exists.
- Service area: Miami-Dade, Broward, Palm Beach.

## Hard rules on content
- Nothing about licenses or insurance on the site, and no placeholders for them (Armen's call, 2026-12-28). Can be added later.
- Open pre-launch items that are not for a public repo live in PRIVATE.md.
- No invented reviews, project facts or credentials. No stock photos of work he didn't do.
- Testimonials: three quotes from Armen, each attributed to him by name and tied to its project; the friend's house labeled as one he managed for the owner. Must be his own words.

## Style
Direction B "Piedra": light limestone background, charcoal type, oak accent, serif display, full-bleed project photography doing the heavy lifting. Modern luxury with a natural element, like Armen's own homes.
```css
--stone: #F3EEE6;  --charcoal: #1F1C19;  --oak: #8A6238;  --sand: #C9BBA6;  --wa-green: #25D366;
```

## Key files
| File | Purpose |
|---|---|
| `build.py` | Generator. All copy for both languages lives in `T`. Run `python3 build.py` after any change. |
| `template.html` | Page template with `{{key}}` slots |
| `site.css`, `site.js` | Styles; WhatsApp pre-fill, language memory, quote form |
| `index.html`, `es/index.html` | GENERATED. Never edit by hand. |
| `assets/` | Processed photos (committed). `assets/hero.jpg` is picked up by the hero automatically. |
| `raw/` | Phone originals, git-ignored |
| `PRIVATE.md` | Local-only notes (lead email, private open items). Git-ignored; exists only in the Dropbox folder. |

## Architecture (planned)
- Static HTML on GitHub Pages, push to main = deploy. Mobile-first.
- English at /, Spanish mirrored at /es/, hreflang en / es / x-default; toggle goes to the same page in the other language and remembers the choice.
- Pages: Home, Services (Kitchens, Bathrooms, Flooring, Framing & Walls, More), Projects (filterable gallery + lightbox), About, Commercial, Contact, 3 county pages.
- Small generator script builds the pages from one content file (Claude runs it; output is committed).
- Media: raw/ (git-ignored originals) -> pipeline (HEIC->JPG, resize, compress, strip EXIF/GPS, thumbnails) -> assets/.
- Contact: floating WhatsApp button with pre-filled message per language, click-to-call, quote form via a free form service to the lead email.
