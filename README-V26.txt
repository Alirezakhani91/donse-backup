DONSE V26 — Discover Gilan
=========================
Copy index.html, guest.html, stay-inline.js, gilan-attractions.json,
gilan-services.json to the existing donse-publish folder. Keep all existing
V25 files (hotel-config.js, journey.html, stay-places.json, route files etc.).

Git commands:
git add index.html guest.html stay-inline.js gilan-attractions.json gilan-services.json
git commit -m "DONSE V26 Discover Gilan"
git push origin main

Data coverage: 102 named article entries, 34 with mapped positions (some are
feature centers, not entrances), 28 with remote source photo URLs, 18 with both.
24 nearby service records, 21 with coordinates. Distances are straight line.
No claim of all attractions in Gilan or independently verified opening hours.
Article: https://www.eghamat24.com/blog/67467/gilan-attractions
Images remain on original host. Keep credits/watermarks; seek permission before
commercial use. Remote photos, live OSM tiles and weather must be tested online.

Optional local data expansion (do not upload the Iran PBF to GitHub):
Copy crawl-gilan.py to donse-publish, open CMD there, then:
python -m pip install osmium requests beautifulsoup4
python crawl-gilan.py --pbf "%USERPROFILE%\Downloads\DONSE-ROAD-INTELLIGENCE-v5\iran-latest.osm.pbf"
If the PBF is elsewhere, substitute its actual path. Add --no-web to skip article.
The script attempts to add image links and factual address/hours from matched
headings, and adds OSM service objects in a 25 km radius. It writes unresolved
attraction location candidates to gilan-location-review.csv for review. It does
NOT silently promote name matches to exact coordinates. Do not publish this CSV
or the PBF. After reviewing changed JSON, commit the two data files.
The optional local crawler was syntax checked but not run against the PBF here.
