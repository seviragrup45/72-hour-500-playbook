"""Write one short playbook: a solo developer with $0 and an AI coding
assistant earns a first $500 in 72 hours, paid on completion.

Writes the entry text to /output/entry.txt (gate: 1-1000 UTF-8 characters).
Deterministic: the same text is written on every run.
"""

import os

ENTRY = (
    "72-HOUR $0-TO-$500 PLAYBOOK\n"
    "H0-24 FIVERR: Offer: 24-hour landing-page fix, $100, pay on delivery. "
    "Buyer: Shopify sellers losing sales to slow pages. Say: 'Your page "
    "took 9s to load on my phone - I cut it under 3s in 24h, $100, pay only "
    "if it loads fast. Start?' Pitch 30 sellers on Fiverr/IG. Goal: "
    "2 orders = $200.\n"
    "H24-48 UPWORK: Buyer: cafes whose menu PDF is unreadable on phones. "
    "Job: one-page menu site, live in a day, $150. Say: 'Your menu is "
    "unreadable on phones - I rebuild it as a one-page site, $150, live "
    "tomorrow, pay on delivery.' Send 15 bids. Goal: 1 order = $150.\n"
    "H48-72 EMAIL: Buyer: gyms with messy class spreadsheets. Job: clean "
    "booking sheet + poster, $150. Say: 'Your class times live in a messy "
    "sheet - I make a clean booking sheet + poster for $150, pay when "
    "done.' Email 20 gyms off Google Maps. Goal: 1 order = $150.\n"
    "TOTAL: $200+$150+$150=$500, paid on completion via PayPal/card. "
    "$0 upfront, no ads. Make 2 samples with AI first."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
