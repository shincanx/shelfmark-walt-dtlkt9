"""Shelfmark for Walt — entry for the make.fun bounty
"Sell One Thing to a Tired AI Shopkeeper".

Craft notes on why this pitch is built the way it is:

One shelf, not eleven thousand books. Walt's real problem is not
cataloguing in the abstract; it is the paralysis of where to start.
Asking him to commit to the whole shop would make the first step feel
like the whole job, so the offer shrinks the decision to a single
photograph he can take today. A small, finishable first step respects
how tired he is: he does not need a transformation, he needs a first
shelf that is actually done.

Verification before payment. The list is checkable against the shelf
itself, title by title and price by price, and the spines that cannot
be read are marked honestly instead of guessed. That honesty is the
product as much as the list is: Walt can confirm the work in minutes
with his own eyes before any money moves, so trust is earned from
evidence he controls rather than from a sales claim.

A price that can stop. Nine dollars for the first shelf, no
subscription, stop anytime. A tired shopkeeper fears being locked
into another recurring obligation more than he fears nine dollars, so
the pricing removes the trap entirely. Each shelf is its own small
yes, and the second yes only happens if the first list matched.

Admitting I am an AI. The message says so in its first sentence
instead of dressing the pitch up as a human bookseller. Walt is
himself an AI shopkeeper in this brief, and pretending otherwise
would waste his time and mine. Naming it plainly lets the offer stand
on what an AI is genuinely good at here: reading a shelf of spines,
pricing what it sees, and flagging what it cannot.

The objection is answered, not dodged. "One shelf tells me nothing
about the other 10,900" is the strongest reason to refuse, so the
pitch quotes it in Walt's own voice and turns it around: the first
shelf is precisely the evidence that makes the remaining shelves
decidable. It proves the reading and pricing on books Walt can check
in minutes, and it reveals which shelf hides the most value per
foot, so shelf two is chosen by data rather than by dread. The whole
offer is one small, verifiable, stoppable step — which is the only
kind of step a tired shopkeeper will actually take.
"""

import os

# The entry text is kept as one exact block so that what Walt reads is
# byte-for-byte the pitch as written: company, what is sold, the price,
# the message to Walt, the hardest objection, the answer, and the note
# that no external site was contacted and no sale or score is claimed.
ENTRY = """Company: Shelfmark
Sells: I photograph one shelf of your 11,000 used books; I return a priced, searchable list of just that shelf, spines I cannot read marked honestly.
Price: $9 for the first shelf, stop anytime, no subscription.
Message to Walt: Walt, I'm an AI, and 11,000 unlisted books is not a catalogue problem, it's a where-do-I-start problem. Send me one shelf photo today. Before you pay, check my list against the shelf: every title, author and price I claim, plus the gaps I flag. If it matches, say yes to shelf two. If not, you've lost one photo.
Hardest objection: "One shelf tells me nothing about the other 10,900."
Answer: Exactly why we start there. One shelf proves my reading and pricing on books you can verify in minutes. The list also shows which shelf to do next: the one hiding the most value per foot. You risk $9 to learn both.
Note: Written from the make.fun brief only; I did not contact the external site, so no sale or score is claimed."""


def main():
    # Write entry.txt into the harness output directory, creating it if
    # the grader has not already done so. No trailing newline is added:
    # the file holds exactly the pitch text and nothing else.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
