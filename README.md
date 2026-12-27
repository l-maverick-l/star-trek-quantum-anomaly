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

### v1.0.21 — Distinct Faction Building Architecture Across All 12 Worlds & Exact 3× Flagship Firepower
- **12 Distinct Star Trek Architectural Styles (Keeping Every Race's Existing Skins & Textures!)**: Every race now builds its own unmistakable colony silhouettes—from starter outpost pods to grand domes and towering arcologies—while preserving 100% of each planet's existing color shaders, textures, and integrated Borg circuitry glow:
  - **Borg:** Brutalist perforated tactical cubes, monoliths & recessed emerald conduit trenches
  - **Vulcan:** Stepped desert sanctuaries, corner obelisks & pagoda-eaved desert spires
  - **Klingon:** Jagged armored keeps, spiked corner buttresses, crimson slits & twin horned crests
  - **Romulan:** Sweeping twin-wing crescent sanctuaries & open-center bird-wing towers
  - **Cardassian:** Heavy ribbed armored vaults & cobra-hood flared monoliths
  - **Andorian:** Faceted crystalline ice geodes & asymmetric clustered ice spires
  - **Dominion:** Steep faceted polaron pyramids & razor-edged citadels
  - **Ferengi:** Multi-tiered golden commerce rotundas & overhanging trade towers
  - **Bajoran / DS9:** Concentric terraced rotundas & arched shrine towers
  - **Risa:** Open-air cantilevered beach pavilions & staggered sky-deck resort towers
  - **Gorn:** Thick-walled stepped stone ziggurats & notched fortress monoliths
  - **Federation:** Classic sleek Starfleet geodesic bio-domes & bevel-roofed colony modules
- **Exact Triple (`3.0×`) Flagship Weapon Power**: Boosted Flagship phaser lances and heavy torpedoes to **exactly 3× the weapon damage of standard starships**, turning every Flagship encounter into a genuinely terrifying capital-ship showdown.

### v1.0.20 — 3D Energy Silo Explosions, Darker Flagship Smoke & Between-World Upgrade Menus
- **3D Energy Silo Explosion Animation**: Whenever an Energy Silo is destroyed at range by a perk or ability (**Klingon Disruptor Aftershock**, **Subspace Shear**, **Obsidian EMP Blast**, or **Pah-Wraith Fire Cave**) instead of devoured, it now erupts in a vivid 3D plasma fireball with a bright white-gold core flash, flying radial sparks, rising dark smoke, and twin shockwaves instead of simply disappearing.
- **Darker, Thicker Flagship Damage Smoke**: Upgraded Flagship hull smoke plumes to deep charcoal-black soot with much higher opacity, wider billowing scale, and longer trails—making damaged Flagships (including cloaked stealth Flagships leaking smoke after their first escape!) much easier to spot across every planet.
- **Between-World Upgrade & Style Menus**: Added direct **TECH TREE**, **STYLES**, and **LOADOUT** buttons to both the **Galactic Star Chart** and the **Pre-World Sector Briefing** with smart **`← BACK TO STAR CHART`** / **`← BACK TO BRIEFING`** return navigation—so you can spend Shards on upgrades and swap Anomaly Styles between planets right before breaching!
- **Smooth Enforcer Countdown Continuity**: Finishing your last objective during an active 30-second Enforcer countdown now lets the remaining clock tick down naturally instead of abruptly snapping to a second 10-second Red Alert popup.

### v1.0.19 — Removed Accidental Reset Tech Button
- **Protected Permanent Upgrades**: Removed the **RESET TECH** button from the Chroniton Tech Tree modal altogether so you can never accidentally wipe your permanent upgrades or lose spent Chroniton Shards.

### v1.0.18 — Cloaked Flagship Smoke Trails After First Escape & Second-Encounter Cloak Failure
- **Two-Stage Stealth Flagship Hunt**: After a cloaking Romulan or Klingon Flagship takes its **first damage and escapes**, its hull is breached—**yet it can still re-cloak**, leaving an eerie, trackable **trail of dark plasma smoke and glowing embers leaking visibly through the cloak in midair** (while staying hidden on the minimap!).
- **Permanent Cloak Failure on Follow-Up Damage**: The instant you track that smoke trail down and inflict **any further damage after the first encounter**, the Flagship's cloaking device blows out permanently (`CLOAKING DEVICE DESTROYED — STEALTH OFFLINE!`) so it stays fully exposed for the rest of the battle.

### v1.0.17 — Harder-Hitting Stealth Flagships, Clean Minimal PC HUD & Uncut Star Trek HUD Labels
- **Harder-Hitting Flagship Bosses**: Boosted Flagship weapon damage from `1.18×` up to **`1.65×`** standard starships, upgraded their heavy torpedoes (`1.35×` impact, larger glowing warheads, wider shockwaves, stronger hit shake), and added a thicker triple-strand capital phaser lance so Flagship volleys feel genuinely formidable.
- **True Cloaked Flagship Stealth & Permanent Cloak Failure**: Romulan and Klingon Flagships now enter battle **cloaked by default** and stay **completely hidden from the Tactical Minimap** until you trace their visible phaser/torpedo strikes back to their 3D location and force them to decloak with your gravity pull. Once you inflict hull damage on a cloaked Flagship, its **cloaking device permanently fails** (`STEALTH OFFLINE!`) so it can never re-cloak for the rest of the fight.
- **Decluttered PC Desktop HUD**: Removed the 5 bottom-right menu buttons (`MAP`, `POWERS`, `TECH`, `STYLES`, `SFX`) on PC as well—keeping all 5 neatly inside the Pause Menu (`Esc` / `P`) while showing your live **Chroniton Shards (`◆`)** pill cleanly in the top bar across every device.
- **Full Uncut Rank Title & Star Trek Labels**: Widened the top LCARS bar so long anomaly rank titles (like `LEVEL: CELESTIAL DEVOURER`) always display completely with zero `...` cutoff, and replaced the out-of-theme `"VOXELS"` label beneath your score with **`MASS SCORE`** (plus scrubbed `"voxel"` from the Main Menu description).

### v1.0.16 — Expanded 8-Node Tech Tree, Horizontal Starship Siphon Reach, Power-Ranked Style Shop & Directive Payout Rebalance
- **Expanded 8-Node Chroniton Tech Tree (68 Total Ranks)**: Replaced the old 5-node tree with 8 deep permanent upgrades:
  - **Orbital Siphon Reach (`0/8`)**: Keeps **Orbital Gravity Well** as an exciting in-run level-up perk to unlock vertical ship devouring, while each Tech Tree rank permanently expands your **horizontal starship & flagship pull reach (+4.5m per rank, max +36m)** so you can snare and reel in fleeing ships from safe standoff distance!
  - Expanded **Graviton Amplifier (`0/10`)**, **Warp Slipstream (`0/10`)**, **Subspace Seed (`0/8`)**, and **Dilithium Harvester (`0/10`)**.
  - Added **3 brand-new permanent nodes**: **Event Horizon Armor (`0/8`, up to `-40%` enemy weapon damage)**, **Chroniton Cooldown Matrix (`0/6`, up to `-36%` Active Ability cooldown)**, and **Omega Resonance Core (`0/8`, up to `+64%` Hole XP & Omega Infamy XP)**.
- **Power-Ranked Anomaly Style Shard Shop**: Re-ordered and repriced all 10 Anomaly Styles strictly by their true gameplay advantage—moving speed-only **Obsidian Coil** down to an accessible **`300 ◆`** early tier and elevating silo-immune **Doomsday Maw** to the ultimate **`2,200 ◆` apex unlock** (`Quantum 0 → Obsidian 300 → Wormhole 450 → Crystalline 650 → Genesis 850 → Great Link 1,050 → Q-Grid 1,300 → Pah-Wraith 1,550 → Transwarp Conduit 1,850 → Doomsday Maw 2,200`).
- **Rebalanced Sector Directive Shard Ladder (2× Flagship Boss Gap)**: Tuned base Directive payouts to **Crew/Combo `8 ◆`**, **Clean Buildings `10 ◆`**, **Turrets/Patrols/Fissures `12 ◆`**, **Evac Shuttles `15 ◆`**, **Regular Starships `20 ◆`**, and **Flagship Boss `40 ◆`**.

### v1.0.15 — Ultra-Clean Minimal Mobile HUD (Horizontal & Vertical), Top-Bar Hole XP & Corner Flagship Bar
- **Wide-Open Horizontal Mobile View**: Stretched the top LCARS bar horizontally to integrate **Hole XP** and **Chroniton Shards** inline at zero extra height—removing the bottom-left XP card and slimming the top bar down to ~42px so nearly **80% of the vertical center playfield** stays completely unobstructed.
- **Minimal Flagship Boss Bar (Corner-Anchored in Horizontal)**: Stripped out the integrity percentage and verbose helper subtitle so the Flagship bar shows only the **Flagship name and integrity bar**, and anchored it neatly in the empty **top-left corner** in horizontal mode (mirroring `DIRECTIVES` and `HOSTILES` on the top-right).
- **Removed Clutter Buttons on Mobile (Horizontal & Vertical)**: Removed the 5 bottom menu buttons (`MAP`, `POWERS`, `TECH`, `STYLES`, `SFX`) on both horizontal and vertical mobile screens since all 5 are already inside the Pause Menu (with `← BACK TO PAUSE` navigation), while keeping your **Tactical Minimap** exactly as-is.
- **Sleek 1-Line Micro-Toasts & `ROTATE` Camera Strip**: Compacted horizontal notifications into a single-line ticker right under the top bar (reserving big flashing banners strictly for Red Alerts), moved `HOSTILES` under `DIRECTIVES`, renamed `SWIPE CAM` to **`ROTATE`**, and tucked `◄ ROTATE ►` + `⊕` cleanly flush into the bottom-right corner.

### v1.0.14 — Immediate 30s Planetary Enforcer Countdown, Guaranteed Objective Resources & No-Escape Containment Lock
- **Immediate 30-Second Enforcer Countdown on 100% Buildings**: The instant all colony structures are destroyed, the Planetary Enforcer Dreadnought's Red Alert countdown starts immediately—**whether your bonus Directives or Flagship are finished or not** (**30 seconds** if objectives remain, tightening to **10 seconds** once everything is complete). Now you have to make a high-stakes push-your-luck call: warp out safely right away, or race the 30-second clock to finish remaining objectives!
- **Guaranteed Objective Resources (Zero Soft-Lock, Zero Farming)**: While the 30-second countdown ticks down with unfinished objectives, capped 0-Shard Subspace Energy Fissures, emergency Growth Meteors, and required Starship reinforcements keep spawning strictly up to the size needed to finish your remaining objective so you're never soft-locked without being able to infinitely farm.
- **True Point-of-No-Return Containment Lock**: Once the 30-second countdown hits zero and the colossal Planetary Enforcer arrives overhead, it immediately locks your movement AND **jams your Warp Drive** (`WARP JAMMED • CONTAINMENT LOCK`)—including the HUD button, Pause Map, and controller shortcuts—so you can't dodge the strike at the last second and must endure the orbital lance impact.

### v1.0.13 — Phone Battery Saver, Pause-Menu Back Navigation, Anti-Farm Caps, Death-Run Rebound & Clean Top HUD
- **Major Phone Battery Saver**: Previously the APK ran completely uncapped at your phone's full 90–120Hz display refresh rate even while paused or reading menus. On phones/tablets, it now caps active play to a smooth **45 FPS**, throttles menus/pause screens down to **12 FPS**, lowers mobile render load (`low-power` GPU mode + `1.0×` pixel ratio), and freezes rendering, timers, and audio to **0%** the instant the app goes to the background.
- **Smart `← BACK TO PAUSE` Submenu Navigation**: Opening any screen (Quadrant Map, Loadout, Tech Tree, Styles, SFX, or Devour Codex) from the Pause Menu now displays a **`← BACK TO PAUSE`** button (and `Esc` / controller `B`) that returns you straight to the Pause Menu instead of dropping you back into live action.
- **Anti-Farm Caps + "Death Run" Rebound Safeguard**: Closed the "leave 1 building standing" infinite farming loophole with finite per-sector pools (max 3 Dilithium Convoys, 6 Growth Meteors, 8 Starship Reinforcements, and zero Shard/XP drops after 4 Energy Fissures). At the same time, added a once-per-sector **Emergency Subspace Pulse** so if enemies nearly collapse you, your rift gets a fighting second wind with an EMP blast and 2 nearby recovery fissures instead of getting soft-locked.
- **Smart Level-Up Perk Pool (Zero Dead Picks)**: Level-up mutations now show tier counts and automatically retire once maxed out—backfilling seamlessly with valuable late-game overflow rewards (**Chroniton Surge**, **Omega Infamy Spike**, and **Subspace Overdrive**) so every level-up always gives 3 genuinely useful choices (and fixed controller D-Pad selection on the reward screen!).
- **Smaller Flagship Boss Bar & Clean Notification Stacking**: Shrunk the Flagship Boss bar, fixed its layering (`z-30`), and positioned every pop-up notification cleanly below the main top HUD bar across PC, notched portrait phones, and horizontal phones.

### v1.0.12 — Controller Options/Start Pause & X/Square Upgrades Real Scope Fix
- **Fixed Controller Options / Hamburger Pause Button & X / Square Upgrades**: Found and fixed the exact JavaScript scope bug where `openPauseMenu()`, `closePauseMenu()`, and `openTech()` were trapped inside a local setup function—causing the GameSir/Xbox/PlayStation **Options / Hamburger** button and **X / Square** button to silently fail even though Android was routing them properly. Tapping the **hamburger button (right)** now reliably opens and closes the full Pause Menu overlay, **two overlapping squares (left)** toggles the Quadrant Map, and **X / Square** opens Upgrades.

### v1.0.11 — Star Trek Red Alert Warning & Planetary Enforcer Extreme Orbital Zoom-Out
- **Star Trek Flashing Red Alert Box**: When the Planetary Enforcer Dreadnought is inbound or locking weapons, the alert banner now flashes in an unmistakable pulsing crimson Star Trek Red Alert style.
- **Extreme Cinematic Zoom-Out & Containment Lock (Enforcer Event Only)**: Once the colossal Planetary Enforcer arrives overhead and locks onto you, the camera automatically pulls all the way back to a dramatic wide orbital panorama showing the massive starship towering over the darkened planet while crimson tractor beams pin your anomaly directly beneath it (normal manual camera zoom remains unchanged during regular play).

### v1.0.10 — Landscape Menu Scrolling, Mandatory Enforcer Warp-Out, Active-Planet Respawn & Realistic Foot Speeds
- **Scrollable Menus in Horizontal Mode**: Every menu and modal (Galactic Star Chart, Main Menu, Briefing, Loadout, Upgrades, Shard Shop, Devour Codex, Pause, and SFX) now scrolls smoothly vertically when your phone is turned sideways—plus the Star Chart uses a clean side-by-side map & inspector layout so every button is reachable.
- **Automatic Mandatory Star Chart After Planetary Enforcer Strike**: Once the colossal Planetary Enforcer strikes your anomaly, steering locks immediately and the Galactic Star Chart opens automatically with no way to dismiss it back onto the cleared map—requiring you to pick your next world and warp out.
- **Respawn on Your Active Planet**: Dying on any world (Vulcan, Qo'noS, Borg Unicomplex, Romulus, etc.) now lets you retry right on that same planet instead of sending you all the way back to Sol Outpost.
- **Realistic Pedestrian Running Speeds**: Slowed down evacuating and fleeing colonists (~50% slower) so people on foot are noticeably slower than wheeled ground patrol vehicles.

### v1.0.9 — Controller Start / Options Pause Menu Fix (Android APK)
- **Instant Controller Pause Menu**: Fixed an Android issue where pressing the controller's **Options / Start** button froze gameplay while held instead of opening the full Pause Menu. Android now routes **Options / Start**, **Select / Share**, and **B / Circle** directly into the game so a single tap opens or closes the full Pause Menu overlay cleanly.

### v1.0.8 — Compact Horizontal / Landscape Phone HUD
- **Right-Sized Landscape Minimap**: Fixed an issue where flipping a phone horizontally triggered desktop-sized HUD elements. In horizontal mode, the Tactical Minimap now scales down cleanly (`104×78px` in the bottom-left corner) so it no longer blocks half the screen.
- **Slimmer Horizontal HUD Controls**: Scaled down the top LCARS bar, Directives toggle (collapsed by default in landscape), XP bar, Active Ability button, Warp Jump button, camera swipe strip, and bottom-right menu buttons so the entire horizontal playfield stays wide open with zero overlap.

### v1.0.7 — Full Bluetooth & USB Controller Support (Android APK & PC)
- **Plug-and-Play Gamepad Support**: Hook up any Bluetooth or USB-C controller (Xbox, PlayStation, Backbone, Razer Kishi, 8BitDo, etc.) on your phone, tablet, or PC and start playing immediately:
  - **Left Stick / D-Pad**: Smooth 360° analog steering
  - **Right Stick**: 360° camera orbit & pitch (`R3` resets camera)
  - **L2/LB & R2/RB**: Zoom camera out / in
  - **A / Cross**: Trigger Active Ability (and confirm menus/briefings)
  - **Y / Triangle**: Engage Warp Jump (or ping remaining objective when locked)
  - **X / Square**: Open Chroniton Upgrades • **Select / View**: Open Quadrant Map • **B / Circle**: Back / Close Menu (routed safely on Android so it doesn't exit the app!) • **Start / Options**: Pause / Resume

### v1.0.6 — Warp Button & Planetary Enforcer Star Chart Hotfix
- **Fixed Freeze After Planetary Enforcer Strike & Warp Button Lockup**: Fixed an error inside the Galactic Star Chart screen that froze gameplay and stopped the glowing **ENGAGE WARP JUMP →** button from opening the Star Chart after a Planetary Enforcer strike or sector clear. Your next-world warp chart now opens cleanly every time.

### v1.0.5 — Anomaly Style Shard Shop, Smarter Starship Flight, Flagship Hull Damage & Anti-Farm Warp Timer
- **Anomaly Style Shard Shop & Balanced Shard Economy**: All 10 anomaly forms now unlock through a Chroniton Shard Shop (`250 ◆` to `2,000 ◆`) paired with world conquest, Flagship, and Sector 001 mastery milestones. Routine street clutter no longer drops Shards and Shard bonuses stack cleanly so unlocking every form feels earned.
- **Livelier, Smarter Starship Flight (Balanced for PC & Mobile)**: Enemy starships now bank into turns, weave vertically, and execute periodic impulse flanking sweeps—while keeping their exact same fair weapon speed and damage. Close-range evasion stays catchable (especially tuned for phone touch controls on the APK), and the instant a ship enters your gravity pull it locks straight into the devour sequence.
- **Visible Flagship Hull Damage**: Every time a Flagship takes heavy damage or warps away to escape, persistent scorched hull breaches with flickering molten embers, trailing dark plasma smoke, and crackling electrical sparks stay burned onto its hull until you finish it off.
- **Planetary Enforcer Dreadnought (Anti-Farm Enforcer)**: Once every building in a sector is destroyed, new convoys, meteors, fissures, and reinforcements stop spawning so empty maps can't be farmed forever. Linger too long after clearing all objectives and a **world-covering colossal flagship** warps overhead, blanketing the colony in eclipse shadow before firing an orbital lance that shatters your anomaly back to baseline starting diameter for the next wave (while keeping your world destruction and conquest intact!).
- **Clearer Active Ability (`[SPACE]`) Feedback**: Pressing Spacebar now shows bold confirmation banners, stronger shockwave/cloak visuals, and a helpful prompt if you haven't equipped an Active Power yet.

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
- **Bluetooth / USB Controller (PC & Android APK)**: Left Stick / D-Pad to steer • Right Stick to orbit/pitch camera (`R3` reset) • `L2/LB` & `R2/RB` zoom • `A/Cross` Active Ability & Confirm • `Y/Triangle` Warp/Ping • `X/Square` Upgrades • `Select` Quadrant Map • `B/Circle` Back • `Start` Pause

## Build an Android update

Install Python 3, JDK 21 with `java` and `javac` on your PATH, Android SDK Platform 36, and Android SDK Build Tools 36.0.0. Set `ANDROID_HOME` to the SDK directory. From the repository root, run the build with the intended version name and a version code higher than the currently published APK. For example, the next version after v1.0.21 (code 22) could be:

```sh
python3 android/apk.py build --version-name 1.0.22 --version-code 23
```

The build downloads pinned, checksum-verified copies of Three.js and Tailwind and bundles them with the game. The version flags apply to the packaged manifest. The source manifest and web build stay unchanged. The aligned, unsigned APK goes under `android/build/`.

On the machine that holds the original release keystore, sign the APK with `apksigner` from Build Tools 36.0.0. Use the original release alias if the keystore contains multiple keys. Keep the keystore and its passwords outside the repository.

```sh
apksigner sign --ks /path/to/release.keystore --out android/build/StarTrekQuantumAnomaly.apk \
  android/build/StarTrekQuantumAnomaly-1.0.22-23-unsigned.apk
python3 android/apk.py verify-update /path/to/previous-release.apk android/build/StarTrekQuantumAnomaly.apk
```

Use the latest published APK as the previous release in that check. The verifier checks package ID, increasing version code, and matching signatures against the published signing certificate. Before uploading the signed APK, install it over the previous release on a test device without uninstalling, then confirm that **Continue Saved Run** and permanent upgrades still work.
