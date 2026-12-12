# SolutionHub

Plain, practical how-to guides for everyday problems — PDFs, photos, audio,
video, business leads, emails, CVs, and online safety. Written in original
words, tested against the real tools they recommend.

**Live site:** https://solutionhub-two.vercel.app (deployment handled separately)

## What this is

A static website. No database, no auth, no login, no JavaScript framework. The only JavaScript is a small same-origin search filter on the home and guides pages; every guide also has an "On this page" contents list of plain anchor links.
Pages are generated from `build.py` + `guides_content.py` into plain HTML
in the repo root, so any static host can serve it.

## Pages

- Home (`index.html`, a manual cover + contents index) + Guides index (`guides/index.html`)
- 14 original guides in `guides/` (700–1200 words each, with steps, tips, and FAQ)
- About, Contact, Privacy Policy, Terms of Use, Disclaimer
- `sitemap.xml`, `robots.txt`, `ads.txt` (AdSense publisher verification line)
- `404.html` + `vercel.json` (clean URLs, security headers) + `assets/og.png` (social share image)

## Design

Repair-manual / workshop-notebook character: paper + ink + teal + gold,
serif display type, mono step numbers and labels, a "Tested" stamp on every
guide (date, tool, result, one honest limit), numbered step ledger, ruled
checklists. No gradients, no glassmorphism, no hero + card grid, no stock
imagery, no JavaScript.

## The guides

1. How to edit text in a PDF for free → PDF Tools Hub
2. How to merge PDF files for free → PDF Tools Hub
3. How to compress a PDF without losing quality → PDF Tools Hub
4. How to turn photos into a PDF → PDF Tools Hub
5. How to enhance an old or blurry photo for free → AI Studio
6. How to remove background noise from audio for free → AI Studio
7. How to generate AI images for free → AI Studio
8. How to turn a long video into Shorts and Reels → AI Video Clipper
9. How to find real business leads for free → LeadsForceGen
10. How to write a follow-up email that gets replies
11. How to make a professional CV for free
12. How to check if a link is safe before you click it
13. How to check your assignment for AI writing before you submit it → Student Assignment Helper
14. How to make APA, MLA and Chicago citations for free → Student Assignment Helper

## Honesty rules (kept in the guides)

- Photo colorize/restore do NOT work in AI Studio right now — never presented as working.
- YouTube link import is NOT visitor-usable in AI Video Clipper — guides say "upload your video".
- No "guaranteed" claims, no earnings promises, anywhere.
- No ad code on the site. AdSense code is added only after Google approves the site.

## Build

```bash
python3 build.py        # regenerates all HTML + sitemap/robots/ads.txt
python3 -m http.server 8130   # preview at http://127.0.0.1:8130
```

The stylesheet is single-sourced: it lives only as the `CSS` string in
`build.py`, which writes `assets/style.css` on every run. Never hand-edit
`assets/style.css` — the next build overwrites it. Same for every generated
HTML file: edit `build.py` / `guides_content.py`, then re-run `build.py`.
Guide metadata (publish/modified dates, deep-link tool URL, Tested-stamp
text) lives in each guide's dict in `guides_content.py`.

## License

All guide text is original work by SolutionHub. Tools linked from the guides
are separate projects with their own terms.
