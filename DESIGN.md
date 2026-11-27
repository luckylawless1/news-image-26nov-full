# Design — The World Today, Thursday 26 November 2026

A complete-day news poster in the Broadcast News Package style: one
package system used consistently — a lemon parallelogram brand plate,
section tabs in the accent colour, ink cards with a lemon top edge,
number blocks in accent, mono-style datelines, one stamp, and a paper
strap that closes the page.

Palette (exact): ink #121417, ink2 #1B1E23, ink3 #22262C, lemon
#F2CF1D (light #F8DE4A, dark #D8B30C), gold #D4B064, paper #F4F1E8,
dark olive #6E5A1E for secondary text on paper. No breaking red —
this is a day's round-up, not a breaking bulletin.

Layout on a 1024x1024 page: masthead y0-118 (brand plate, gold date
block reading THURSDAY 26 NOVEMBER 2026, and a small bug plate, with
an ILLUSTRATION / SCHEMATIC corner tag because every picture is drawn
in code); four lead tiles y124-292 with code-drawn pictograms (oil
derrick and flame, tariff bars with a gold trend line, an atom mark,
a map pin) and the single stamp, BRENT $96.57, on the lead tile;
numbered rundown rows y300-950 grouped under WORLD (11), MARKETS &
BUSINESS (6, with a one-scale proportion-bar strip for Brent +1.2%
vs Nikkei +1.6%), SPORT (5) and CULTURE & MORE (4) — 26 rows plus
4 leads = 30 stories; and a paper strap y976-1016 carrying the day
line and a short mono source line above it.

Type is a hand-built condensed 5x7 bitmap face, scaled in code, in
the spirit of a condensed news face; datelines and eyebrows are
letterspaced capitals. Headlines keep to the plain reported claim,
with attributions (claims, says, reports) preserved. The renderer is
stdlib-only Python: its own pixel buffer, its own PNG encoder
(zlib + struct), no network, no clock, no randomness, so two runs
produce byte-identical output.
