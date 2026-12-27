# Changelog — Star Trek: Quantum Anomaly

All notable updates written in plain English so anyone can see what changed and why without reading code.

---

## v1.0.4 — Voxel Collapse Fix & Mobile Performance
- **Fixed Building Collapses**: Repaired a missed hook that caused collapsed voxel buildings to freeze instead of tumbling into the anomaly on both PC and Android.
- **Smooth Downtown Mobile Gameplay**: Replaced full-map voxel scans with an active collapsing-block list, simplified distant/mobile crew models, added distance culling for off-screen props, and added a mobile cascade boost so collapsing multiple skyscrapers simultaneously stays smooth without lag spikes.
- **Effortless Phone/Tablet Camera Controls**: Added a swipeable **`◀ SWIPE CAM ▶`** bar, 1-finger upper-screen swipe rotation, and simultaneous twin-thumb steering + camera orbit.

## v1.0.2 — Mobile Portrait HUD Redesign & White-Screen Fix
- **Uncluttered Phone Layout**: Reworked the mobile HUD into a clean non-overlapping grid keeping the Tactical Minimap unobstructed, placing the Warp button and Camera bar cleanly beside it, and spacing all 5 menu buttons evenly across the bottom.
- **Fixed Forcefield / Long-Session White Screen**: Properly disposed GPU geometries and materials between effects and sectors, cut mobile GPU memory usage in half, and added automatic WebGL recovery so your run never freezes on a white screen.

## v1.0.1 — Android 11–15 Startup Crash Fix
- **Fixed Instant Launch Crash**: Adjusted display-cutout handling for Android 15 and moved fullscreen immersive setup after view attachment so the APK launches reliably across Android 7 through Android 16.

## v1.0.0 — Galactic Conquest, Flagship Warp Escapes & Standalone APK
- **Galactic Quadrant Conquest Map**: Added an interactive 4-quadrant Star Trek starmap with 12 conquerable worlds, a locked **Sector 001: Earth Spacedock** finale, and **Mirror Universe** ascension tiers.
- **12 Permanent Assimilated Powers & Pre-Warp Loadout**: Conquering worlds permanently unlocks unique Active (`[SPACE]`) and Passive buffs you can swap right on the pre-warp briefing screen.
- **10 Anomaly Styles with Unique Perks**: Every unlockable anomaly form now grants a distinct gameplay trait (including Doomsday Maw's zero-damage Volatile Energy Silo containment).
- **Flagship Warp Escapes & Persistent Damage**: Damaging a Flagship triggers a visible Star Trek warp-streak escape across the sector while keeping all hull damage permanently until it succumbs.
- **Cleaner HUD Notifications**: Removed routine clutter alerts so the top banner only shows important gameplay events like starship warp-ins, Flagship alerts, and major milestones.
- **Standalone Offline Android APK**: Bundled the full game, Three.js, Tailwind CSS, and all real studio audio into a single offline APK.
