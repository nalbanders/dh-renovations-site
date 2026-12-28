# WORKFLOW.md — DH Renovations Session Rules

- **Starting a session** -> read CONTEXT.md then STATE.md. Nothing else until oriented.
- **No Terminal for Armen** (rule since 2026-12-28, matching the Nalbana_FPA model). The session clones `nalbanders/dh-renovations-site` in its own cloud workspace, commits there and pushes. A session never ends with a commit block for Armen to paste.
- **Never run git in the Dropbox folder.** It holds `raw/` photos and a mirror of the site files only.
- **Deploy = push to `main`.** GitHub Pages serves `main`. Small static site, no CI: the session pushes straight to `main` once Armen says ship. Use a pull request only if he asks for one.
- **Armen's only manual jobs:** buy the domain and set DNS at the registrar; one-time GitHub settings clicks the session cannot do itself.
- **End of session** -> STATE.md updated and included in the push.
- **raw/ is local only.** Phone originals never go to git; only processed files in assets/ do (EXIF/GPS stripped).
- **The repo is public.** No secrets, no private contact details, nothing about Yans that isn't meant for the site. Those go in PRIVATE.md (git-ignored, Dropbox only). The lead email is never printed on a page or in a committed file.
- **Never invent** licenses, reviews, testimonials or project facts. No stock photos of work he didn't do.
- **Both languages every time.** Any copy change lands in EN and ES in the same edit, in `build.py`; then run `python3 build.py`. Never hand-edit `index.html` or `es/index.html`.
- **Before any HTML edit** -> self-review: every `getElementById` exists, new CSS classes are defined, no value interpolated into inline handlers.
- **Verify with screenshots** at mobile and desktop widths before calling a page done.
