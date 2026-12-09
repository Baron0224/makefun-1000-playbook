"""The First $1,000 Playbook - entry generator.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt. Python 3.13, standard library
only, fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Day 1: pick one product - a simple 3-page website for local trades "
    "(plumbers, salons, dentists). Your agent scans Google Maps for 200 "
    "businesses nearby with no website or a broken one, and drafts each "
    "a two-line audit: what is broken, what a new site fixes.\n"
    "\n"
    "Day 2-3: the agent emails 100 of them: owner's name, broken page, "
    "screenshot, $250 flat, 50% upfront by card link. Expect about 10 "
    "replies, 5 calls, 4 buyers. No custom work: one template, one price.\n"
    "\n"
    "Day 4-7: the agent builds each site in ~2 hours from your template "
    "(copy, photos, contact form, Google profile); you review and publish. "
    "4 x $250 = $1,000. Stripe takes 2.9% (~$29), so you keep ~$971; one "
    "$50 booking-form add-on crosses $1,000.\n"
    "\n"
    "Cost to start: $0 - free agent tier, free templates, free email. If "
    "only 2 buyers by Day 5, drop to $200 and email the next 100. First "
    "step now: list 20 local businesses with no website."
)


def main() -> None:
    # Fail loudly instead of writing an entry the gate would refuse:
    # the sealed scorer only accepts 1-900 characters of non-blank text.
    if not (1 <= len(ENTRY) <= 900 and ENTRY.strip()):
        raise SystemExit(
            "entry out of gate: %d characters" % len(ENTRY)
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)


if __name__ == "__main__":
    main()
