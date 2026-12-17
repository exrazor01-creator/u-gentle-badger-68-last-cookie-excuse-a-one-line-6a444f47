#!/usr/bin/env python3
"""Last Cookie Excuse: one funny line, at most 120 characters.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 120
characters, not only white space. The judge compares excuse lines
on, in order: a funny one-line excuse for eating the last Christmas
cookie; a real laugh on the first read through a clear, surprising
turn; originality over a stock line with a cookie swapped in; short
and well timed, punchline exactly where it should be, nothing
spare; and family-friendly plain English with no brands or links.
The judge brief also warns of a low tolerance for cheap puns, so
the line earns its laugh from a scene, not wordplay.

Reasoning behind the chosen line:
- It opens on a picture anyone at the table can see instantly: the
  last Christmas cookie is a snowman, iced face and all. That one
  detail does three jobs -- it is unmistakably a Christmas cookie,
  it gives the cookie eyes, and eyes are what the rest of the joke
  needs. A plain round cookie could not have witnessed anything.
- "who saw what I did to his family" is the turn hiding in the
  setup. His family is the rest of the batch, and what the speaker
  did to them is exactly what the speaker is now excusing, so the
  confession quietly doubles: this is not a first offence, it is
  the last step of a spree, and the only survivor was watching.
  Saying "what I did" rather than "what happened" keeps the guilt
  on the speaker, which is funnier than blaming fate -- the excuse
  only works because the speaker is plainly guilty.
- The punchline, "so I ate the witness.", reframes greed as grim
  necessity. The speaker does not claim hunger, accident or Santa;
  eating the cookie becomes tidying up evidence, and the flat,
  matter-of-fact "so" sells it -- as if any reasonable person,
  faced with a snowman who knew too much, would do the same. It
  lands on the last word, with nothing after it to sag.
- The darkness stays cartoonish and family-friendly: the victim is
  icing, the crime is dessert, and every relative at the table
  gets it in one reading with no brand, link or pun to decode.
- At 95 characters it sits well inside the 120 gate: picture,
  guilt, punchline, each clause earning its place and no second,
  weaker joke trailing behind the first.
- Timing was tested against a two-sentence version ("...his
  family. I ate the witness.") and a version opening "In my
  defense,". The full stop gave the punchline a beat, but it also
  let the reader solve the joke during the pause; the comma keeps
  the confession and the cover-up in one breath, so "witness"
  arrives before the reader has finished picturing the family.
  "In my defense" was cut for the same reason: the excuse is
  funnier unstated, because the speaker clearly thinks silencing
  a snowman needs no defending.

Drafts considered and rejected:
- "I ate the last Christmas cookie out of mercy: three days of
  everyone politely not taking it had aged it terribly." The
  politeness standoff is relatable, but it explains its own joke
  and the laugh arrives diluted across two clauses.
- "I ate the last Christmas cookie before it went stale -- no
  cookie dies of old age on my watch." Crisp, but staleness is the
  excuse every leftover reaches for; the snowman's eyes are rarer.
- "Once you're on the naughty list, the last Christmas cookie is
  basically a signing bonus." A neat metaphor, yet it is a remark
  about the speaker, not a scene, and "signing bonus" is office
  language at a family table.
- "I ate the last Christmas cookie because when Grandma asked who
  wanted it, silence felt like cowardice with tinsel." Lovely
  phrase, but the cookie itself does nothing; the brief rewards
  the excuse, not the decoration around it.
- "My brother was circling the last Christmas cookie like a shark
  in pajamas, so I ate it to save Christmas." A strong image, but
  it needs a brother the reader may not have, and "save Christmas"
  inflates where the witness line stays deadpan.
- "I was only moving the last Christmas cookie somewhere safer;
  unfortunately, the safest place was my mouth." Clean mechanics,
  familiar shape -- the turn is visible from "somewhere safer".
- "Grandma said the secret ingredient was love, and I wasn't
  about to let the last Christmas cookie go unloved." Sweet rather
  than funny; it earns a smile where the brief asks for a laugh.
- "We were going to split the last Christmas cookie, but my half
  kept getting bigger until it was the whole thing." True to life,
  but slow: the punchline is a process, not a snap.
- "In my defense, the gingerbread man started it: he ran, I
  chased, and the last Christmas cookie lost." The chase is fun,
  but it borrows a nursery rhyme the judge may read as a familiar
  joke with a cookie swapped in.
- Any Santa, diet, crumbs or "it looked lonely" line. Those are
  the first excuses every entrant reaches for, and the brief puts
  originality ahead of mere competence.

Chosen text: 95 characters, 20 words, one line -- a snowman cookie
who saw too much, and a speaker who finished the job.
"""

import os
from pathlib import Path

ENTRY = (
    "The last Christmas cookie was a snowman who saw what I did "
    "to his family, so I ate the witness."
)

MAX_CHARS = 120
# Judge criterion 4 asks for short and well timed with nothing
# spare; a word cap guards that directly, since 120 characters of
# short words could still ramble. The chosen line is 20 words, so
# 24 leaves headroom for a revision without letting padding in.
MAX_WORDS = 24


def validate(text: str) -> str:
    """Enforce the gate plus exactly one clean line; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end on its punchline punctuation")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )
    if len(set(w.lower().strip(".!?,") for w in words)) < len(words) - 2:
        # A crisp line may repeat a pronoun once or twice ("I",
        # "his"); heavier repetition reads as padding, not rhythm.
        raise ValueError("entry repeats words too heavily for one crisp line")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
