# STATE.md — DH Renovations
*Update before ending every session. Read after CONTEXT.md.*

## Last updated
2026-12-28 — Session 1 (Armen + Claude). Home page first draft built in EN and ES. Repo github.com/nalbanders/dh-renovations-site created (PUBLIC). Claude GitHub App set to all repositories on the nalbanders account so sessions can push. Draft pushed to `main` from the session's cloud clone; GitHub Pages on (main, root). LIVE preview: https://nalbanders.github.io/dh-renovations-site/ (verified in Chrome, real fonts load). No custom domain yet.

## Done
- Phase 1 interview and Phase 2 research (decisions in CONTEXT.md).
- Style B "Piedra" chosen; to be judged on a real hero photo.
- Headline locked: "Build the home you've always dreamed of." / "Haz realidad la casa que siempre soñaste."
- Generator (build.py + template.html) producing index.html and es/index.html.
- Home page draft: header + EN/ES toggle (remembers choice), hero, 4 services, projects grid, About, Commercial band, quote form -> WhatsApp, mobile Call/WhatsApp bar, desktop WhatsApp button.
- Verified by screenshot at 390px and 1440px, both languages: no console errors, no horizontal overflow, WhatsApp links pre-filled per language.

## Session 1, later (2026-12-28)
- Services became four full-bleed photo chapters (the bby-birthday splash pattern): Kitchens, Bathrooms, Flooring, Framing & walls, each with its own pre-filled WhatsApp link.
- New "See the transformation" section: scroll-driven before/after. The before layer lifts away as the frame scrolls up the screen (no hover or tap, so it works on phones). Reduced-motion users get a static half/half view.
- Real photos in: hero, 4 chapters, 2 "after" frames, 6 project tiles. All are PLACEHOLDER picks from Armen's Airbnb listing photos (see assets/SOURCES.md). Armen to confirm each room is Yans's work.
- The two "before" layers are marked slots waiting for before/construction photos.

## Known gaps in the draft
- Source photos are 1200px wide (Airbnb downloads), soft on large desktop screens. Phone originals or the photographer's full-size files would fix that.
- Before/construction photos missing; About photo still a slot.
- About copy is one true sentence plus a visible DRAFT NOTE; Yans's story not gathered.
- Testimonials section not built (waiting on Armen's own words).
- Quote form goes to WhatsApp only. Email delivery (Formspree or similar) not wired; needs an account tied to the lead email (address in PRIVATE.md).
- SITE_URL in build.py is empty, so canonical/hreflang/og:url are not emitted yet. Set it when the domain exists.
- Nav links are in-page anchors; separate service, project, county and commercial pages not built.
- Media pipeline not built. The device VM has Pillow and ffmpeg but no HEIC decoder; decide the HEIC route when the first photos arrive.

## Waiting on Armen
- Photos/videos in raw/<house>/ (one great wide kitchen or bath shot unblocks the hero).
- Yans: family photo, story, and the open item in PRIVATE.md.
- A few rough sentences per project for the three testimonials.
- Domain purchase + DNS.

## Next
1. Media pipeline, then real hero + service photos.
2. Tune type/layout of the hero against the real photo.
3. Service pages, Projects gallery (filters, lightbox, before/after), county pages, Commercial page; sitemap.
4. Form email delivery; LocalBusiness schema URL; Lighthouse pass.
