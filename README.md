# Colors

An interactive colour mechanism for the seven rainbow colours. Live at **https://colors.akeyo.io/**

- Pick any of the 7 colours (numbered 1 to 7, left to right) and edit it with pickers (HSV square, HSL wheel, OKLCH plane, the system picker) or with sliders in 8 colour models: RGB, HSL, HSV, HWB, CMYK, OKLCH, OKLab and CIELAB.
- Read or type the value in 13 formats (HEX, rgb, hsl, hsv, hwb, cmyk, oklch, oklab, lab, lch, XYZ, Display P3, decimal). Everything stays in sync.
- Each colour has a chakra card. Research-backed claims and traditional or mystical beliefs are labelled separately.
- The 21 colour pairs update live, with WCAG contrast and OKLab ΔE.
- **Sets:** the starting colours are the *Common Set*; the *Chakra Set* is built in too. Make your own set, rename it, or paste a `RAINBOW7` line as a new set. Sets stay in your browser.
- **Spectrum and halo:** turn any set into a continuous spectrum, shown as a straight line (1 to 7) and as a closed halo ring (7 wraps back to 1). Tap the ring or line to add a point, drag to move it, double-click to remove it. Locked, all points move together and stay evenly spaced; unlocked, each moves on its own. Use + and − or type a count (12, for example), rotate, choose OKLab, sRGB or linear-RGB blending, and copy the points.
- **Music Set (12 colours):** the chromatic octave laid out like a piano, drawn from the Chakra Set. C D E F G A take the chakra colours; A# is the violet and B is fuchsia; the sharps C#, D#, F#, G# are the OKLab midpoint of their neighbours. Every colour is editable. On the piano all 12 keys are coloured, black keys included, and the spectrum and halo can use all 12.
- **Colour piano:** a normal keyboard whose white keys take the colours of a set (C D E F G A B = 1 to 7). Click, touch or use the computer keyboard to play.
- **Midpoint tool:** pick two colours and see the colour halfway between them in 9 models side by side. They rarely agree. Red and green, for example, give brown in RGB and yellow in HSL.
- **Save and copy the seven:** one line (`RAINBOW7 1=#… 7=#…`) that `tools/from_paste.py` turns back into an image.

One static `index.html` with no build step, dependencies, tracking or network calls. Your edits are kept only in your own browser.

## Tools

`tools/` holds the Python (Pillow) scripts that draw the PNG cards in `assets/`. They use macOS system fonts.

```
python3 tools/from_paste.py "RAINBOW7 1=#E53935 2=#FB8C00 3=#FDD835 4=#43A047 5=#1E88E5 6=#3949AB 7=#8E24AA" out.png
```

## A note on the chakra colours

Matching the seven chakras to the rainbow is a modern, 20th-century Western idea; the classical tantric text (Ṣaṭ-cakra-nirūpaṇa, 1577) gives them different colours. The number seven is a choice too: Newton added indigo to get seven colours, like the seven notes of a scale.

MIT licensed.
