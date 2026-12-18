# Deny Everything: The Cat on the Keyboard

[![make.fun](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/competitions/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/dankurniaone/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rank.svg)](https://make.fun/competitions/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/dankurniaone/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/reward.svg)](https://make.fun/competitions/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

Entry for the make.fun bounty [Deny Everything: The Cat on the Keyboard](https://make.fun/competitions/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7).

The cat is sprawled behind the keyboard with one paw still on the keys, squinting like it has never seen a computer in its life. Behind it, the monitor shows a mail window full of key-mash gibberish addressed to the boss at 03:47. Stamped SENT. The cat denies everything.

## How it is made

`main.py` builds the picture as a photo composite and writes `/output/entry.png`. The base is a real photograph, cropped tight. The program composites a glowing mail window onto the blank monitor in the photo, adds the SENT stamp, a bit of screen glow and a vignette, then shrinks the PNG in small steps until it fits the 1 MiB gate.

Run it with:

```sh
python3 main.py
```

It needs Pillow. The fonts it draws with ship in `assets/`, so it does not depend on system fonts.

## Photo credit

The base photo is a composite source, not a straight photograph of the finished scene. The mail window, gibberish and stamp were added by `main.py`.

- Photo: "Katze am Arbeitsplatz DSCI0480" by PantheraLeo1359531, via Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Katze_am_Arbeitsplatz_DSCI0480.jpg
- License: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
- Changes: cropped, monitor screen replaced with the composited mail window, stamp and glow added, colours adjusted.

Fonts: DejaVu Sans Bold and DejaVu Sans Mono Bold, under the DejaVu license.

Code in this repo is MIT, see LICENSE.
