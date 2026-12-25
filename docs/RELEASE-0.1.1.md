# WRC 3 Recomp 0.1.1

In preparation, not released. Changes since [0.1.0](RELEASE-0.1.0.md):

- The drawing thread takes many short triangle strips together. The picture stays the same.

## Speed

Measured at the start of a stage on an idle machine with efficiency cores of an i5-13500 and a strong graphics card. The game needs 50 pictures a second. Average, and the
slowest 5 % in brackets:

| Resolution | 2 cores | 4 cores | 8 cores |
| --- | --- | --- | --- |
| 1x | 64 (43) | 106 (68) | 106 (65) |
| 2x | 51 (35) | 73 (47) | 73 (46) |
| 3x | 42 (32) | 56 (37) | 57 (36) |
| 4x | 41 (29) | 43 (31) | 43 (31) |

On eight of these cores the new way of drawing brings 93 to 106 pictures a second at 1x, and 59 to 73 at 2x.

**Still too slow:** 3x and 4x on such cores, and two cores at every resolution when much is on the screen.
