# Changelog — Star Trek: Quantum Anomaly

All notable updates written in plain English so anyone can see what changed and why without reading code.

---

## v1.0.21 — Distinct Faction Building Architecture Across All 12 Worlds & Exact 3× Flagship Firepower
- **Faction-Specific Procedural Architecture (`getArchStyle()`)**: Overhauled `buildOutpostPod()`, `buildBioDome()`, and `buildTower()` to generate unique architectural silhouettes for all 12 Star Trek worlds (**Borg** perforated cubes & brutalist monoliths, **Vulcan** stepped sanctuaries & pagoda spires, **Klingon** spiked gothic keeps & horned fortresses, **Romulan** sweeping crescent wing-towers, **Cardassian** ribbed cobra-hood monoliths, **Andorian** clustered ice-crystal spires, **Dominion** sharp polaron pyramids & citadels, **Ferengi** overhanging commerce towers, **Bajoran** arched terraced rotundas, **Risa** cantilevered sky-deck pavilions, **Gorn** stepped sandstone ziggurats, and **Federation** sleek geodesic bio-domes) while preserving 100% of existing race textures, colors, and instanced performance.
- **Exact 3.0× Flagship Weapon Damage**: Scaled Flagship base weapon firepower to exact `3.0×` standard starship damage (`spawnBossFlagship` & `loadRunState`) with matching `1.22×` torpedo scaling so both phasers and torpedoes deal exactly triple regular starship damage.

## v1.0.20 — 3D Energy Silo Explosions, Darker Flagship Smoke & Between-World Upgrade Menus
- **3D Energy Silo Fireball Explosions (`spawnEnergySiloExplosion`)**: Added an expanding 3D plasma fireball, white-gold core flash, radial flying sparks, rising dark smoke plume, and twin shockwaves whenever an Energy Silo is destroyed remotely by **Klingon Disruptor Aftershock**, **Subspace Shear**, **Obsidian EMP Blast**, or **Pah-Wraith Fire Cave**.
- **Darker & More Prominent Flagship Smoke**: Darkened hull smoke sprites to deep charcoal-black (`0x05070c`–`0x161b26`), boosted opacity (`0.92`), enlarged plume scale & linger time, and increased cloaked-Flagship smoke trail visibility.
- **Between-World Menus on Star Chart & Pre-World Briefing**: Added **TECH TREE** and **STYLES** buttons directly inside `#starchart-modal` and `#briefing-modal` (layered at `z-50`) with clean `← BACK TO STAR CHART` / `← BACK TO BRIEFING` return navigation and instant pre-breach stat sync.
- **Smooth Enforcer Countdown Continuity**: Removed the abrupt 10-second clock snap and duplicate Red Alert popup when completing the final objective during an active 30-second Enforcer countdown; the remaining time now counts down smoothly without jumping.

## v1.0.19 — Removed Reset Tech Button
- **Removed `RESET TECH` Button**: Removed `#btn-tech-reset` and its handler from the Chroniton Tech Tree modal to eliminate accidental upgrade wipes without refund.

## v1.0.18 — Cloaked Flagship Smoke Trails After First Escape & Second-Encounter Cloak Failure
- **First-Escape Cloak Retention with Visible Smoke Trail**: Updated Romulan and Klingon Flagship stealth progression so after sustaining their first hull damage and escaping (`postFirstEscape`), they can still re-cloak—while emitting boosted dark plasma smoke & glowing embers visibly through their cloaking field in 3D space so players can hunt them down by their leaking trail.
- **Permanent Cloak Failure on Any Subsequent Damage**: Tracking down the smoking cloaked Flagship and inflicting any additional damage after the first encounter (or dropping to final hull stage) permanently disables its cloaking device (`cloakDisabled`) for the remainder of the fight.

## v1.0.17 — Harder-Hitting Stealth Flagships, Clean Minimal PC HUD & Uncut Star Trek HUD Labels
- **Heavier Flagship Weapon Firepower**: Raised Flagship Boss base weapon damage from `1.18×` to `1.65×` standard starships (for both fresh spawns and resumed saves), upgraded Flagship torpedoes (`1.35×` damage, `1.45×` warhead scale, larger `18m` shockwave & stronger hit shake), and added a triple-strand heavy phaser lance visual.
- **Default-Cloaked Stealth Flagships, Minimap Invisibility & Damaged Cloak Failure**: Romulan and Klingon Flagships now deploy cloaked by default and stay completely hidden on the Tactical Minimap (while weapon beams/torpedoes remain visible in 3D space so you can trace strikes back to their origin). Approaching with your gravity pull disrupts their cloak, and once damaged (`>=12%` stage drain or stage breach), their cloaking device permanently fails (`cloakDisabled`) so they stay visible for the rest of the encounter.
- **Minimal PC Desktop HUD Parity**: Hid the 5 bottom-right menu buttons (`MAP`, `POWERS`, `TECH`, `STYLES`, `SFX`) on PC desktop too (accessible anytime via Pause Menu `Esc` / `P`) and displayed the live Chroniton Shards pill (`◆`) in the top bar on PC as well as mobile.
- **Uncut Top-Bar Rank Title & Theme-Consistent Labels**: Widened `.lcars-top-accent` (`max-w-[62rem]`) and removed rank truncation on desktop so long titles like `LEVEL: CELESTIAL DEVOURER` never clip with ellipses, and replaced `"VOXELS"` with **`MASS SCORE`** (plus removed `"voxel"` from the Main Menu blurb).

## v1.0.16 — Expanded 8-Node Tech Tree, Horizontal Starship Siphon Reach, Power-Ranked Style Shop & Directive Payout Rebalance
- **In-Run Orbital Gravity Well + Tech Tree Horizontal Siphon Reach (`0/8`)**: Kept **Orbital Gravity Well** as an in-run Level-Up perk to unlock vertical ship devouring, while turning the Tech Tree node into **Orbital Siphon Reach (`0/8`)**, extending horizontal starship & flagship capture reach by `+4.5m` per rank (up to `+36m` standoff snare + tether pull boost) and extending cloak disruption reach.
- **Expanded 8-Node Chroniton Tech Tree (`68` Ranks)**: Expanded caps on `Graviton Amplifier (0/10)`, `Warp Slipstream (0/10)`, `Subspace Seed (0/8)`, and `Dilithium Harvester (0/10)` and added 3 brand-new permanent nodes: `Event Horizon Armor (0/8)` (`-5%` weapon damage/lvl), `Chroniton Cooldown Matrix (0/6)` (`-6%` Active Ability CD/lvl), and `Omega Resonance Core (0/8)` (`+8%` Hole XP & Omega Infamy XP/lvl).
- **Power-Ranked Anomaly Style Shard Shop**: Audited all 10 styles by real mechanical advantage—repricing `Obsidian Coil` (`+18%` speed) down to `300 ◆` early tier, ordering mid/high tiers cleanly (`Wormhole 450`, `Crystalline 650`, `Genesis 850`, `Great Link 1,050`, `Q-Grid 1,300`, `Pah-Wraith 1,550`, `Transwarp Conduit 1,850`), and elevating silo-immune `Doomsday Maw` to the pinnacle `2,200 ◆` Sector 001 mastery unlock.
- **Rebalanced Directive Base Shard Ladder**: Tuned base Chroniton Shard payouts to create a true 2× Flagship Boss gap (`Crew / Combo: 8 ◆`, `Clean Buildings: 10 ◆`, `Turrets / Patrols / Fissures: 12 ◆`, `Evac Shuttles: 15 ◆`, `Regular Starships: 20 ◆`, `Flagship Boss: 40 ◆`).

## v1.0.15 — Ultra-Clean Minimal Mobile HUD (Horizontal & Vertical), Top-Bar Hole XP & Corner Flagship Bar
- **Stretched Slim Horizontal Top Bar with Inline Hole XP & Shards**: Expanded `.lcars-top-accent` horizontally in landscape phone mode to embed a compact inline `XP` progress bar and Chroniton Shard pill right inside the single-row top strip—eliminating the separate bottom-left XP card while keeping total top-bar height slim (~42px).
- **Stripped-Down Flagship Boss Bar**: Removed the percentage pill and verbose helper subtitle so `#boss-bar-wrap` displays only the Flagship name and integrity bar across all devices, anchored cleanly into the empty top-left corner in landscape phone mode.
- **Removed Mobile HUD Menu Clutter**: Hid the 5 bottom menu buttons (`MAP`, `POWERS`, `TECH`, `STYLES`, `SFX`) on both landscape and portrait mobile layouts (accessible anytime via Pause Menu), moved `HOSTILES` cleanly below `DIRECTIVES` in top-right landscape, and kept the Tactical Minimap untouched.
- **1-Line Micro-Ticker Toasts & Flush `ROTATE` Camera Controls**: Converted horizontal toasts to a sleek 1-line ticker with clean clearance below the top bar (and below Directives in portrait), renamed `SWIPE CAM` to `ROTATE`, shortened mobile Active Ability trigger labels (`TAP` / `A`), and anchored `◄ ROTATE ►` + `⊕` flush to the bottom-right corner.

## v1.0.14 — Immediate 30s Planetary Enforcer Countdown, Guaranteed Objective Resources & No-Escape Containment Lock
- **30-Second Risk/Reward Enforcer Trigger on Building Clear**: Triggered the Planetary Enforcer's flashing Red Alert arrival countdown immediately upon clearing 100% of sector buildings—even when bonus Directives or a Flagship Boss are still incomplete (**30s** window when objectives remain, tightening to **10s** once all objectives are done).
- **Capped Objective-Completion Resource Safeguard**: Kept 0-Shard Subspace Energy Fissures, capped emergency Growth Meteors, and required Starship reinforcements active during the 30-second Enforcer window whenever the anomaly is smaller than a remaining objective target, guaranteeing every objective stays completable without allowing post-clear Shard or infinite mass farming.
- **No-Escape Containment Lock on Enforcer Arrival**: The moment the Planetary Enforcer warps in overhead, it locks steering (`t >= 0.4s`) and completely jams Warp Drive escape (`WARP JAMMED • CONTAINMENT LOCK` across HUD Warp button, Pause Map, and controller shortcuts) until the orbital lance fires and resets your diameter to baseline.

## v1.0.13 — Phone Battery Saver, Pause-Menu Back Navigation, Anti-Farm Caps, Death-Run Rebound & Clean Top HUD
- **Mobile Battery Optimization**: Replaced uncapped 90–120Hz mobile rendering with a smooth **45 FPS** cap during active phone gameplay, **12 FPS** while paused or in menus, `low-power` GPU preference with `1.0×` pixel scaling, automatic Web Audio suspend on backgrounding, and `webView.pauseTimers()` in `MainActivity.onPause()` so background battery drain drops to zero.
- **Smart `← BACK TO PAUSE` Navigation**: Submenus opened from the Pause Menu now label their exit button `← BACK TO PAUSE` and return directly to the Pause Menu (via touch, `Esc`, or controller `B`) without accidentally unpausing gameplay.
- **Per-Sector Anti-Farm Caps & Death-Run Rebound Pulse**: Capped per-sector Convoys (3), Growth Meteors (6), Starship Reinforcements (8), and Fissure Shard payouts (first 4) to prevent "leave 1 building standing" infinite farming—paired with a once-per-sector **Emergency Subspace Pulse** second-wind safeguard that stuns attackers and spawns 2 recovery fissures if you are pushed to critical mass.
- **Smart Level-Up Mutation Pool & Late-Game Overflow Rewards**: Dynamically filters out maxed-out mutations (`Orbital Gravity Well`, `Event Horizon`, `Subspace Shear`, `Phase Accelerator`, `Dilithium Magnet`, `Gravity Siphon`), displays tier counters on cards, and always backfills with valuable late-game cards (`Chroniton Surge`, `Omega Infamy Spike`, `Subspace Overdrive`) so level-ups never waste a slot—plus fixed controller D-Pad targeting on `#reward-options`.
- **Compact Flagship Boss Bar & Clean Notification Stacking**: Shrunk `#boss-bar-wrap`, fixed `z-30` layering, and positioned `#toast-box`, `#size-warning`, and `#directives-panel` cleanly below the top command bar across all devices and orientations.

## v1.0.12 — Controller Options/Start Pause & X/Square Upgrades Scope Fix
- **Fixed Controller Pause & Tech Button ReferenceError**: Hoisted `openPauseMenu()` and `closePauseMenu()` out of `bindEvents()`'s local scope and routed controller `X / Square` cleanly to `#btn-tech`. Previously, `window.toggleGamePause()` and `pollGamepad()` silently threw a `ReferenceError` when calling `openPauseMenu()` or `openTech()`, preventing the GameSir/Xbox/PlayStation hamburger/Options button from opening the Pause Menu.

## v1.0.11 — Star Trek Red Alert Warning & Planetary Enforcer Extreme Orbital Zoom-Out
- **Flashing Star Trek Red Alert Banner**: Added a pulsing crimson Red Alert alert-box animation for the Planetary Enforcer's incoming countdown, arrival, weapons lock, and orbital strike warnings.
- **Cinematic Extreme Orbital Pullback & Containment Tractor Lock**: Strictly during the Planetary Enforcer arrival/lock sequence (never altering normal player zoom limits), the camera smoothly pulls back to a sweeping planetary vista (`~255m` pullback / `162m` altitude) framing the colossal dreadnought overshadowing the entire valley while crackling crimson containment tractor beams pin your anomaly in place before the orbital lance fires.

## v1.0.10 — Landscape Menu Scrolling, Mandatory Enforcer Warp-Out, Active-Planet Respawn & Realistic Foot Speeds
- **Universal Horizontal / Landscape Menu Scrolling**: Enabled native vertical touch scrolling across all overlay menus (Star Chart, Main Menu, Briefing, Loadout, Tech Tree, Shard Shop, Devour Codex, Pause, SFX, and Game Over) in landscape phone mode, and laid out the Star Chart map and target inspector side-by-side so every control is reachable.
- **Mandatory Galactic Star Chart Transition on Enforcer Strike**: Locked movement immediately when the Planetary Enforcer's orbital lance hits, shortened the post-strike transition to 1.15s, hid the Star Chart close button, and blocked Esc/controller dismiss so you transition straight to selecting your next target world instead of staying on the cleared map.
- **Retry on Current Planet**: Updated the Game Over retry button (`RETRY <PLANET>`) and controller `A` confirm so dying restarts you on whichever planet you were playing instead of forcing a restart at Sol Outpost.
- **Slower, Realistic Colonist Foot Speeds**: Reduced pedestrian sprint, flee, and evacuation jog speeds so people on foot move considerably slower than patrolling ground vehicles.

## v1.0.9 — Controller Start / Options Pause Menu Fix (Android APK)
- **Fixed Controller Options / Start Button on Android**: Intercepted hardware controller `START` / `MENU`, `SELECT`, and `B / BACK` key events inside Android's `MainActivity` and bridged them to debounced in-game pause/map/back handlers. Tapping **Options / Start** now immediately opens the full Pause Menu overlay (and tapping again resumes) instead of temporarily freezing the screen while held.

## v1.0.8 — Compact Horizontal / Landscape Phone HUD
- **Compact Landscape Minimap**: Added dedicated horizontal-phone layout rules so rotating a phone sideways no longer enlarges the Tactical Minimap to desktop size (`104×78px` compact corner view instead of taking up half the screen height).
- **Rescaled All Landscape HUD Elements**: Slimmed down the top status bar (with non-truncated compact labels), collapsed Directives by default on short landscape heights, shrunk the XP bar, Active Ability button, centered Warp Jump pill, camera swipe strip, and bottom-right menu buttons with zero overlaps verified at `844×390`.

## v1.0.7 — Full Bluetooth & USB Controller Support (Android APK & PC)
- **Full Gamepad Integration**: Added native Web Gamepad API support for Bluetooth and USB-C controllers (Xbox, PlayStation, Backbone, Razer Kishi, 8BitDo, etc.) across both the Android APK and PC browser.
  - **Left Stick / D-Pad**: Smooth 360° analog steering with radial deadzone
  - **Right Stick**: 360° lateral camera orbit & vertical pitch (`R3` click resets view)
  - **L2/LB & R2/RB**: Smooth camera zoom out / in
  - **Face & Menu Buttons**: `A / Cross` fires Active Ability & confirms briefings/menus, `Y / Triangle` engages Warp or pings targets, `X / Square` opens Upgrades, `Select / View` toggles the Quadrant Map, `B / Circle` closes modals, `Start / Options` pauses/resumes, and D-Pad + `A` selects Mutation reward cards.
- **Android Controller Polish**: Configured the APK WebView to auto-focus for instant controller recognition and safely route `B / Circle` inside the game instead of triggering Android's exit-app back prompt.

## v1.0.6 — Warp Button & Planetary Enforcer Star Chart Hotfix
- **Fixed Post-Enforcer Freeze & Non-Responsive Warp Button**: Fixed a stale variable reference inside the Galactic Star Chart screen that caused the game to pause without displaying the Star Chart modal after a Planetary Enforcer strike or when tapping **ENGAGE WARP JUMP →**. Both the Quadrant Map and post-Enforcer warp-out now open smoothly with zero freeze.

## v1.0.5 — Anomaly Style Shard Shop, Smarter Starship Flight, Flagship Hull Damage & Anti-Farm Warp Timer
- **Anomaly Style Shard Shop & Tighter Economy**: Replaced instant score unlocks on all 10 Anomaly Styles with a Chroniton Shard Shop (`250 ◆` to `2,000 ◆`) gated by world conquests, Flagship kills, and conquering Sector 001. Removed Shard drops from street clutter and Tribbles, tuned base payouts, and switched Shard multipliers to additive stacking so progression stays meaningful across long runs.
- **Energetic Starship Flanking AI & Mobile Balance**: Starships now cruise faster, bank smoothly into flanking paths, swoop gently in altitude, and perform periodic impulse sweeps to new firing angles—while keeping the exact same fair weapon cadence and damage. Ships cannot outrun you at close range (with extra mobile-friendly tuning and pull-lock forgiveness on the APK), and entering your gravity well immediately locks them into the existing devour pull animation.
- **Persistent Flagship Hull Scars, Smoke & Sparks**: Damaged Flagships now accumulate glowing charred hull breaches, rising dark plasma smoke trails, and crackling electrical sparks across every warp escape so their battle damage is unmistakably visible as you hunt them down.
- **Planetary Enforcer Dreadnought & Anti-Farm Protocol**: Clearing 100% of buildings halts new Dilithium Convoys, Orbital Meteors, Energy Fissures, and farmable spawns. If you linger past the 10-second warning after clearing the sector, a colossal world-covering faction dreadnought warps overhead, casts an eclipse shadow across the valley, and fires a one-shot orbital lance—resetting your anomaly diameter back to baseline for the next wave while preserving 100% of your world conquest and destruction.
- **Improved Active Ability (`[SPACE]`) Feedback**: Fixed Spacebar focus/code handling, added unmistakable cloak shimmer and double shockwave effects, and added an instant status banner (including a clear prompt if no Active Power is equipped yet).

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
