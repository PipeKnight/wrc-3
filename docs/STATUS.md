# WRC 3 — status

## 2026-12-23 · Drives a gravel and a tarmac stage

**Disc.** `SCES-51684` v1.01 PAL, 32 files, ISO SHA-256
`28c7d5fc4e18de87e328f7fd307e2a34ee014d63538e7ac9afc2757e4e332fed`, boot ELF
`7bc54751fb52bf15c4bff6abc5fc29cff1cc825a109b7ef9fd86f1577552a4cb` (801,456 bytes). The download is labelled PT-PT;
the game starts in English with a language selection. No independent retail hash to compare with.

**Code.** The boot program is packed (`0x00400000`, entry `0x00400008`), so the static pass covers the loader and
the game is translated while it runs. Coverage, rejected seeds and unsupported instructions of the unpacked
game are not measured. No dispatch misses in the runs below.

**Observed.** Headless, Vulkan renderer on the RTX 4000 at 1×, scripted pad, blank card.
- Logos, language, title, intro film, main menu ([boot](../tests/boot.sha256), 30 captures).
- Quick Race: Cyprus SS9 Kellaki/Foinikaria, 3.5 km, gravel ([12 captures](../tests/cyprus-ss9.sha256), frames 4552–5150).
- Time Trial: class, car, driver, rally, stage and setup menus, then Monte Carlo SS1 Prunières/Embrun, 9.4 km, an
  asphalt rally with snow at the roadside ([36 captures](../tests/monte-carlo-ss1.sha256), frames 5901–9500).
- On both stages the timer runs, pace-note icons appear and the car accelerates. It is not steered, so it crashes and
  the game shows WRONG WAY. All three capture sets repeat exactly after a clean rebuild with the current patches.

**Fixed.** Large dark polygons covered the stage until `PS2_VU_DEFER_XGKICK=1` was set. The same saved state with
the setting off and on ended on the same cycle. `tools/probe.py` now sets it.

**Open.** Neither stage has been finished: split times, the classification and whether pace notes match the corners
are not checked. Not tested: saves, sound output, software renderer, speed, controllers, other languages.

**Next.** Steer a full stage, then compare splits with the final classification.
