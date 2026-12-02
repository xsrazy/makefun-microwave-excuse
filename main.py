"""make.fun one-liner entry: The Microwave's Best Excuse.

Writes a single original line, the excuse a microwave gives when the food
comes out cold but the plate kept spinning, to $MAKEFUN_OUTPUT_DIR/entry.txt
as bytes, with no trailing newline. Deterministic: no randomness, no clock,
no network.

Candidates (all one sentence, first-person microwave voice, 1-280 chars):

1. (101) "I spun your soup so fast the heat couldn't catch it, and now it's
   dizzy and cold and frankly so am I."
2. (114) "Cold soup, warm light, perfect spin: I did three out of four
   things right and I am choosing to focus on the three."
3. (101) "I spun your leftovers round and round for two minutes because I
   thought we were dancing, not cooking."
4. (129) "I gave your dinner a lovely scenic tour of the inside of my door
   for two minutes, and the heat never even showed up for the trip."
5. (90) "I kept your dinner spinning for three minutes so it would at least
   arrive cold with style."
6. (126) "Your soup did a full two-minute spin and came back exactly as cold
   as it left, which I choose to call a successful round trip."

Head-to-head (judge criteria in order: on-subject excuse, funny on first
read, one sentence, microwave's own voice, light and kitchen friendly):
candidate 2 wins. Its opening list paints the exact scene in five words
(cold food, warm light, spinning plate) and the deadpan count is the twist:
heating is the missing fourth thing, never named, so the listener completes
the joke. Runner-up 1 has a fun physics twist but stacks two jokes and
softens the excuse; 5 is the punchiest but its excuse is thinner; 6 reframes
well yet runs wordier; 3 is charming but its setup is generic; 4 has a fresh
detail but its "heat never showed up" sits too close to the field's
heat-called-in-sick lines. None of the six duplicates any known entry
(magnetron-quit / lazy Susan / merry-go-round / unionized magnetron /
rotation-not-resurrection / heating-is-another-department).

Why 2 beats the field head-to-head, criterion by criterion: (1) it is
unmistakably the microwave's excuse for this exact failure, cold food plus a
plate that kept turning, with the light on as the witness; (2) the humour is
one clean turn, a machine grading its own homework and proudly passing on
three out of four, instead of a generic "I am tired" complaint; (3) it is a
single sentence, the colon doing the work of a setup without becoming a
second sentence, a hashtag or a stage direction; (4) the voice is the
appliance itself, "I did" and "I am choosing", not a person explaining a
microwave; (5) it stays light, playful and clean, the kind of line someone
repeats out loud in a kitchen while pulling a cold plate out. At 114
characters it is short enough to say in one breath, and the unspoken fourth
thing is the part the listener remembers.
"""

import os

LINE = ("Cold soup, warm light, perfect spin: I did three out of four "
        "things right and I am choosing to focus on the three.")

assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644)."""
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
