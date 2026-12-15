# Tzadik Azaria — Portfolio V9.38

## V9.40
- New tight-cropped campaign visuals (fanned = mobile, straight = desktop); updated portrait (cleaned edges).

## V9.39
- Campaign card uses separate desktop and mobile visuals, shown whole (no crop).

## V9.38 changes
- Home cards: glass-framed visuals (assets/home-card-*.webp) for campaign, marketplace, Hatachana and Sambusak; campaign tile is black, 3:1, collage 59% wide bleeding off the bottom. Card text is the original copy and layout, with the new title type style.

# Tzadik Azaria — Portfolio V9.37

## V9.37 changes
- Home cards: smaller description and info text, no hover underline on titles, Sambusak shown as an inset photo and the campaign collage scaled down.

# Tzadik Azaria — Portfolio V9.36

## V9.36 changes
- Home: campaign tile uses the new collage (assets/home-campaign*.webp). Project card text simplified: sentence-case title, grey description, one quiet info line (number, type, tags). Same info as before.

# Tzadik Azaria — Portfolio V9.35

## V9.35 changes
- Hero: removed the "Brand, Digital & UI Designer" label (the roles now open the intro sentence), removed the cursor label next to the portrait (the site's own cursor is used), softened the shadow under the feet.
- Project cards: same layout, new copy (kicker, hook line, tag chips), round arrow button, staggered campaign collage, tighter Sambusak crop, hover lift.

# Tzadik Azaria — Portfolio V9.34

## V9.34 changes
- Home hero: the curve headline stays; an illustrated portrait (assets/me-standing.webp) stands on the footer line in front of a yellow disc, with floating Brand / Digital / UI tags, a "Hi, I'm Tzadik" cursor label and a rotating "Open to full-time roles" badge (links to contact). Mouse parallax on fine pointers; all motion off for reduced-motion users. Styles: end of v9.css; markup: `STAGE` in tools/build_v9.py; parallax: end of app.js.

# Tzadik Azaria — Portfolio V9.33

## V9.33 changes (SEO, no visual changes)
- Unique titles and descriptions, Twitter cards, OG alt text, JSON-LD (WebSite, Person, ProfilePage, CreativeWork), sitemap lastmod, robots.txt, 404.html, CNAME, favicon.ico and PNG icons, redirect stubs for old paths.
- About intro now includes the Hebrew name and "based in Israel".
- SEO text lives in `tools/build_v9.py` (`SEO`, `LEGACY`). Edit there, then run `python3 -B tools/build_v9.py` and delete the `drafts-private` folder it creates next to the site.
- See `SEO-AND-WIX-MIGRATION.md` for the redirect strategy and Search Console steps.

# Tzadik Azaria — Portfolio V9.32

## V9.32 changes
- Home hero is the draggable-curve version again, refined: lighter lines, calmer type contrast, symmetrical curve. The V9.31 card hero is removed.

# Tzadik Azaria — Portfolio V9.30

## V9.30 changes
- Campaign page opens with the three posts again (Tax Free, sunscreen, Mystery Box).
- CV: your own PDF is now `assets/TzadikAzaria_CV.pdf`. `tools/cv.html` is no longer its source; do not re-export over it.

# Tzadik Azaria — Portfolio V9.29

## V9.29 changes (built on V9.27; the V9.28 ring, wall, wide menu and new fonts are not included)
- Colours #F5F5F7 / #1D1D1F; next page scales down into place from the right.
- Covers: four campaign posts, Sambusak stand, VinoGuard booklet artwork. Campaign page opens with the new two-phone mockup.
- Positioning: brand, digital and UI designer (home, About, CV).
- "From product pages to brand identities" section removed.

# Tzadik Azaria — Portfolio V9.27

## V9.27 changes
- Home hero: new headline; headline selection box, curve, type tag and drag instructions removed; same width as the project grid.
- "Selected work" heading; one-line scope under every project.
- Thumbnails: no tilts; Hatachana on #1E1E1E, Sambusak packaging on #6C89C6, VinoGuard wine scene, Marketplace on #E8E5DF.
- Short left-aligned About block; text colours #55554F / #6B6B66, dividers #D6D5CF; tighter spacing.
- CV rebuilt from `tools/cv.html` (A4) into `assets/TzadikAzaria_CV.pdf`.

# Tzadik Azaria — Portfolio V9.26

Static site, all paths relative, served from the root of https://tzadikazaria.com/ on GitHub Pages. Upload the folder contents to the repo root (keep `.nojekyll` and `CNAME`).
Pages: `index.html` · `campaign.html` `marketplace.html` `hatachana.html` `sambusak.html` `vinoguard.html` · `about.html`. `tools/build_v9.py` regenerates the HTML (needs Pillow). CSS: V9.24 block at the end of `v9.css`.

## V9.26 changes
- Navigation: the solid black bar is now frosted glass — translucent off-white, 20px backdrop blur with a little saturation, a fine white edge and a soft shadow. Logo and links are ink for readability; links stay uppercase and the current page keeps the yellow indicator (yellow pill, ink text, so it stays legible on light glass). Download CV stays the dark pill. On phones the open menu is a dark frosted sheet with white items and a yellow current page.
- Glass is used sparingly, only on controls: round arrow buttons on project covers, lightbox close/prev/next, the hero "About me" button, the footer Copy button. None on project imagery.
- Background: #F2F2F0 everywhere (page, case pages, lightbox backdrop, transition curtain, default band colour in the build script).
- Fallbacks: near-opaque bar where backdrop-filter is unsupported, solid bar with prefers-reduced-transparency.
- Page transition CSS restored (the next page rises from the bottom, ~600ms; native View Transitions where supported, fade + rise fallback elsewhere; off with reduced motion). It was missing from the V9.24/V9.25 CSS, so pages were switching without animation.
- Not changed: layout, typography, content, hero, cursor, project presentation.

## V9.25 changes
- Cursor: clean. A perfectly round ink dot (10px), a smooth tapered tail while moving (no grain), and a much larger circle on hover (about 30px on links, 38px on project cards and zoomable images). Over links the circle inverts what is under it so text stays readable; it is no longer yellow. "View" / "Zoom" labels stay on cards and zoomable images.
- Mobile menu: every item is the same 42px size; only the current page is yellow (the 13px desktop nav size had leaked onto the inactive items).
- Sambusak: `sambusak-07` rotated upright so the wordmark reads horizontally (now a portrait photo like the other two stand shots). New stand photos added: full exhibition set-up (`sambusak-10`) and hanging signage (`sambusak-11`). `sambusak-01` (graphic language board) replaced with the black-text version on the page background, no dark panel.

## V9.24 changes
- Width: one container at 80% of the viewport (max 1400px), eased between 1025 and 1280px; identical on home, project pages, About and footer. Text columns stay narrower than galleries.
- Navigation: still uppercase, letter-spacing cut from .08em to .012em (also Download CV and the mobile menu).
- Page transition: the next page rises from the bottom (~600ms) over the same off-white. Native cross-document View Transitions where supported (nav stays fixed, back/forward instant); a fade-out and rise fallback elsewhere. Off with reduced motion and without JS.
- Cursor: canvas "ink brush" — grainy near-black dot at rest, tapered dusty trail while moving, light on dark areas, larger on links, small "View"/"Zoom" labels on project cards and zoomable images. Native cursor in the Hero controls, lightbox and text fields; off on touch and with reduced motion.
- Campaign newsletters: a small gallery — all five complete at their own proportions on one shared scale (36%), top-aligned in a single row, heights differ naturally, no frames; swipe strip on phones; each opens in the lightbox.
- Hero: its own wider frame (92% of the viewport, max 1760px) so the headline sits on two lines ("Design with clarity." / "And a point of view."); phones keep the stacked layout.

## Earlier
## V9.23 changes
- Layout: one container (~72% on large screens, max 1200px) on every page and the footer; text columns narrower than galleries.
- Background: flat warm off-white #F5F5F0, no textures or gradients.
- Navigation: uppercase everywhere, active page yellow, no size change.
- Type: nothing above 40px outside the homepage hero (case titles 28–40, section headings 26, subsections 16–20, body 15–17), responsive.
- Case pages: title, intro, large opening image, essential info, short text, large images or balanced groups, next project. No strips, overlaps or offsets.
- Home: new Sambusak cover (cropped toward the bottom). Campaign: 3 new newsletters added at equal width, top-aligned, in the lightbox. Hatachana: smaller, centred, framed-free screens at equal heights per flow. VinoGuard: `vinoguard-scene-bottle` removed from the page (file kept in assets).
- Footer fully centred on every page.
- Cursor: small dot, eased follow, ring on links, "View" on project cards; off on touch, reduced motion and when JS fails.
- Motion: subtle reveals (below the fold only), 230ms page fade, no parallax or scroll hijack; reduced motion respected; content visible without JS.
- Contrast: meta labels darkened to pass AA.

## Earlier
# Tzadik Azaria — Portfolio V9.22 (Minimal, image-first)

Static site, all paths relative, served from the root of https://tzadikazaria.com/ on GitHub Pages. Upload the folder contents to the repo root (keep `.nojekyll` and `CNAME`).
Pages: `index.html` · `campaign.html` `marketplace.html` `hatachana.html` `sambusak.html` `vinoguard.html` · `about.html`.
`tools/build_v9.py` regenerates the HTML (needs Pillow). CSS: V9.22 block at the end of `v9.css`.

## V9.22 changes
- Case studies use one system: a text block (heading left, copy right, narrow measure) followed by one image group: a single large image (never scaled past its own pixel size), or a row where every image shares the same height with a constant gap. Phones/screens become a sideways-scroll strip on mobile.
- Removed: bands, offsets, overlaps, shadows, rounded image corners, number labels, outcome lists, chips, stacked section labels. Related headings merged; all facts kept.
- VinoGuard: 9 text blocks and 8 image groups; neutral boards (#E4DEDA, #F6F6F8) only behind transparent artwork (wordmark, product renders and drawing, app screens).
- Lightbox restored (click, Enter, Esc, ← →, focus trap, no hover zoom). "Full size" links removed.
- Homepage cards: image, title, short label (academic projects say "Academic"), quiet ↗; touch devices keep the "View project" pill.
- About experience numbers and "Project 05 of 05" label removed.
