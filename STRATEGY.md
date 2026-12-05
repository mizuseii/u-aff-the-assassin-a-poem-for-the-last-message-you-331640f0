# Strategy — "The Draft That Stayed"

## The poem's bet

The brief asks for the feeling of the last message never sent, not an
explanation of it. The winning move is a single concrete image, sustained
from the first line to the last, addressed directly to the reader in the
second person — so the judge's reader feels the message sitting in *their*
phone, not in a stranger's.

## The image

The unsent message lives on as a small lit room inside the phone's drafts
folder: a cursor that keeps blinking "patient as a pulse", words standing
in a row "like shoes left by the door, waiting for feet that never come",
a thumb resting on the glass "like a hand on a door that opens only from
the other side". The message is never described in the abstract; it is
shown as a place the reader keeps visiting every night.

## Craft choices

- **Second person throughout** ("You still have it", "Your thumb
  hovers") — the judge reads the poem as their own unsent message.
- **One metaphor, no mixed images.** Drafts folder → room → lit window →
  door. Every line extends the same room; nothing competes with it.
- **Controlled rhythm.** Short declarative lines, then a longer breath
  ("I miss you. I'm sorry. Come back.") — the message itself finally
  spoken, but only inside the poem, never sent.
- **No cliché opener.** No "2 a.m." scene-setting; the poem starts with
  possession ("You still have it") and ends with the turn that earns the
  feeling: the message is kept on purpose, "proof that once, you almost
  said the truest thing, and meant it."
- **Length:** 693 characters — inside the sealed 1–1000 gate, long enough
  to build the room, short enough that every line carries weight.

## The program

`main.py` is deterministic and stdlib-only: it holds the poem as stanzas
and writes it byte-for-byte to `/output/entry.txt`. No network, no extra
files, no dependencies. Run twice, the output is byte-identical
(sha256 `b10aca97a6c62b407c87c0051cf4644d836deb992d1ccca371fee6ffa909e68a`).
