# DONSE Journey — Gil Khatoon

**Public testing only.** The root page (`index.html`) is an explicitly labeled preview containing 3,879 unverified map records and 14 recorded routes. Do not send it to actual guests. `guest.html` intentionally contains no places until a reviewed export has been incorporated. Neither page provides authentication.

## GitHub Pages
Create a repository named `donse-journey`, upload the files at the repository root, and configure Settings → Pages → Deploy from a branch → main → /(root). Enable HTTPS when available. The Pages site is public. Do not upload guest phone numbers, reservation records, private assessments, credentials, or API keys.

## Map and data
The route geometry and points are embedded in the HTML. The street basemap uses the OpenStreetMap public tile service and requires connectivity; fallback geometry is not a street map. For production usage, review the tile usage policy (https://operations.osmfoundation.org/policies/tiles/) and arrange a suitable map provider if necessary. Map data: © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright), extract by Geofabrik. Country geometry: Natural Earth. Hotel entrance coordinates have not been field verified. Distances shown to places are straight-line estimates, not driving distances. GPS is permission-based and requires a secure browser context.

No Python, build step, paid API, or database is needed to host these static pages. Management tools and raw crawl files remain separate from the public site.
