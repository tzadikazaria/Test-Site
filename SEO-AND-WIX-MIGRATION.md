# SEO and Wix migration notes: tzadikazaria.com

Prepared for V9.33. Everything below is accurate for a static site on GitHub Pages.

## 1. Redirect strategy (what GitHub Pages can and cannot do)

GitHub Pages does **not** support server-side redirects: no 301 rules, no `.htaccess`, no `_redirects` file, no custom headers. So real HTTP 301s are not possible on this hosting.

What this site does instead:

| Old address type | Handling | How search engines see it |
|---|---|---|
| Address with a stub file in the repo | Tiny page with `<meta http-equiv="refresh" content="0; url=NEW">` and `<link rel="canonical" href="NEW">` | Google documents that it treats an **instant** meta refresh as a permanent redirect. It is not an HTTP 301, so other search engines may treat it differently. |
| Any other unknown address | `404.html` (real HTTP 404) with links to Home, Work and About | Dropped from the index over time. |

If real 301s ever matter (for example many old Wix URLs with existing backlinks), the only route is a layer in front of GitHub Pages, such as Cloudflare (free plan) with Redirect Rules. That needs the domain's DNS to be managed there. It is optional.

Stubs live in `tools/build_v9.py` (the `LEGACY` dictionary) and are generated as `<old-path>/index.html`. `home.html` (an old address from the earlier version of this site) forwards to the home page the same way.

## 2. URL mapping

I could not retrieve the old Wix URLs (the live domain now serves the new site and no old pages are indexed in search results I could reach). **Please send the real list** (Google Search Console > Pages, or the old Wix sitemap/dashboard). Until then, these are *unverified guesses* at common Wix paths and are already stubbed:

| Possible old Wix path | New URL | Status |
|---|---|---|
| `/` | `/` | same |
| `/about`, `/about-me` | `/about.html` | `/about` also resolves by itself on GitHub Pages (to verify live); `/about-me` is stubbed |
| `/contact` | `/#contact` | stubbed (guess) |
| `/projects`, `/portfolio`, `/work` | `/#work` | stubbed (guess) |
| `/<old-project-name>` or `/projects/<name>` | project page: `campaign`, `marketplace`, `hatachana`, `sambusak`, `vinoguard` (`.html`) | **need real paths** |

To add one: put `'old-path': SITE_URL + 'new-page.html'` in `LEGACY`, run `python3 tools/build_v9.py`, publish.

Limits: stubs cannot match query strings (`?lang=he`), wildcard paths, or Wix paths that contain dots/odd characters. Wix blog or store URLs (if any) have no equivalent here and will 404.

## 3. What was audited (V9.32) and what changed (V9.33)

Already correct and kept: absolute canonicals on every page, Open Graph basics with 1200x630 images, sitemap and robots.txt with the right domain, unfinished projects kept out of the published folder, no `github.io` or `/Portfolio/` URLs in any page, descriptive alt text on every image, a single `<main>`, labelled `<nav>`, skip link, one `<h1>` per page.

Fixed or added:
- Unique titles (55-60 characters) and descriptions (133-158 characters) for all 7 pages, with the roles and "Israel" worded naturally, plus the Hebrew name on Home and About.
- Twitter Card title, description and image alt; per-page OG image alt text (was one generic line); `og:locale`; About uses `og:type=profile`.
- `robots` meta `index,follow,max-image-preview:large` on public pages.
- JSON-LD: `WebSite` + `Person` + `WebPage` (Home); `ProfilePage` + `Person` + breadcrumbs (About); `CreativeWork` + breadcrumbs (each project, `creator` = Person). Only facts already on the site: name, Hebrew name, title, Israel (country), languages, LinkedIn, ORT Hermelin College. Email and phone are not in the structured data. No ratings, awards, employer claims or invented dates (only VinoGuard carries `dateCreated: 2023`, from its page).
- `sitemap.xml` now has `lastmod`; contains exactly the 7 published pages. `robots.txt` additionally blocks the unused duplicate CV copy at `/assets/cv/` (the linked CV at `/assets/TzadikAzaria_CV.pdf` stays crawlable).
- `404.html` (noindex, works from any URL depth), `CNAME` file (`tzadikazaria.com`) so the custom domain is not dropped when files are re-uploaded.
- Favicons: added `favicon.ico` (48/32/16), `favicon-192.png` and root `apple-touch-icon.png`; existing SVG icons kept. Google needs a favicon whose size is a multiple of 48 px.
- Fixed a broken image description on the VinoGuard page (an unescaped quote cut the alt text short).
- About page sentence now reads "I'm Tzadik Azaria (צדיק עזריה), a brand, digital and UI designer based in Israel, with in-house and freelance experience." This is the only visible text change.

Not changed on purpose: design, layout, type, colours, animations, project content, analytics code. Note: `analytics.js` has both IDs empty (GA4 and Clarity), so no analytics is running. That was already the case.

Judgement calls to be aware of:
- The home `<h1>` remains the visible "Design with clarity. And a point of view." Search engines read the title, description and the "Brand, Digital & UI Designer" line right above it instead. Making the h1 itself carry "Digital designer" would be a visible copy change.
- Hebrew text falls back to a system font (the site fonts have no Hebrew).
- Google may or may not show Person/ProfilePage rich features. Structured data helps interpretation; it guarantees nothing. Competitive phrases such as "graphic designer Israel" take months and depend on links and content, not markup alone.

## 4. Manual steps (Google Search Console and DNS)

1. In GitHub: repo Settings > Pages: custom domain `tzadikazaria.com`, tick **Enforce HTTPS**. Make sure `www.tzadikazaria.com` has a DNS CNAME to `<your-username>.github.io` so www forwards to the apex.
2. Search Console: add the domain as a **Domain property** (DNS TXT). If the old verification was a Wix-injected HTML tag, it no longer exists and the site needs re-verifying.
3. Sitemaps: submit `https://tzadikazaria.com/sitemap.xml`.
4. URL Inspection > Request indexing for: `/`, `/about.html`, and the 5 project pages.
5. Pages report (after 1-2 weeks): list "Not found (404)" and "Page with redirect" URLs. Those are the old Wix addresses. Send them over and I will add stubs.
6. Rich Results Test / Schema Markup Validator: run Home, About and one project page.
7. Re-scrape social previews: Facebook Sharing Debugger and LinkedIn Post Inspector (they cache old previews).
8. Optional: Bing Webmaster Tools > import from Search Console.
9. Check the old Wix site is disconnected from the domain in Wix, so nothing conflicts.
