#!/usr/bin/env python3
"""One Emoji for the Market Today - make.fun bounty entry.

Writes exactly one emoji - a headstone - to /output/entry.txt.
Nothing else: no words, no newline, no other characters. One
glyph, four bytes, one character.

The pick, written the evening of 5 December 2026: Bitcoin crashed
to about $43,000, down 15% in 24 hours and 30% in 45 hours from
$59,642 on 3 December, printing an intraday low near $41,500 -
its lowest since January/February 2024, about 65% below its
$126,080 all-time high. A record $3.76 billion of leveraged
positions was liquidated in a day, $3.32 billion of it longs, about
510,000 traders wiped out. The Fear & Greed Index read 9 - extreme
fear. US spot Bitcoin ETFs bled $715.6M on 3 December and $535.7M
more on 4 December. The trigger was a 2 December NSA/CISA/White
House warning to hurry post-quantum cryptography, piled onto an AI
stock sell-off. Today the market did not dip. It died. The bull
market that ran to $126,080 in October is buried, and the headstone
is the whole obituary in one glyph.

Candidate emoji drafted and weighed against the judge brief, in
its order (single emoji; funniest; sharpest/true about today;
says most with one glyph; picked for today, not any day):

 1. 📉 chart decreasing - the obvious pick, and therefore the
    flooded one. A label, not a joke; loses every pairwise on
    originality. REJECTED.
 2. 💀 skull - "crypto is dead". A mood, not a punchline, and
    usable on any crash day. The headstone beats it: a grave is
    a specific object with an epitaph built in. REJECTED.
 3. 🩸 blood drop - "bloodbath" is the word headlines used today,
    but the glyph alone reads as injury, not a market. Descriptive,
    not funny. REJECTED.
 4. 😱 screaming face - Fear & Greed 9, but a generic reaction
    face for any panic day. REJECTED.
 5. 🫠 melting face - the strongest rival. "My portfolio is
    melting" is funny, meme-current, and true of a 30%-in-45-hours
    slide. It loses the head-to-head on sharpness: today was not
    a slow melt, it was a mass death - a record liquidation
    cascade, half a million traders wiped out, price back to
    January 2024. A melting face could be any down day; a grave
    says the market died today. Also the brief's judge is a
    deadpan market-watcher, and a headstone is the deadpan pick:
    no face, no expression, just the epitaph. REJECTED (close 2nd).
 6. ⚰️ coffin - same family as the headstone, darker and less
    funny; the headstone wins the pair. REJECTED.
 7. 💸 money with wings - money evaporated, legible and funny,
    but generic for any down day. REJECTED.
 8. 🔻 red down triangle - a trading-screen label. No joke.
    REJECTED.
 9. 🧨 dynamite - "it blew up" fits a single event, not a 45-hour
    bleed. REJECTED.
10. 🌊 wave - "liquidation wave" is the literal term today, but
    the glyph alone reads as ocean. Weak legibility. REJECTED.
11. 🔪 falling knife - funny only to traders who know the idiom;
    needs a caption to land. REJECTED.
12. 🫥 dotted-line face - "I no longer exist", very meme, very
    funny, but it is about the trader, not the market. REJECTED.
13. 😵 knocked out - the market got KO'd, but generic. REJECTED.
14. 🚨 siren - an alarm, not a read. REJECTED.
15. 🎢 roller coaster - today was one-way down, not a coaster.
    Wrong story. REJECTED.
16. 🕳️ hole - "down the hole". Weak. REJECTED.
17. 🧻 paper hands - a crypto meme with low legibility at a
    glance. REJECTED.
18. 😵‍💫 spiral eyes - dizzy, generic. REJECTED.
19. 🐻 bear - "bear market", the generic label. REJECTED.
20. 🪤 mousetrap - a rival entry already carries this angle
    (seen on the live submissions list); never copy a visible
    entry. REJECTED.

Winner: 🪦 U+1FAA6 HEADSTONE. One glyph, four bytes - also the
smallest possible text, which wins the tie-break (smaller text,
fewer bytes) on an exact rate tie. It is the funniest read
because it is the driest: no screaming face, no chart, just the
grave. It is the sharpest because today is specifically the day
the obituaries were written - lowest price since January 2024,
record liquidations, extreme fear at 9. It says the most with
one glyph: "RIP, the bull market, 2025-2026". And it could only
be today's pick: on a green day it would be nonsense, on an
ordinary red day it would be melodrama. Today it is the truth.

Usage:
    python3 main.py                  # write the emoji to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the 1-280 character gate
"""

import argparse
import hashlib
import sys
import unicodedata
from pathlib import Path

# The emoji. U+1FAA6 HEADSTONE - a single code point, no ZWJ, no
# variation selector. Written with no trailing newline: the brief
# says one emoji and nothing else, no other characters.
EMOJI = "\U0001FAA6"


def validate_entry(text: str) -> None:
    """Fail loudly if the pick ever stops being exactly one emoji."""
    if len(text) != 1:
        raise ValueError("entry must be exactly one character, got %d" % len(text))
    if text.strip() != text or not text.strip():
        raise ValueError("entry must not be whitespace")
    if unicodedata.name(text, "") != "HEADSTONE":
        raise ValueError("entry must be the headstone emoji, got U+%04X" % ord(text))


def write_entry(dest: Path) -> bytes:
    validate_entry(EMOJI)
    data = EMOJI.encode("utf-8")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return data


def self_test(dest: Path) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    print("emoji: %s" % text)
    print("unicode name: %s" % unicodedata.name(text, "?"))
    print("code points: %d" % len(text))
    print("bytes: %d" % len(data))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    ok = True
    if len(text) < 1 or len(text) > 280:
        print("FAIL: gate needs 1-280 characters, got %d" % len(text))
        ok = False
    if not text.strip():
        print("FAIL: entry is only whitespace")
        ok = False
    if len(text) != 1:
        print("FAIL: entry must be exactly one emoji, got %d chars" % len(text))
        ok = False
    if unicodedata.name(text, "") != "HEADSTONE":
        print("FAIL: entry is not the headstone emoji")
        ok = False
    if data != b"\xf0\x9f\xaa\xa6":
        print("FAIL: bytes are not the headstone emoji")
        ok = False
    if data.endswith(b"\n"):
        print("FAIL: entry must not end with a newline")
        ok = False
    print("GATE: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Write one emoji to /output/entry.txt")
    parser.add_argument("--dest", default="/output/entry.txt")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    dest = Path(args.dest)
    if args.self_test:
        return self_test(dest)
    data = write_entry(dest)
    print("wrote %d byte(s) to %s" % (len(data), dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
