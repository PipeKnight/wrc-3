# WRC 3 — status

## Since 1.0.4, not released yet

- **The game's files never go into the folder of another game.** Somebody who chose the folder of another of my ports got this game's folder inside it, and deleting the other game then took this memory card along. Such a folder and everything in it are
  refused now, in the window and with `--move`. A game that was only set up is known by the first line of "About this folder.txt". Found by my Wangan Midnight port; `packaging/GameFolder.cs` has the repair of my engine ps2nr (b0b2f75). One thing is new here:
  that line also keeps the game's own folder its own when somebody renamed the memory card in it, and a folder from before that text is known by its usual name (ps2nr ec45b92, found by my Battle Gear 3 port). `tests/windows_folder.py` has all cases. **Open:** its first run, which needs Windows.
- **After 1.0.5: the log of a setup with Python 3.9 names a fault of the setup itself.** `traceback.format_exception` with the error alone needs 3.10, so the log would have shown that mistake instead of the real one. Found by Rumble Racing. `tests/test_python39.py` looks for such calls in
  all packaged scripts, and GitHub now checks the Mac package with Apple's Python. **Open:** the first run there.
- **The setup works with Python 3.9**, the version that Apple delivers. Only the folder for the time being needed 3.10. `tools/scratch.py` and its test are from my engine ps2nr (5befb5e), unchanged. GitHub runs that test and loads the player's scripts with Apple's Python. **Open:** a whole setup with it.
- **No Windows start looks through all PowerShell modules.** The script that runs at every start loads the two modules it needs by name, as my engine ps2nr does (f8e0c26).
  Here the start program already names Windows' own modules only, and on one Windows 11 PC the line made no difference (half a second with and without it).
- **The long translation goes on where the setup was interrupted.** It compiles a few very big libraries, ten minutes to an hour, and began again from nothing each time. `patches/ee-live-resume.patch` names the files after what they are made from and no longer after
  the time of day, so that a compiler cache can know them, and notes a checksum with every finished file and library. `tools/desktop.py` keeps the folder; only what agrees with its checksum is used again. In the game itself nothing of an interrupted
  translation is kept, as before. The bar now moves with every big library; it stood still after the first. `ps2resumetest` needs no game and no compiler, and the check of the packages runs it on all three systems. On Windows it works in a folder whose letters the
  system's code page lacks, and is itself started from one, as on GitHub: there the first form of the test did not find its own program. The resuming was right.
  Seen with the real disc on Linux, without a compiler cache: ended by force after 1,050 seconds, after the first stage was translated, it was ready in the second part (669 seconds). Both libraries of the first part were used
  again and no program went on alone. A saved game then gave the same 68 pictures as in 1.0.4, and nothing was translated again. A stop in the middle of a library was tried in WRC 4, which has the same change.
  **Open:** sound, and the same on Windows.
- **A slow computer no longer loses a step of the setup to a time limit.** The long translation ended after 90 minutes in all and the setup with it. The unseen race ended after an hour, and the game then compiled all its vector programs while playing. Now only
  an hour without a new picture, program, file or log line ends them. Looks are counted, not the clock, which also runs while the computer sleeps. The limit for preparing the graphics card (ten minutes) counts from the last log line, too; a stop there only makes
  the first start longer. Found in Tourist Trophy. Tried with a made-up game and a made-up clock (`tests/test_tools.py`); the old code fails these tests. **Open:** a setup on a computer that really is this slow. The engine itself still gives up when one batch of
  vector programs takes ten minutes.
- **A start window on Windows.** It asks for the disc image and offers full screen, resolution, VSync, controls and the graphics interface, all options that `tools/desktop.py` already had. The choices are kept in `start.txt` in the data folder. It can be
  switched off and comes back with Ctrl or `--settings`. `packaging/StartWindow.cs` is the file of my WRC II Extreme port, unchanged (e14a55c); what it offers was first in WRC: Rally Evolved. An option on the command line, as RecompLauncher gives them, never opens it.
  Tried on Windows 11 with the program built from the sources and stand-ins for the build tools and the game (`tests/windows_folder.py`, `tests/windows_launcher.py`): every choice reaches the game, a wrong image is refused, and choosing and moving the
  folder work as before. **Open:** the window of a finished package with the real game, and other display scalings.
- **Auto waits for the compiler.** While vector programs are still being compiled, the game runs slowly, and Auto took that for a slow graphics card: it went to 1x and stayed there. Pictures with many programs still in the slow way no longer count, for a
  minute at most. `patches/auto-compiling.patch`, from my TOCA Race Driver 3 port (61414bf) by way of WRC II Extreme. `ps2autoscaletest` needs no game, and the check of the packages runs it on all three systems. **Open:** the limit of 200 slow calls a picture was measured in TOCA Race Driver 3, not here.
- **A page "Display settings" in F1**: full screen, window size, VSync on or off, less input lag, and the pictures a second in a corner. Kept in `keys.ini`; what the launcher or a variable sets wins and locks its line; without a choice nothing changes.
  `patches/f1-display-settings.patch` is Rumble Racing's, `patches/window-size-format.patch` Kaido Racer's, both unchanged; `patches/window-size-game-wide.patch` is new.
  The window sizes follow the picture: when the game's own option switches to 16:9, a window of one of the offered sizes gets wider, also at the next start; one pulled by hand stays. `ps2displaysettingstest` needs no game, and the check of the packages runs it on all three systems; `ps2padtest` passes as before.
  **Tried in windows of the real game** with real keys, on Linux, drawn by the processor and by a software card with Vulkan: one size larger, VSync, less input lag and the speed go into `keys.ini` and are there at the next start; a size given at the start stays and locks its line;
  the window follows the game's own 16:9. **Open:** full screen from this page, Windows and macOS, and a real graphics card.
- **Picture format: 4:3, 16:9 stretched, or a wide race camera** (F1, Display settings; the start window; RecompLauncher). With the wide camera a race fills a window wider than 4:3 and shows more of the road, the menus keep their shape, and the displays are moved
  together so that they keep theirs. `patches/wide-while-driving.patch` is WRC II Extreme's (2aa5a16), fitted, with `patches/game-format-wrc2.patch` below it. The game goes by one value for the shape of its picture; the patch writes the window's shape there
  while a race is drawn. New is how a stage is known: an object that exists only while a stage is loaded; its maker sets a byte and its end clears it. That code occurs once in this game and not in WRC 4, and the byte agrees with 16 kept states (menus, results, races, replays); the service area before the shakedown, a scene in 3D, counts as a stage. `ps2formattest` has both, with made-up memory.
  **Tried in windows of the real game**, on Linux, drawn by the processor: chosen in F1 while driving the window gets wide, the car keeps its shape and there is more road, also at 21:9; menus and the car menu stay 4:3, races, replays and their pause menu are wide; the start takes the choice and keeps it.
  After a change the view follows about a tenth of a second later: for that moment the picture is stretched or squeezed. **Open:** a real graphics card, Windows and macOS, split screen, and a whole stage.
- **The disc image is read beside the game**, by a thread of its own, so a slow or sleeping disk holds picture and sound less often. On by itself when somebody plays in a window; `PS2_DISC_BESIDE=0` turns it off. `patches/disc-beside.patch` is from my engine ps2nr (dfd8b2b5), fitted.
  Against 1.0.4 with the real disc, without a window and with the reader switched on: the start through the menus into a race (8,000 fields, 160 pictures) and a saved drive (600 fields, 12 pictures): pictures, sound and length are the same, also with a disk made to take 120 ms longer at every fifth read. `ps2discbesidetest` needs no game, and the check of the packages runs it on all three systems.
  **Open:** a disk that really sleeps or is slow, Windows and macOS.
- **Helper threads on Windows, on trial.** `--helper-threads on`, also in the start window and for RecompLauncher, lets two more threads share the work of drawing. They are on by default on Linux and stay off on Windows, so nothing changes for
  players who leave it alone. The setting and its test are from my WRC II Extreme port (6db64d9). On Linux with an NVIDIA card, four slow cores and falling snow in Sweden they made 54 and 55 pictures a second into 65 and 69 at 2x, and 38 and 44 into 56 and 58 at 3x.
  `helper-wait.patch`, unchanged from my Rumble Racing port: showing a picture can send the window a message, and the window's thread was waiting for the helper, so the game could stand still for ever. Now it answers while it waits.
  A made-up program showed 300 pictures in a real window on Direct3D 12 (NVIDIA card) with a message before each; the sources of WRC: Rally Evolved 1.0.4, without the patch, stop there. The check of the packages on Windows does it with 100
  pictures on Microsoft's software device, helpers off and on, and runs `ps2tilelisttest` everywhere. That check has passed on GitHub. **Open:** the game itself with the helpers on Windows.
- **Every text of the start window has room**, and the test of the window names one that has not. Also from WRC II Extreme (b0f97b3).
- **The setup log says when and on what.** Each line begins with the minutes and seconds since the start, and the log says how long it all took. Before "Graphics card ready" it names the processor and the graphics card, as the game's own start
  reports them. From my WRC II Extreme port (f239df1); there the time of a failure stands last, here before the reason, because the start programs show a player everything that follows the reason.
- Esc presses Start and Triangle together. In WRC II Extreme that changed the view at every pause. Not here: from a saved drive, Start alone and both together give the same pictures before, in and after the pause. So the keys stay as they are.

## 2027-01-01 · Version 1.0.4, published

Built from `1d72d2e`. Checked on Linux with the real disc: the update over the published 1.0.3 keeps card, keys and quick save, 68 of 68 pictures of a saved game are the same; a drive of 26 seconds has the same pictures and sound; ten starts with the settings
of RecompLauncher, a setup that fails and the finished Windows program under Wine passed. Not tested: real Windows, AMD or Intel cards, the Mac package beyond its files, a start from RecompLauncher itself. What is new since 1.0.3:

**Choice of the folder on Windows.** The first start asks where the game's files go; before, they went to `%LOCALAPPDATA%` on drive C. `packaging/GameFolder.cs` and `tests/windows_folder.py` are those of my The Fast and the Furious port (7339adb, bfea995).
The program looks beside itself, then for the noted folder, then at the place of the older versions, which stays in use without a question. `--move` or Shift at the start moves everything, `--where` lists it. With `--data-dir`, as RecompLauncher starts the game,
nothing changes. The key of a finished build leaves out the compiler's own folder, so a moved installation needs no new setup. An installation of 1.0.3 is set up again once, as after every update.

**Clean-up after the setup.** `tools/tidy.py` with its exact list `tools/windows-tools.txt` is the one of my The Fast and the Furious port (3d87b95), which pins the same tools. When the game is ready, the setup sets the files of the build aside, starts the game once
unseen without them and deletes them, or puts them back. On Windows CMake, Ninja, the downloads and the parts of the compiler for other systems go too. Of a build made under Wine 100 MB of 385 stay. The compiler stays, because the game compiles code that turns up late.
If the game has to be compiled again, the Windows program says so and downloads about 115 MB.

**Square brackets.** In a data folder such as `New place [2]` the setup stopped with "needs clang++" under Wine, because CMake reads its own folder as a pattern. The fault has not been seen on Windows itself. CMake runs from a copy in such a case (from my Rumble Racing port, 56c21ec). The package run on
Windows sets the finished EXE up in such a folder, with the real build tools, as far as a made-up disc allows.

**An interrupted setup in a folder with square brackets.** That copy of CMake is deleted at the end of every start, but the build folder names it, so the next start stopped with "cmake ended with code 1" and never went on. Seen on GitHub's Windows in
the log of a test that passed. `tools/build.py` configures anew when another CMake runs than the last time, also if the old copy is still there but no longer whole (the common form, from my Rumble Racing port, 559d0dd). `tests/windows_first_setup.py`
asks the second start to get as far as the first, and breaks a build off twice.

**Checked with the finished Windows program and the real disc, under Wine,** in a folder with square brackets and letters of other alphabets (files of 2fbe59a): a whole setup (2,712 s on a busy machine), the clean-up (tools 920 to 375 MB,
the compiled game 96 MB, everything 470 MB), a second setup with nothing to do, two moves with the same memory card, keys and quick save, and starts before and after them without building or translating anything. The tools lay ready there, because
Wine does not run the PowerShell step; the package run on Windows downloads them. Not checked: a finished game on a real Windows PC, and pictures and sound after a move.

**Travel of triggers and pedals.** The car reacts from pressure 14 and has full throttle from 104 of 255, the brake in the same way (16 gives 4 %, 24 gives 15 to 20 %, 40 gives 37 to 41 %, 64 gives 67 %, 88 gives 88 %). It was measured with recorded pressures from a saved stage in the build of 1.0.2. Up to 1.0.3 more than half of the travel of an analog trigger or pedal
did nothing. `--controls racing-triggers` and `--controls wheel` now spread the travel over 14 to 104 (`patches/pad-pedal-range.patch`, from my Kaido Battle 2 port). The classic layout keeps its pressures. The controller tests pass in all three
layouts with and without the range (`ps2padtest`), now also the pedals of a wheel. Nobody has driven with it yet, neither with a real trigger nor with a wheel.

**Five patches that save processor time** (`vu1-processor-cleanup`, `vif-quick-commands`, `page-shifts`, `masked-unpack`, `iop-held-blocks`), the same files as in my ports of WRC II Extreme (7273f17) and the first WRC.
`vu1-cleanup-test-madd` corrects the expectation of one test. The package check runs the tests that belong to them.

**A picture's data is written straight into memory that the graphics card fetches it from** (`frame-in-place`, from my WRC II Extreme port, 7273f17) instead of being copied there. `PS2_GPU_FRAME_IN_PLACE=0` turns it off; without such memory
the data is copied as before. `ps2frameplacetest` tries that memory in the package run on every system.

**The exact sums of the vector unit without a choice for each number** (`vu1-madd-no-choice`, from my port of the first WRC, a2eb485).

**All of them together, measured** (31 December 2026, the build without them against the one with them, from two saved states: a start and a stretch with a crowd):

- Pictures: software renderer 20 of 20 the same. NVIDIA card with Vulkan at 1x, 2x and 3x: 120 of 120 the same, and 120 of 120 without the submit thread, as on Windows. The same processor cycles in every run.
- Processor time a picture, two slow cores of a busy server, median of three rounds in turn (start at 3x: two rounds with the patches, because the queue paused one):

| Scene | 1x | 2x | 3x |
| --- | --- | --- | --- |
| Start | 65.4 to 53.0 ms | 77.5 to 66.1 ms | 112.3 to 93.3 ms |
| Crowd | 74.4 to 61.9 ms | 92.6 to 70.3 ms | 100.2 to 84.1 ms |
| Crowd, as on Windows | 70.7 to 57.7 ms | 86.0 to 67.6 ms | 99.7 to 87.7 ms |

  That is 12 to 24 % less. What each patch gives alone was not measured here. Whether the game holds 50 pictures a second on two slow cores is not shown.
- Not run: Direct3D 12 or Metal with a real graphics card, and a whole stage. After the update the setup compiles the game and its vector programs again, as after every change of the patches.

**Compilers after the end, Linux and macOS.** The compilers that translate code while the game plays went on after the game was closed or had crashed, and slowed the computer until they were done. Now they end with it (`exit-compilers`, from ps2-native-recomp ad607f9 and 1c886f8). Seen in WRC 3 with software Vulkan: closed while it compiled, three compilers were left before and none now, and the game was gone 0.2 s after its last line; killed, two before and none now.
`ps2exitcompilerstest` runs in the package check. Not tested: a real crash; macOS only by that test.

**A failed setup says why.** Its last lines name the reason, the first error of the build and, if so, a program that Windows or a virus scanner stopped, a drive without programs, a lack of memory or less than 500 MB of free space. The same lines end the newest `logs/setup-*.log`,
which RecompLauncher sends with a report. `tools/failure.py` and `tests/test_failure.py` are those of my Rumble Racing port (0406719), with the idea and the error codes of Windows from my WRC: Rally Evolved. A runner that is gone or may not start now ends the setup; before,
a virus scanner that removed it went unnoticed until later. GitHub's Windows runs the finished EXE into a build that fails and into tools that cannot be installed. The codes of Windows for blocked programs are only simulated; nobody has tried a real virus scanner.

**The packages.** The tools that make the AppImage come from releases that stay as they are; the files used before are replaced now and then, and then no package can be made. The finished AppImage has to hold exactly the files it was made from (both from my Rumble Racing port, 6940504).
A clean-up that was ended by force no longer leaves a temporary folder behind (from my WRC II Extreme port, 96eb32c).

**A disc image that was cut off is refused.** The setup compares the image with the end of the last file on the disc and names the file and both sizes. Before, such a copy started and the game waited for ever at the first file behind its end. The check is that of my Kaido Racer port;
empty sectors missing at the end of a copy are no fault.

## 2026-12-31 · Version 1.0.3, published

1.0.3 is out since 31 December 2026, built from `761ceb0`. The published files were downloaded again and are the checked ones, byte for byte. What was checked is below.

**Vector programs in the setup.** `tools/vu1.py` takes the programs of the second vector unit from the game's memory, one second after power-on, and the build compiles them in: the starts seen while driving WRC 3 and WRC 4, the ones the same programs have in
WRC: Rally Evolved, the head of every program and each place where the game goes on after a pause. For this game that makes 596 starts in 44 programs. So the unseen race of the setup has fewer left to compile. A start that is still missing is compiled while playing, as before. The search rule of my
WRC II Extreme port (e15b7bb) finds the same modules here.

**Second start.** The start tool holds the lock of the setup folder while the game runs, so a second start waited in silence. The holder now writes down whether it sets up or plays; a second start waits for a setup and says so, and ends with code 3 while the game runs
(after my Enthusia port, ce7df8e).

**Progress.** The translation of the unpacked game was meant to be counted since the first version, but the setup looked one folder too high and stayed silent, 280 seconds on the test machine. Now the setup counts its files, the steps of the translator and the runner, the pictures of the unseen race and the seconds of the graphics card, and speaks up after five seconds at the latest when something has moved (after my Enthusia and Bomberman Kart ports).

**Letters in the folder's name.** On Windows, Python read the output of the translator in the old code page, and the translator writes in UTF-8. So some letters in the path of the data folder, such as a user's name, stopped the setup: every letter that the code page lacks, and some that it has. Now every part of the setup uses UTF-8 (from my Rumble Racing port, 0f781df, where GitHub's Windows showed the fault and the cure). The package check uses a folder with Ł and И.

**Everything ends together.** `tools/together.py` is the one of my first WRC port (e7a758f): it ends the whole tree of programs, also compilers that Ninja put into groups of their own. On Windows the EXE ties what it starts to itself (after my Battle Gear 3 port,
cef1aaa); `tests/windows_launcher.py` checks that and the input that it hands on. When the setup or the game ends by itself, the EXE lets go of the rest first (after my R: Racing Evolution port, be22391): an editor that the player opened with `keys.ini` from the F1 menu
belongs to the same group and would be closed with unsaved text. The setup's own group could do the same when the game was played right after the setup; up to 1.0.2 it still can, and `let_go()` (Battle Gear 3 port, 2947634) prevents it.

On Windows, if Direct3D 12 falls back to the older FXC shader compiler, startup now skips shaders for unused resolutions. The first manual switch to a different scale can take longer. Auto keeps its fast return to 1×. DXC, Vulkan and Metal keep their existing behavior.

## 2026-12-29 · 1.0.2 published, and the check of its files

1.0.2 is out since 29 December, built from `e8910a8`. Before that, the finished files went through a check on Linux with the real disc. No fault was found. Only the tools for setup and start changed, so it was shorter than that of 1.0.1.

- **Files.** The Linux packages hold the same files as a build made separately from the same commit. Against 1.0.1 only the version, its description and three Python files differ. The EXE (under Wine) and the Linux package take the real disc and refuse the one of WRC 4. The contents
  of the Mac files were checked.
- **Setup and starts.** A whole setup from an empty folder, two starts, every launcher setting and a stretch of a stage on an NVIDIA card passed.
- **Update over 1.0.1.** The new setup took 797 s on a busy machine and prepared 239 vector programs. Memory card, changed keys and quick save stay the same byte for byte, the old build is removed, and nothing is translated again at the start. A quick save made while driving with 1.0.1 loads in both
  versions with the same pictures. The saved rally loads and goes on to the start of SS2: all 68 pictures are the same as in the check of 1.0.1.

Not covered: the game on a real Windows PC, the way from RecompLauncher through the EXE into the game, a start on a Mac, AMD and Intel graphics, and the test by hand.

## 2026-12-29 · Version 1.0.2

**"The request is not supported" on Windows.** A launcher without a console can leave an input handle that Windows refuses to duplicate. Python does that as soon as the output of a program is redirected and its input is not named, so the start of the game
could fail with error 50. A player reported it for two other ports. Every start of the setup and of the game names its input now. `tests/test_input_handle.py` starts a program through the port's own start function with such a handle, with and without the
correction; it needs Windows. All four tests of the file passed on Windows 11. Not tried: the whole way from
RecompLauncher through the EXE into the game.

The setup that is closed while it unpacks a download needed no repair here: it puts each part in place only when it is complete. The published 1.0.1 of WRC 3 went on after such an interruption. A start without a sound driver works since 0.1.1.

## 2026-12-28 · 1.0.1 published, and the check of its files

1.0.1 is out since 28 December, built from `20ce804`. Before that, the finished files went through a full check on Linux with the real disc. No fault was found.

- **Files.** The Linux packages hold the same files as a build made separately from the same commit, and the EXE holds the same sources. The EXE (under Wine) and the Linux package take the real disc and refuse the one of WRC 4. In the Mac files the
  contents, version, icon and launcher profile were checked; the ZIP and the DMG hold the same app.
- **Setup and starts.** The whole setup from an empty folder passed (1,051 s on a busy machine, 239 vector programs prepared), then two starts, every launcher setting and a stretch of a stage on an NVIDIA card.
- **First start.** With an empty driver cache the shaders of the chosen resolution took 11.3 and 11.6 s, with "Preparing the graphics card" on the screen; 0.3 and 0.2 s at the next start.
- **Sound.** 3,600 frames with the same presses, through the language screen and the title into the menu: what the sound chip puts out is the same as in 1.0.0, byte for byte. The sound device got it without a gap in both versions. The
  logos and the language screen are silent in both. Nobody listened to it.
- **Update over 1.0.0.** Memory card, changed keys and quick save stay the same byte for byte, the old build is removed, and nothing is translated again at the start. A quick save made while driving with 1.0.0 loads in both versions with the same
  pictures. The saved rally loads and goes on to the start of SS2: all 68 compared pictures are the same as with 1.0.0.

Not covered: a real Windows PC, a start on a Mac, AMD and Intel graphics, and the test by hand.

## 2026-12-28 · Version 1.0.1

**The first picture comes sooner.** A player of my Rally Evolved port waited minutes behind a black window on Windows, and this port had the same fault: it built the shaders of 1x, 2x, 3x
and 4x before its first picture. Under Direct3D 12, the default on Windows, a part of that comes back at every start and cannot be prepared by the setup. `patches/programs-later.patch` from
the port of The Fast and the Furious builds only the chosen resolution first, says "Preparing the graphics card" in the window and builds the others in the background. For Intel graphics
it also prepares the shorter programs for 32-bit pictures at 1x. `patches/old-compiler-last.patch` from the Rally Evolved port takes Vulkan before the old shader compiler of Windows, which can need minutes.
Time to the first picture on Linux with an NVIDIA card on a busy test machine, median of six starts in turns with 1.0.0: 37 s before and 9.5 s now with an empty driver cache, 2.1 s and 1.7 s with a
filled one. A paused stage at 1x and at 3x looks the same in both versions to the last pixel, whether 3x was ready, chosen before it was ready, or left again for 1x. A whole setup with the real disc, unit tests and `ps2padtest` passed.
Measured with the Rally Evolved port, which has the same graphics part, on two slow cores under Wine with an NVIDIA card: shaders before the game runs, Direct3D 12 with DXC, 35 s before and 7 s now at
the first start, 23 s and 5 s at the second. Not tested: a real Windows PC, a Mac.

**The session log reaches RecompLauncher** also through the output of the program, so that every report holds it. A unit test covers it.

## 2026-12-27 · Version 1.0.0

**How to leave the game.** `patches/start-hint.patch` from the Rally Evolved port shows "F1: menu and quit" once per start, for five seconds after about a second of pictures. Seen at 1280x720 and at 640x480: it stands
above the logo text and covers nothing. Without a usable graphics card it comes after the note about the card.
`PS2_START_HINT=0` leaves it out. `ps2padtest` covers the rules.

**Slow seconds in the log.** `patches/slow-seconds.patch`, made for the Enthusia port, in the form of Kaido Battle 2: one line for each second below 95 % of the speed, at most 600.

**The setup goes on without prepared vector programs.** From the Wangan Midnight port. The game is built by then, so a failure or a timeout there no longer ends the setup; the game
compiles these programs while it runs. A unit test covers a runner that is missing and one that fails.

**Options without `--disc`** take the disc image that the player chose at the first start, on every system. From the Kaido Battle 2 port. Before, a start with only an option stopped with an error.

**New default keys.** `patches/driving-keys.patch` from the Rally Evolved port. The game's page for player 1 names throttle and brake on the right stick as well. Tried in a quick race: right stick up
speeds the car up, down brakes and reverses, and in the main menu neither does anything; Start and Triangle together pause and go on, and the view stays. In the menus Triangle goes back, alone and together with Start. R2 is a second handbrake. L2 showed no effect,
and Select none while the car rolled, so no key is described for them. `ps2padtest` passed: 196 checks, 198 with the racing triggers. Nobody has driven with these keys by hand yet.

**No usable graphics card.** `patches/no-software-card.patch` from the Enthusia port, where a player's computer crashed at the start: Windows had only Microsoft's Basic Render Driver to offer. The
runner passes over a card that a program only plays. Its own software renderer draws, and a note over the picture and the setup name the cause. Five starts of 200 frames on Linux: without a driver,
with a software driver, the same asked for by name, with `PS2_GPU_SOFTWARE_ADAPTER=1`, and with an NVIDIA card. The note was seen on a screen and was gone after 12 seconds;
that is Wangan Midnight's correction, the first form of the patch never took it away. `tools/check_package.py` now also starts the runner as a player does, without choosing
an API. The setup step for the card does without a window on a Mac, where it could not work before. Not tried on Windows or a Mac with this game.

**Wide race camera.** `patches/wide-game-format.patch` from the Rally Evolved port: the camera also works when 16:9 is chosen in the game. This port does not offer that camera yet, so players
notice nothing. `ps2formattest` passed; the camera itself was only compared in Rally Evolved.

**Folders with unusual names on Linux.** The setup failed when the data folder's path had characters such as `:`, `,` or `[` in it.
`patches/any-folder.patch` quotes the paths in the runtime's build files, and downloaded build tools go to `~/.local/share/game-build-tools` in
that case. Both come from the owner's Initial D port. The whole setup (1,782 s on the busy test machine) and a start of 600 frames passed on Linux in a folder named `WRC: Rally (SD) & [2], it's 1`, with the computer's own build tools and a disc image `disc [1].iso`.
A `#` in the path still fails with CMake 3.28, which refuses it itself; 3.31, the version that the setup downloads, accepts it.

**Memory card.** A save wrote the whole 8 MB card file on the game's own thread. Now a second thread writes it, and the end of the program waits
for it. In a test program the longest frame fell from 5.3 to 9.7 ms to 0.2 ms. WRC 3 saved its rally after SS2 with the old and the new code: the cards are byte for byte the same, so are all 71 compared pictures, and so is the card when the game is closed at one of four moments around the save. Drawn in software.

**Other versions of the disc.** The setup refused every version but 1.01, because it cut the first vector unit's programs out of memory at a fixed
address. `tools/vu0.py` now finds that block by its form and checks its contents. A version without the known block is set up too; these
programs are then interpreted, which is slower; that path was only tested with made-up data. The tested disc went through the whole setup and a start with the new search. The same search was tried with another version in WRC 4 (1.01 instead of 1.00), where it found the block at another address.

| Disc | Known from | State |
| --- | --- | --- |
| `SCES-51684` 1.01, Europe | own image, 2,924,806,144 bytes | tested |
| `SCES-51684` 2.00, Europe | public disc database, same size, other contents | accepted from 1.0.0 on, never tried: no copy here |
| `SLPM-65583`, Japan; `SCES-52684` | public lists | another serial, refused |
| `SCED-52141`, `SCES-52137` | public lists | demos, refused |

**No empty console beside the game on Windows.** RecompLauncher starts the EXE without hiding its console, so an empty terminal window stood beside
the game. With `--direct` and a console that nobody else uses, the EXE now lets go of it and passes messages and exit code on. Taken from the
owner's Wangan Midnight and R: Racing Evolution ports. Tested under Wine with a stand-in for Python and the game, started as a launcher starts it: the console of the old
EXE stood there to the end (6 s), that of the new one was gone after 0.1 s; output, errors and exit code arrived with both. Started from a terminal,
the output and the exit code arrive as before. Not tested: a real Windows PC and RecompLauncher itself.

**Controllers without a known layout.** A pad that SDL does not know by its model was ignored. It now gets the usual layout for its shape and joins at
its first button press; a message on the picture says so (`patches/pad-layout.patch`, from the owner's Initial D port). The build and the controller tests (`ps2padtest` in the classic, racing trigger and wheel layouts, with SDL's virtual pads) passed. No real pad was tested.

**Controllers that drop out, and the players' list of layouts.** `patches/pad-ports.patch` and `patches/pad-list.patch`, from the Initial D: Special Stage port.
A controller that comes back gets its old port, and the game sees an empty port for 30 frames when controller 1 is gone. Checked in a stage in software with
a virtual controller: the race stops with the game's own message "There are no controllers inserted", then "A controller has been attached. Press any
button". After the controller is back and a button is pressed, the pause menu is there, and the race goes on at the time where it stopped. The list is
SDL_GameControllerDB, unchanged. A whole setup from the disc and a start of 600 frames passed with both patches. The
package check passed too: `ps2padtest` in three layouts and with every 8BitDo entry of the list. Two controllers of one model that only the
list knows, connected at once, both join (correction from the Bomberman Kart port). No real pad was tried.

**The window follows the game's own 16:9 choice** (`patches/game-format.patch`). With 16:9 chosen in the game, the game squeezed its picture for a wide
television and the window went on showing it at 4:3. The patch reads the value that the option sets; it finds it by the code that writes it, so no
address is needed. Tested on the finished setup in a window on a 1600x900 screen without a window manager, graphics card, switched to 16:9 and back in the menu:

| Window | 4:3 | 16:9 | 4:3 again |
| --- | --- | --- | --- |
| Not resized by the player | 960x720, filled | 1280x720, filled | 960x720, filled |
| Resized to 800x600 | filled | same size, picture 800x450 | filled |
| Drawn by SDL (`--presentation sdl`) | 960x720, filled | 1280x720, filled | 960x720, filled |
| Full screen | bars at the sides | 1600x900, filled | bars at the sides |
| `PS2_GAME_FORMAT=0` | 960x720 | nothing changes | 960x720 |

A quick race started at 4:3 and at 16:9 shows the same shapes; 16:9 shows more at the sides, up to the start light. Not tested: Windows and a Mac.

**Straight to Game.** The profile says `"opens": "game"`. Started from the AppImage with `--direct`, the only window that ever appeared was the game's, after 0.7 s.

## 2026-12-26 · 0.1.2 published, and the trial of its files

[Run 51930798480](https://github.com/PipeKnight/wrc-3/actions/runs/51930798480). Linux with an NVIDIA card; the computer was busy.

- **Windows EXE** from GitHub, under Wine, with the real disc: accepted, the setup begins, another game is refused with its name and version. Wine does not run PowerShell, so the setup ends there at the
  build tools. A whole setup on Windows is still untested.
- **Update over 0.1.1** with the AppImage: 15 minutes; memory card and a changed `keys.ini` are the same bytes afterwards, the old build is gone. A saved rally on the old card loads and goes on with SS2. Pictures looked at.
- **Without build tools.** With the programs of SteamOS's package list only, without `ar`, Python 3.12, a package of the same source: the tools were downloaded, the whole setup took 17 minutes, and a second start
  used the finished build. Started in a window up to the language menu. With the computer's own tools nothing was downloaded; 13 minutes.

## 2026-12-26 · 0.1.2: Windows accepts the disc, and Linux needs no build tools

Same patches as 0.1.1; only the launcher and the setup changed.

- **Windows refused the right disc** in 0.1.0 and 0.1.1 ([issue 1](https://github.com/PipeKnight/wrc-3/issues/1)). `packaging/Launcher.cs` divided the size of the root directory by 2048 and looked at
  that many sectors. The real disc gives 266 bytes, so it looked at none. The cause was found in my Battle Gear 3 port. The made-up test disc had a directory of one whole sector and hid it; now it has the
  real disc's form, and the Windows package is also tested with another game's disc.
- **Checked with the EXE itself** under Wine, compiled with the C# compiler of Wine-Mono, with the real disc image: 0.1.1 refuses it, the new one accepts it, begins the setup and refuses another game.
  The published EXE is compiled on GitHub with Microsoft's compiler. Linux and macOS use `tools/disc.py`, which reads the directory correctly.
- **Refused discs** are named with their program and version. PCSX2's disc database lists further versions under the same serial, which this port refuses: only version 1.01 is accepted.
- **Linux without build tools.** Without Clang the setup of 0.1.1 ended at once; the package list of SteamOS 3.9.10 has no Clang, CMake or Ninja. The common form comes from my Initial D: Special Stage port
  (`tools/linux_tools.py`, `tools/linux-sdk.explicit`), where the whole setup ran with SteamOS's programs only. Here its unit tests pass, also with Python 3.14.
- **Not checked:** a real Windows PC, a real SteamOS, an AMD card; the whole setup of this game without build tools.

## 2026-12-26 · 0.1.1 published, and the trial of its files

[Run 51905368913](https://github.com/PipeKnight/wrc-3/actions/runs/51905368913). The finished AppImage with the real disc, on Linux with an NVIDIA card; the computer was busy.

- **Update over 0.1.0:** the published 0.1.0 first started from its own folder. The new setup took 15 minutes; memory card and a changed `keys.ini` were the same bytes afterwards.
- **Setup in an empty home folder:** 10 minutes. Nothing of either setup was left running.
- **Starts on the graphics card:** the AppImage in a window from both folders, up to the language menu. The compiled game from power-on into a quick race in Cyprus, SS9. A saved rally loads and goes on with SS2. Pictures looked at.
- **Speed against 0.1.0** could not be judged: the other work on the computer changed it more than the version did.

## 2026-12-26 · What is new in 0.1.1, and how it was checked

Linux, graphics card (RTX 4000 SFF), test build with the patch list of this version. 0.1.0 was built again from its own list for comparison. The game's PAL version, 50 Hz.

- **Vector unit arithmetic** (`vu1-exact-madd`, from Rally Evolved). The console's adder drops all but one bit of the smaller number before it adds; compiled MADD and MSUB cut the
  exact sum instead. `ps2vusumtest`: 18 million sums, 0 wrong; the old way missed a third. Ten scenes (menu, starts, drives, replays and a result), 100 pictures at 1x: the new build and the
  reference interpreter differ clearly (more than 24 of 255) in no pixel. The same scenes at 1x and 2x against 0.1.0: at most 0.05 % of the pixels of a picture differ clearly from 0.1.0, nearly all at the edges of things.
- **The headlamps' light** (`light-receiver-depth`, from Rally Evolved). Not taken: these ten scenes show no dots, and at 1x and 2x the rule changes no pixel in 200 pictures.
- **Order of the vector programs** (`vu-program-order`). They are read by name and no longer in the order of the folder, so every setup gives the same program.
- **Slow uploads** (`host-uploads`, new form). The textures change over to ordinary memory too. Two scenes at 1x and 2x, textures slowed on purpose until the log showed the
  changeover, and always through ordinary memory: 60 of 60 pictures the same, each way. The fault itself has not been seen in this game.
- **Preparing the graphics card** at the end of the setup. First start with an empty shader cache until the second picture: 47 and 31 s without the step, 1.1 and 1.3 s after it; the step took 27 and 44 s. Busy computer, two runs each,
  NVIDIA on Linux only.
- **Sound driver, clock without sound, full screen** (`sound-driver`, `silent-clock`, `fullscreen-guard`). Their tests pass (`ps2startsdltest`, `ps2frameclocktest`, `ps2fullscreentest`).
  The game fills the height of a 1600x900 screen in full screen, without a window manager and with openbox.
- **The setup ends as a whole** (`tools/together.py`). When a launcher ended only the first process, the hidden game went on until its last picture. With a made-up program on Linux,
  twelve ways of ending the setup: two left something before, none now. Windows Python under Wine, setup killed: two programs left before, none now.
- **Packages.** The Linux packages were built and checked with a made-up program (`tools/check_package.py`): all tests pass.
- **Not checked:** a real Windows PC, a Mac, a player's screen and sound. The long drives below were not repeated. The speed below was measured shortly before these patches.

## 2026-12-25 · Speed at 1x to 4x on an idle machine

State for 0.1.1 with `strip-blocks.patch`, start of a stage, 300 pictures a run, no speed limit, efficiency cores of an i5-13500, strong graphics card. The picture goes
straight from the card into a small window. Pictures a second on average, and the slowest 5 % in brackets; 50 are needed:

| Resolution | 2 cores | 4 cores | 8 cores |
| --- | --- | --- | --- |
| 1x | 64 (43) | 106 (68) | 106 (65) |
| 2x | 51 (35) | 73 (47) | 73 (46) |
| 3x | 42 (32) | 56 (37) | 57 (36) |
| 4x | 41 (29) | 43 (31) | 43 (31) |

- **Gain of the strip blocks** (first version, without the four-corner pieces) on eight cores: 1x 93 to 106, 2x 59 to 73. One run each, off and on in the same session.
- **Graphics card:** 5, 7, 12 and 17 ms a picture at 1x to 4x, every command timed by itself. At 4x that alone is close to the 20 ms of a picture.
- **Two cores** are the limit by themselves: all threads together need more than the two have.
- **Not comparable with the section on 0.1.0 below:** there every picture was copied back from the card, which a real window does not do.

## 2026-12-25 · Triangle strips in blocks

`strip-blocks.patch`: the drawing thread takes many short strips together and sets up eight triangles at a time, instead of one triangle after the other.
Nothing in it is about this game. `PS2_STRIP_BLOCKS=0` turns it off.

- **Same results.** 18 million triangles (`ps2drawsetuptest`) equal the scalar arithmetic, compiled with AVX2, SSE4.1 and SSE2. On the graphics card, both timing scenes
  with the blocks off and on, 102 frames each at 1x and at 2x: every shape record and batch is the same, and so are all 20 pairs of pictures.
- **Coverage.** In both scenes 78 % of the shapes drawn go through blocks at 1x: long strips, and since the second version also four corners of one colour (leaves, particles).
- **Corrected on 26 December, before any release.** Above 1x a strip that reads a picture the game has just drawn could get the wrong kind of texture. It asked for the
  kind before the open batch was sent. Found by the Enthusia project; its test `ps2striporder` fails with the old order (3 of 12 cases, up to 167,029 samples) and passes now.
  Twelve scenes of this game at 2x (menus, starts, stages, replays or results), about 300 pictures each, with the blocks off and on: all batches and captures the same. None of
  them showed the fault with the old order either.
- **Not checked:** 3x and 4x with the game itself, Windows and macOS.

## 2026-12-25 · Speed of 0.1.0 on an idle machine

`tools/perf.py`'s two scenes, 500 pictures each, no speed limit, efficiency cores of an i5-13500, strong graphics card, nothing else running. Middle picture rate,
and the slowest 5 % in brackets:

| Scene | 2 cores | 4 cores | 8 cores |
| --- | --- | --- | --- |
| start, 1x | 51 (34) and 48 (32, with a profiler) | 67 (52) | 63 (53) and 60 (52) |
| crowd, 1x | 47 (34) | 62 (54) | 59 (54) |
| start, 2x | – | – | 43 (37) |

The build from before the 21 patches of 0.1.0 reached 38 on two cores and 45 on eight in the first scene. The drawing thread is the longest one (13 to 15 ms a
picture at 1x, 21 at 2x), and more than half of its time goes into taking triangles apart one by one. **Still too slow:** two cores, and 2x.

## 2026-12-25 · Release 0.1.0 checked from its published files

Version 0.1.0 is built from commit `40e4fca`. All six packages match `SHA256SUMS` and hold the same 249 runtime sources and 11 support files.

**The Linux AppImage with the real disc image,** on a server that was busy with other work:

- A wrong file is refused, and the message names it. Setup needed 35 minutes and 194 MB; an earlier run of the same setup needed 9 min 38 s.
  13 of the 35 minutes went into preparing the start of a stage.
- The game starts with the defaults and with each of the seven choices of the RecompLauncher profile. The card and `keys.ini` are where the profile says.
- The finished runner went from power-on through the menu into Cyprus SS9 and drove there: 80 captures with the software renderer, all identical with
  the test build, 0 misses.

**Not run:** the Windows and macOS packages. Their contents, icons and version were inspected. The comparisons on a graphics card are older and were made
with the test build.

## 2026-12-25 · Release 0.1.0: setup from the disc, 21 new patches

**Setup.** With the finished AppImage and the real disc image, on a busy server and eight efficiency cores: 9 min 38 s, 194 MB. A wrong file is
refused, a second start reuses the build, and the game starts with every choice of the RecompLauncher profile. The packaged runner then went from
power-on through the menu into Cyprus SS9 and drove there: 80 captures, all identical with the test build, 0 misses.

**Patches.** The list now has 128 entries. New since 24 December:

- 14 `upstream-*.patch` files bring later MIT commits of ps2-native-recomp to the pinned revision; each names its commits and authors.
- `vu1-add-immediate-guard`: with the new rounding toward zero, colours just below 0 turned to 255. Compiled code now keeps the one extra bit that the
  console's adder keeps. 2,000,005 cases equal the exact model with SSE2, SSE4.1 and AVX2.
- `setup-pixels`, `road-joins-index`, `draw-shortcuts`: less work for each shape on the graphics thread. Pictures from the graphics card at 1×, both timing scenes: 12 pairs without and with the first two, and 12 pairs of 48 and 50 patches, all identical. Not compared at 2×.
- `road-filter-off`: `PS2_ROAD_AF=0` works again.
- `host-uploads` (from Racing Battle): goes over to ordinary memory when uploads to an NVIDIA card become extremely slow on Linux. Both timing scenes at 1× with uploads as usual, changed over after a simulated slow upload, and always through ordinary memory: 5 captures each, all identical, and the log names the changeover.
- `build-simd` concerns only the development scripts.

VU0 programs, compiled against interpreted: 3,796,501 calls, 0 differences. VU1 the same way: both timing scenes, 20 captures, identical. Against the build
before, at most 0.008 % of the pixels differ by more than 16 of 255.

**Not taken.** `field-lines`: the game shows complete pictures of 510 lines, nothing is shifted by half a line. `achievements-bracket-path`: there are no
achievements here yet. `vu-xgkick-delay` and its upstream version: `vu-kick-store` covers them. `riding-input`: `focus-input` is in instead.

**Fixed in the development build.** `tools/build.sh` starts the game between its two passes. The addresses learned in that start belong to the unpacked game;
the second pass used them on the packed file. The list is now deleted first. Players' setups never had it.

**Speed** was not measured again on an idle machine. The figures below are from before these patches.

## 2026-12-24 · A whole rally, from the first start line to the final result

Single Rally, Novice, Monte Carlo: three stages, every one driven with pad input only, final result 17th and last.

| Stage | Time |
| --- | --- |
| SS1 | 10:21.05 |
| SS2 Faye/Plan de Vitrolles | 09:19.51 |
| SS3 Selonnet/Bréziers | 10:51.58 |
| Rally standings, day 3 | **30:32.14**, the exact sum |

- SS3: 9.3 km, [364 captures](../tests/monte-carlo-ss3-finish.sha256), 0 misses, at most 3.5 m off the path. Its five splits add up, and so
  does the leader's 5:45.09 + 5:06.49.
- Rivals: of the eight whose earlier total was on screen, six add up to the hundredth. Grönholm is 0.01 s over, Mäkinen 0.01 s under.
  Times kept more finely than they are shown would explain that; not checked.
- After day 3 the game saves and returns to the main menu. It shows no podium or other closing scene in this mode.

Build before the shared fixes, software renderer. The championship has not been played.

## 2026-12-24 · Speed with compiled VU0 programs

Otherwise idle machine, E-cores only, RTX 4000 SFF, without SDL's own picture, 494 frames per run (`tools/perf.py`). Full speed is
50 fps. Threads in ms of processor time per frame, eight cores.

| Scene, scale | Average fps, 8 / 2 cores | 1 % low, 8 / 2 cores | Graphics | Emulation | VU1 |
| --- | --- | --- | --- | --- | --- |
| Start, 1× | 35.3 / 29.7 | 28.5 / 20.0 | 21.9 | 13.9 | 15.6 |
| Start, 2× | 26.5 / 23.5 | 21.8 / 17.2 | 30.1 | 14.0 | 18.6 |
| Crowd, 1× | 40.1 / 39.8 | 32.1 / 26.2 | 21.3 | 12.7 | 15.0 |
| Crowd, 2× | 38.9 / 23.9 | 33.4 / 17.2 | 24.0 | 9.6 | 15.9 |

Not at full speed on these cores. Emulation and VU1 fit into the 20 ms of a frame, the graphics thread does not. The crowd scene at
2× on eight cores shows less emulation time than at 1×, which the scale cannot explain; treat that row with caution.

## 2026-12-24 · VU0 programs compiled, taken from the player's disc

The runner compiles VU1 programs while playing but interpreted every VU0 program. The game keeps three of them in one 4 KiB block;
its code calls no other start address (VCALLMS). The block cannot be read from the disc because the boot program is packed.
`tools/build.sh` therefore builds once, starts the disc for 60 frames without a window, cuts the block out of main memory
([vu0.py](../tools/vu0.py), checked by SHA-256) and builds again with the programs in. Another edition of the game keeps the
interpreter and says so.

- `PS2_VU0_VERIFY=1`, both timing scenes: 3,796,501 calls, all compiled, 0 differences from the interpreter.
- Same pictures and cycle counts as interpreted in all 20 captures of both timing scenes; same pictures in rally load from power-on and the standings after SS2 (176 captures).
- Build from scratch in an empty folder: the same three programs, the same pictures.
- In WRC 4 it lowers the emulation thread at the stage start from 25 to 19 ms per frame; here it needs 17 ms with it (single runs,
machine shared).

## 2026-12-24 · Deferred kicks stay on

`vu-kick-store.patch` delays a kick only when the next instruction pair stores to memory. With that rule alone
(`PS2_VU_DEFER_XGKICK=0`) streaks of torn geometry cross both timing scenes; with the game's setting `1` they are gone. The two
settings differ in all 12 captures; in the worst one 81 % of the pixels are off by more than 16 of 255. Compiled and interpreted
vector code agree bit for bit under the store rule, so the compiler is not the cause. Both patches stay, the setting stays `1`.

## 2026-12-24 · Timing without SDL's own picture

Without a screen SDL draws every picture again on the processor, on the graphics thread. `tools/perf.py` now switches that off
(`PS2_NO_SDL_PICTURE=1`; needs `no-sdl-picture.patch`, `--sdl-picture` leaves it on). Every timing or profile up to 24 December,
11:08, includes this cost. None of WRC 3 was taken on an idle machine yet.

## 2026-12-24 · Shared fixes of the sibling projects taken over

30 more patches at the end of [order.txt](../patches/order.txt): sound (reverb state, jitter, resume, quick menu), window and
first picture, pad (shoulders under trigger layout, load, focus), vector unit, state files, SSE4.1, held textures. Square and
Triangle had no key on the keyboard; they are now B and Z. `iop-start-args` copies the start arguments of an IOP thread to its stack, after
ps2-native-recomp 9b54f04f by ripsnort (MIT). `decode-index` is new: a table instead of a linear search for shared texture
decodes, 121,134 random look-ups equal the old search.

- **Race pictures.** The two timing scenes (stage start, crowd; 20 captures) are bit for bit the same as before without
  `texel-rounding`. That patch alone changes pixels: at most 8 of 255 at the start, at most 0.01 % of the pixels in the crowd
  scene.
- **Menus and card.** Cold boot, rally load from the card and the standings after SS2 repeat, with the same small pixel changes.
  The standings run has the same cycle count; the cold boot differs by 21 cycles of 40 billion, cause not traced.
- **Self-tests** (`tools/selftest.sh`): saved reverb step sample-exact, 108 IOP thread checks, pad 79 (classic), 90 (racing
  triggers) and 22 (wheel), 0 failed.
- Not taken: `pad-pedal-range` (taken after 1.0.3, see above) and multitap (not examined for this game). Achievements: the patch lies in the folder but was
  never applied, so there are none.

## 2026-12-24 · Two rally stages in a row; the times add up

SS2 Faye/Plan de Vitrolles, driven from the rally save loaded after a full restart, start line to finish with pad input only:
**09:19.51** ([372 captures](../tests/monte-carlo-ss2-finish.sha256), 0 misses).

- Sectors 2:02.20, 1:52.92, 1:42.85, 1:49.84 and 1:51.70 add up to 9:19.51; leader 5:16.19 + gap 4:03.32 gives the same.
- **Rally standings after SS2: 19:40.56 = 10:21.05 + 9:19.51**, so SS1 survived save and restart. Of the 17 totals 15
  equal the sum of the two stage tables; Burns and Märtin are 0.01 s off, as rounding whole milliseconds allows
  ([hashes](../tests/monte-carlo-standings.sha256)).

## 2026-12-24 · First rally stage on tarmac, saved and loaded again

Single Rally, Novice, Monte Carlo, Lancer Evo VIII, A. McRae. SS1 Prunières/Embrun (9.4 km, tarmac with snow) from the
start line to the finish with pad input only: **10:21.05**, 17th and last. Frames 10201–46000 in one run, software
renderer drawn only around captures, 0 misses ([358 captures](../tests/monte-carlo-ss1-finish.sha256)); not repeated yet.

- **Splits agree with the classification.** The five sectors 2:20.33, 2:00.59, 1:57.21, 1:52.46 and 2:10.46 add up to
  10:21.05. At every split the leader's time plus the gap shown equals the running sum (1:14.57 + 1:05.76, 2:18.14 +
  2:02.78, 3:14.37 + 3:03.76, 4:11.82 + 3:58.77, 5:15.39 + 5:05.66). The rally standings list 5:15.39 and 10:21.05.
- **Pace notes, coarse.** One picture every 200 frames against the path: all hairpins and square corners are called on the
  right side. Two gentle calls, near 6,690 m and 7,690 m, could not be matched to a bend at this spacing.
- **Rally save.** "Save & Continue" after SS1 wrote Game File 1. A new process from power-on loads it (Single Rally,
  Novice, Monaco, Faye/Plan de Vitrolles) and starts SS2 ([hashes](../tests/rally-load.sha256)).

## 2026-12-24 · Finishes a 3.5 km gravel stage

Quick Race, Cyprus SS9 Kellaki/Foinikaria, driven from the start line to the finish by `tools/pilot.py` with pad input
only: **03:35.09**. It runs in two parts joined by a saved state (frames 4551–9600 and 9601–18000), Vulkan renderer,
0 misses. Capture hashes: [first part](../tests/cyprus-finish-a.sha256), [second part](../tests/cyprus-finish-b.sha256);
the finished drive has not been repeated yet.

- **Steering.** The stage path lies in guest memory: a descriptor {3, count, pointer} and 32-byte records (x, y, z, 1.5,
  side vector) 5 m apart. Here 712 points, 3,551 m. The car stayed within 3.4 m of it up to the finish.
- **Splits.** The game shows its lead over the 10:00.00 target: 1:12.20, 2:23.79, 3:40.54, 5:02.15 and 6:24.91 at the
  finish; 10:00.00 − 6:24.91 = 3:35.09, the time shown. If the target is split evenly (an assumption), the
  intermediate times are 0:47.80, 1:36.21, 2:19.46 and 2:57.85, each inside the 25 frames in which its split appeared.
  Quick Race has no classification of rivals, so that comparison is still open.
- **Pace notes.** `tools/notes.py` sets the icons beside the corners of the path. Checked by eye every 50 frames over the
  whole stage: no icon contradicts the direction or severity of its corner. Three bends have no icon of their own: two
  short left kinks (42° at 1,549 m, 20° at 2,522 m) and a left at 3,136 m straight after a left hairpin.
- **Stage clock runs 5% slow.** It counts whole milliseconds and gains 19 per 50 Hz frame, while the speedometer agrees
  with 20. The game computes `(int)(1000.0f * dt)` (e.g. `0x19D898`); dt = 0.02f is 0.01999999955, and a multiplication
  that rounds towards zero gives 19.999998, hence 19. By this arithmetic a console would show the same. There is no
  console recording to confirm it. The port leaves it alone.
- **Sound.** The mix was recorded for the whole drive (269 s, 48 kHz): no silent gap over 5 ms, about 0.11% of the
  samples at full scale. Nobody has listened to it, and left and right are nearly equal
  (correlation 0.96–0.99); speech is not identified.
- **Renderers.** From one state with the same pad input, 1,000 frames: driver logs identical; in 20 picture pairs at
  most 0.41% of the pixels differ by more than 16 levels, and the share above 64 levels rounds to 0.00%.
- **Deferred kick and car models.** Kaido Battle 2 lost body panels with the same rule, so `PS2_VU_DEFER_XGKICK` 0 and 1 were
  compared here from the same states and input, software renderer, interpreted vector code. Showroom (Lancer, 5
  frames): complete car, no difference. Cyprus intro and start line (Fabia; frames 3500, 3700, 3800 and 4600 looked at):
  with 0 stretched polygons cover the scene, with 1 they are gone and no panel is missing. The switch stays on. A white
  sliver on the rear bumper at the start line appears with both settings (open, cause unknown).
- **Save and restart.** Leaving the event, the game offered to format the blank card, formatted it and saved without
  further questions. A new process from power-on with that card lists Cyprus SS9 as 03:35.09 BFJ under Hi-Scores
  ([15 captures](../tests/hi-score-reload.sha256), software renderer).

**Open.** A second identical drive, the pace notes of SS2 and of the gentle bends of SS1. Not tested: speed, controllers, other languages, listening to the sound.

**Next.** A whole rally to its final result; other modes.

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
