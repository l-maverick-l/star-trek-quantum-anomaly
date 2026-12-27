# Star Trek: Quantum Anomaly

A 3D Star Trek world-devouring anomaly action-roguelite built with Three.js, Tailwind CSS, and procedural Web Audio—playable directly in your browser on PC or offline on Android via APK.

## Quick Share Links
- **Play Online (PC & Mobile Browser):** [https://l-maverick-l.github.io/star-trek-quantum-anomaly/](https://l-maverick-l.github.io/star-trek-quantum-anomaly/)
- **Download / Update Android APK (Offline App):** [Latest Release (`StarTrekQuantumAnomaly.apk`)](https://github.com/l-maverick-l/star-trek-quantum-anomaly/releases/latest)
- **Full Plain-English Update History:** [CHANGELOG.md](./CHANGELOG.md)

> **Updating on Android:** Every APK release is signed with the same key. When a new version drops, just download the new APK from the Latest Release link above and tap **Update**—your saved progress stays intact with no uninstall required.

## Highlights
- **12 Star Trek Worlds + Sector 001 Finale**: Federation, Vulcan, Qo'noS (Klingon), Borg Unicomplex, Romulus, Andoria, Bajor / DS9, Cardassia, Ferenginar, Dominion, Risa, and Gorn Canyon—plus Mirror Universe ascension tiers.
- **Tactical Combat & Living Colonies**: Evacuating colonists boarding race-specific rescue shuttles, territorial cluster ground patrols, defense turrets, cloaking Klingon & Romulan warships, cross-map shield generators, impassable canyons & mountains, Armored Dilithium Convoys, and multi-stage Flagships with warp escapes and persistent hull damage.
- **Persistent Progression & Buildcraft**: Galactic Quadrant Conquest Map, 12 permanent Assimilated Faction Powers (5 Actives + 7 Passives) with Pre-Warp Buff Loadouts, 10 Anomaly Styles with unique gameplay traits, Chroniton Tech Tree, and interactive 3D Devour Codex.

## What's New (Plain-English Summary)

### v1.0.4 — Full Voxel Collapses & Smooth Mobile Performance
- **Restored Voxel Building Collapses**: Fixed a bug where collapsed buildings stopped tumbling into the anomaly on PC and mobile. Every destroyed structure now crumbles smoothly into the vortex again.
- **Smooth Mobile City Performance**: Kept full PC-style building collapses on Android while preventing lag spikes in crowded downtown areas (optimized falling-block tracking, lighter mobile crew models, distance culling, and an automatic burst accelerator when multiple skyscrapers collapse at once).
- **Easier Mobile Camera Rotation**: Added a **`◀ SWIPE CAM ▶`** drag bar above the XP bar, 1-finger upper-screen swiping to look around, and twin-thumb steering + camera rotation at the same time.

### v1.0.2 — Clean Mobile HUD & White-Screen Fix
- **Zero-Overlap Phone HUD**: Rebuilt the mobile portrait layout into a clean grid so the Tactical Minimap, Warp button, Camera bar, XP bar, and bottom menu buttons never overlap or clip off-screen.
- **Fixed White-Screen Crash**: Fixed graphics memory leaks across long sessions and added automatic WebGL recovery so hitting forcefields or warping between sectors no longer turns the screen white.

### v1.0.0 — Galactic Conquest, Assimilated Powers & Android APK
- **Galactic Quadrant Conquest Map**: Conquer all 12 Star Trek worlds to unlock **Sector 001 (Earth Spacedock)** and **Mirror Universe** prestige tiers.
- **12 Assimilated Powers & Pre-Warp Loadouts**: Unlock permanent Active (`[SPACE]`) and Passive powers from each conquered civilization and pick your loadout before warping into each new world.
- **Flagship Warp Escapes**: Multi-stage Flagship bosses now visibly streak away at warp across the sector when damaged, with their exact hull damage persisting until your final assault devours them.
- **100% Offline Android App**: Packaged into a standalone signed APK with bundled Three.js, Tailwind CSS, and all 15 real studio-recorded screams.

*(See [CHANGELOG.md](./CHANGELOG.md) for the complete version-by-version history.)*

## Controls
- **Desktop**: `WASD` / Arrow Keys or Left-Click Drag to steer • Middle/Right-Click Drag or `Q`/`E` to orbit 360° • Scroll Wheel to zoom • `Spacebar` for Active Ability • `Esc`/`P` to Pause
- **Mobile / Tablet (APK)**: Drag lower screen to steer • Swipe upper screen or the **`◀ SWIPE CAM ▶`** bar to rotate camera laterally • Twin-thumb simultaneous steer + rotate • Pinch to zoom
