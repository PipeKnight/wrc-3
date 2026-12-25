# WRC 3 Recomp 0.1.1

In preparation, not released. Changes since [0.1.0](RELEASE-0.1.0.md):

- The drawing thread takes many short triangle strips together. The picture stays the same.

## Speed of 0.1.0, measured again

The notes of 0.1.0 say that eight weak cores reach 35 of the 50 pictures a second. That was measured with a slightly earlier build on a machine that was busy with
other work, and it is too low. Measured with 0.1.0 on the same machine while it was idle (efficiency cores of an i5-13500, strong graphics card), in pictures a second:

| Scene | 2 cores | 4 cores | 8 cores |
| --- | --- | --- | --- |
| Start of a stage, normal resolution | 48 to 51, drops to 32 | 67 | 60 to 63 |
| Crowded place, normal resolution | 47, drops to 34 | 62 | 59 |
| Start of a stage, 2x | not measured | not measured | 43 |

So the game is fast enough at normal resolution with four such cores. **Two weak cores and 2x are still too slow.**
