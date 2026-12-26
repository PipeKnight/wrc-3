"""What the shared scripts need to know about this game."""
TITLE = "WRC 3"
NAME = "WRC3"  # packages, folders and the memory card
PROJECT = "wrc-3"
DATA = "WRC3_DATA"
EDITIONS = {"SCES-51684": "--pal"}  # serial of each known edition -> video option for the runner
PROGRAM = "7bc54751fb52bf15c4bff6abc5fc29cff1cc825a109b7ef9fd86f1577552a4cb"  # SHA-256 of its boot program
VERSION = "1.01"  # and the version its SYSTEM.CNF names
# From power-on with a blank card into a quick race: tests/NAME.route and the frame it ends at.
ROUTES = {"prepare": 8000}
