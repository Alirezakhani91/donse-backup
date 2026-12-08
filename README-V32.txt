DONSE V32 | THE JOURNEY HOME
Copy all five website files and the two assets into donse-publish, preserving the assets folder. Do not remove the existing national/city/attraction databases or journey.html and hotel-config.js.

Publish:
  git add index.html guest.html stay-inline.js return-experience.js assets/gilan-memory.webp assets/return-landscape.svg
  git commit -m "DONSE V32 The Journey Home"
  git push origin main

The existing city-routes are inbound OSRM routes. V32 reverses those only as an indicative corridor, never as confirmed driving directions. Navigation uses Google Maps. If an outbound file exists under return-routes it is preferred.
Optional: with your existing local OSRM container running and iran-cities.json in the current directory, run:
  python build_return_routes.py --cities iran-cities.json --out return-routes
Then publish return-routes after inspecting return-route-report.json. No public demo router is used. Routing coverage depends on local OSM data and the hotel coordinate in the earlier project.

Weather: live Open-Meteo multi-coordinate hourly requests; passage times estimated from route total duration, no stop/traffic model. Verify live service and commercial license before deployment.
Souvenirs: region/product guide, known markets, live search links; not a verified merchant inventory. Hotel photos/links from https://donsegroup.com/hotels and official detail pages. Photos need publication permission; external image availability not guaranteed. The feedback and postcard use the provided beach photo, served locally. Personal photos are processed in the browser only.
Testing: browser interactions with inline local resources, a synthetic route fixture, real existing national POI data, and mocked weather. Real online image, map and API delivery not verified. Canvas rendering tested; device native sharing not tested.
