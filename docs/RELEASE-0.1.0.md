This is the first public build of my independent port of WRC 3 (Evolution Studios, 2003). It needs your own **European PS2 disc image (SCES-51684)** as an `.iso` file. Other editions are not accepted. No game files or BIOS are included.

I tested this build with programs that press the buttons, on Linux. **Nobody has played it by hand yet, and it is still slow:** see "Speed" below.

### Start here

- **Windows x64:** [Download the portable EXE](https://github.com/PipeKnight/wrc-3/releases/download/v0.1.0/WRC3-Windows-x64.exe), run it and select the disc image. The Easy Setup ZIP contains that same EXE and the RecompLauncher profile.
- **Linux x64:** run the AppImage, or extract the tarball and run `WRC3/AppRun`.
- **Apple Silicon, macOS 15+:** open the DMG and copy WRC3 to Applications. The ZIP contains the same app and the RecompLauncher profile. The app is ad-hoc signed.

Linux and macOS need [build tools](https://github.com/PipeKnight/wrc-3/blob/v0.1.0/README.md#download-and-play). Windows downloads its tools on first use, about 320 MB. Setup compiles the game on your computer and prepares the start of a stage. That took between 10 and 35 minutes on a test machine with slow cores that was busy with other work. Keep the disc image available for play.

### Controls

| | Keyboard | Controller |
| --- | --- | --- |
| Accelerate, confirm | Space | Cross |
| Brake | B | Square |
| Steer | A and D, or the arrow keys | left stick or D-pad |
| Start | Escape | Start |
| Quick menu | F1 | Select and Start together |

The quick menu holds quick saves, picture, resolution and keys, also for the buttons not listed here. For analog triggers, launch with `--controls racing-triggers`.

### Speed

The game needs 50 pictures a second. On eight weak processor cores (the efficiency cores of an i5-13500) with a strong graphics card, the start of a stage reached 35 at normal resolution and 27 at 2x; quieter parts reached about 40 at normal resolution. I measured this with a slightly earlier build. A faster processor helps. Try 1x first, or `--scale low-spec`.

### What I tested

- A whole Single Rally on Novice: Monte Carlo with its three stages, every one driven to the finish, saved between the days and continued after a restart, up to the final result. The stage times add up to it exactly. This was a slightly earlier build; with this one I checked a quick race and compared its pictures.
- A quick race in Cyprus and a time trial.
- Setting the game up from this disc image with the AppImage, and a start with every setting that the RecompLauncher profile offers.

The packages for all three systems are built and checked on GitHub's machines without game data.

### Known limits

- Not tested by hand: the picture on a real screen, sound and films, real controllers and wheels.
- Not tested with a disc: a real Windows PC and a Mac. Starting the game through RecompLauncher is untested too.
- Not played: the championship, the other rallies, two players, higher difficulties, languages other than English.
- A stage I have not driven can stutter on first use while something new is compiled.

If something is wrong, please [open an issue](https://github.com/PipeKnight/wrc-3/issues) with your system, your graphics card and the newest file from the `logs` folder. Please do not post disc data.

The icon is the game's official cover art. It belongs to its owners and is not covered by the MIT licence.

I use AI coding tools to help implement and test the port.

[Setup and controls](https://github.com/PipeKnight/wrc-3/blob/v0.1.0/README.md) · [Tested routes](https://github.com/PipeKnight/wrc-3/blob/v0.1.0/docs/STATUS.md) · [Checks and limitations](https://github.com/PipeKnight/wrc-3/blob/v0.1.0/docs/ACCEPTANCE.md)
