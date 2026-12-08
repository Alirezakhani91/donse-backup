DONSE V24 | During Stay Experience
Install: extract all files to the existing donse-publish folder, overwrite index.html and guest.html. hotel-config.js is identical to V23. Keep journey.html, city-routes, route-config and all existing data.

Git commands:
git add index.html guest.html hotel-config.js stay.html stay.css stay.js stay-places.json
git commit -m "DONSE V24 During Stay Experience"
git push origin main

Access: index.html -> وارد تجربه اقامت شوید -> stay.html. Return to pre-arrival at top of stay page.

Demo limitations: menu from V23 is illustrative; no real bookings/orders or staff dashboard. SMS links prefill a message; guest must send manually. Local drafts stored only on current device, removable in service panel. Event schedule, Wi-Fi, internal map, service availability, official menu and check-in/out hours require hotel confirmation. Map data: 1978 OSM records in 100 km straight-line radius around configured hotel; source extract 2026-11-30, not exhaustive. Google Maps external links for categories absent from dataset. Map needs Leaflet CDN and OSM tile connectivity. Weather needs Open-Meteo and applicable commercial license for operational use. External hotel photos/logos require network and permission.
Tests: inline browser tests 320/390/1440 using mocked weather, simulated localStorage, embedded exact source dataset, no external map tiles. Live network not tested.
