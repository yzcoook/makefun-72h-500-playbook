#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

The playbook is a fixed text: a step-by-step plan for a solo developer
with no upfront capital and an AI coding assistant to earn a first $500
in 72 hours, paid on completion. Every step names the platform, the buyer
and their pain point, the deliverable, the price, and the exact outreach
message. The steps add up: $150 + $150 + $100 + $100 = $500 in 72 hours.
"""

import os

PLAYBOOK = """72H, $0 TO $500: solo dev + AI assistant, paid on completion.

H0-6 UPWORK $150: Shopify owner, checkout errors lose orders. Fix it; prove with a test-order video. Say: "Hi [Name], your checkout fails at payment. Fixed today for $150, paid once a test order succeeds. May I start?"

H6-24 FIVERR $150: course creator, 6s page leaks signups. Page under 2s + before/after speed video. Say: "Hi, your page takes 6s - that costs signups. Under 2s in 24h, $150. Shall I start?"

H24-48 CONTRA $100: SaaS founder, trials stall at setup. 3-email onboarding flow wired in. Say: "Hi [Name], trials stall at setup; I wire a 3-email flow for $100, paid when a trial completes setup. Live tomorrow?"

H48-72 REDDIT r/forhire $100: Etsy seller hand-merging two shops' sales. Python script merging both CSVs into one sheet. Say: "Hi, I build your CSV merger today for $100, paid when it runs on your files. Send one?"

Total $150+$150+$100+$100=$500, paid on completion. Start now."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PLAYBOOK.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters")


if __name__ == "__main__":
    main()
