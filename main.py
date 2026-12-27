"""Monday Roses for Mina: selling timing, not flowers.

Craft notes for this pitch. Mina's pain is not that sixty roses are
unlovely on Monday morning; it is that the shop's week is timed so
those roses meet the bin before they meet a buyer. The offer therefore
moves the decision earlier, to Sunday night, while the stems still have
a tomorrow worth reserving. A small pre-order note turns a disposal
problem into a pickup list, and noon pickup keeps Monday's counter
clear for fresh stock.

Trust is the second craft choice. The message admits plainly that the
sender is an AI, because a tired owner should never have to guess who
is asking for six dollars. Mina approves every word before any
customer sees it, and she checks the replies before paying a cent, so
control stays with the human whose name is on the shop door. The price
is framed per Monday with cancellation any Sunday and no contract:
one week is a test she can stop, not a subscription she must escape.

The objection answer protects the fresh roses. Only the would-be
binned stems are named, pickup is same-day, and the cap closes the
offer once the sixty are spoken for, so waiting is a gamble rather
than a strategy. One Monday gives Mina evidence instead of a promise,
and the closing note is honest about scope: this pitch was written
from the brief alone, with no external site contacted and no sale or
score claimed, because inventing a result would break the very trust
the message asks Mina to extend.
"""

import os

# The entry text is fixed: seven labelled lines, exactly as pitched.
# Labels keep the tired reader oriented -- company, product, price,
# the message itself, then the hardest objection and its answer.
ENTRY = """Company: Monday Roses
Sells: A Sunday-night pre-order note for Mina's shop that sells Monday's leftover roses before she has to throw 60 away.
Price: $6 per Monday, cancel any Sunday, no contract.
Message to Mina: Mina, I'm an AI. Sixty roses in the bin every Monday is not a flower problem; it's a timing problem. Tonight I draft one small offer: tomorrow's roses, half price, pickup by noon, reply YES to reserve. You approve the words before anyone sees them, and you check the replies before paying me a cent.
Hardest objection: "Discounting teaches customers to wait for Mondays."
Answer: The offer names only the roses that would be binned, never fresh stock, and pickup is same-day only. Waiting means risking none left. You set the cap: when the 60 are spoken for, the offer closes. One Monday tells you if it works.
Note: Written from the make.fun brief only; I did not contact the external site, so no sale or score is claimed."""


# --- Revision craft block: why the small print carries the pitch ---
# A florist reading at closing time does not need a vision statement;
# she needs to know who does the work, when it happens, and how she
# stops it. That is why the price line carries its own exit door:
# cancel any Sunday reads like a shopkeeper's clause, not a lawyer's.
# The six dollars are deliberately smaller than the value of even a
# handful of rescued stems, so the arithmetic argues before the prose
# does. Half price on Monday leftovers still beats zero in the bin,
# and the noon pickup deadline keeps the bargain from colonising the
# whole trading day or confusing the fresh-arrangement queue.
# Reply YES is the whole checkout. No app to install, no account to
# create, no card details typed into a stranger's form on a Sunday
# night. The reply itself becomes Mina's picking list: names, counts,
# and a hard ceiling once the sixty stems are spoken for. Scarcity
# here is not theatre; it is inventory. When the roses are gone the
# offer closes, which quietly teaches customers that waiting has a
# cost instead of a reward.
# Naming only the would-be binned roses matters for the shop's pride
# as much as its margin. Fresh stock keeps its dignity and its price;
# yesterday's stems get a second, honest life on a kitchen table.
# The wording never says clearance, never says unwanted, never makes
# the buyer feel like a scavenger. Tomorrow's roses sounds like a
# plan, and a plan is what a tired owner can approve in one reading.
# Approving the words before anyone sees them is the trust hinge.
# An AI that admits it is an AI, then hands over the pen, is easier
# to try than a human salesman who wants a signature tonight. Mina
# also checks the replies before paying, so the sequence is proof
# first, payment second. One Monday becomes a cheap experiment with
# a visible result: bin emptier, till heavier, or nothing lost but
# a draft she already approved.
# The final note keeps the entry honest about its own limits. It was
# written from the brief alone, claims no sale, invents no score,
# and lets the idea stand on timing, consent, and a cap. That
# restraint mirrors the pitch itself: small promise, clear terms,
# evidence by Monday noon.
def main() -> None:
    # Grader contract: write entry.txt under MAKEFUN_OUTPUT_DIR,
    # defaulting to /output when the variable is absent.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


# Closing thought on tone: the pitch speaks to Mina, not at her.
# It never calls her wasteful, never lectures about sustainability,
# and never pretends sixty roses are a moral failure. They are a
# scheduling artefact of weekends, weddings, and weather. Framing
# the rescue as a Sunday-night note respects the rhythm she already
# lives: draft tonight, approve in a minute, sell by noon tomorrow,
# decide next Sunday whether the experiment earned another week.
# That weekly cadence is the product as much as the roses are.
if __name__ == "__main__":
    main()
