# What carries over from WRC: Rally Evolved

Source: the sibling repository at `682fea5` (v0.2.24). Its engine comes from the same studio, one
(WRC 4) or two (WRC 3) seasons later. Nothing below is confirmed on these discs until STATUS.md says so.

| Finding in Rally Evolved | What to check here |
| --- | --- |
| Boot ELF was a packed loader (entry `0x00642848`, empty executable segment at `0x00100000`), so code is translated while it runs (`PS2_EE_LIVE`) | Entry and segments of each ELF |
| VIF1 handler waits on `GIF_STAT.OPH/APATH`: blank screen after 17 primitives | `gif-path3` patch; count primitives before calling a hang |
| Intro expands fields from its own surface: vertical streaks | `gs-field-snapshot` patch; look at the first movie |
| IOP start-thread stacks leaked, `IOP_SNDM` allocations failed | `iop-loader-stack`, `iop-thread-start`, `iop-module-names` |
| Car shadows flickered or were cut | `shadow-mask-filter`, `shadow-receiver-depth` |
| `PS2_LANGUAGE=1` needed, otherwise menu labels were missing | Same symptom in menus |
| `PS2_INTERP_RANGE=00257220,00257600` for SCES-53247 | Address belongs to that ELF. Do not reuse. |
| `PS2_WIDE_CAMERA` patches guest addresses of that game | Kept only because later patches need its context. Leave it off. |
| Data in `DVD.BIN` (index) and `DVD.DAT` | Archive layout of these discs |

Dropped from the 77-patch stack: achievements, driving labels, Windows ZIP times.

## Menu route in Rally Evolved (PAL frames)

Language 1900, autosave prompt 3850 and 4180, profile name 5500–7060, then Drive → Single Stage →
WRC → default car → Monte Carlo SS1 with a cross every 600 frames from 8900; throttle from 13600.
Use the same order as a first guess: language, card prompt, name, single stage.

## Test stages

One gravel and one tarmac stage in WRC 3, as in Rally Evolved's Finland (gravel) and
Monte Carlo/Germany (tarmac) runs. Check pace notes against corners and splits against the result.
