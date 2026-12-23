# ARCHITECTURE
## 2026-12-23
- tools/build.py holds all text and writes the 8 pages, sitemap.xml, robots.txt and llms.txt. BASE is the domain.
- css/style.css, js/main.js: no libraries, no CDNs. Fonts (Sofia Sans, Sofia Sans Extra Condensed) served from fonts/.
- Forms open WhatsApp (0701 576 101) or email with the answers filled in. No server, nothing stored.
- YouTube loads only after a tap. The contact page embeds Google Maps.
- .vercelignore keeps brain/, tools/ and README.md off the live site. proposal.html (April 2026) is unchanged, set to noindex.
