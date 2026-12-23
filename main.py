import os

ENTRY = (
    "Two-Stage Sandalwood Ladder (inspired-by, not Le Labo's): base "
    "first, rested, sparkle last, so sandalwood stays in charge.\n"
    "Makes 10.00g concentrate. BASE: Ebanol 2.40g, Sandalore 1.60g, "
    "Iso E Super 2.00g, Ambroxan 0.80g, Atlas cedarwood 0.70g, "
    "Virginia cedarwood 0.50g, isobutyl quinoline 10% in DPG 0.30g "
    "(the leather). HEART: Hedione 0.60g, iris butter 10% 0.50g, "
    "violet leaf absolute 1% 0.20g. TOP: cardamom oil 0.25g, "
    "bergamot FCF 0.15g.\n"
    "1) Weigh base into amber glass, swirl, cap, rest dark 48h. "
    "2) Add heart, rest 24h. 3) Add top last; cardamom whispers over "
    "dry wood, never shouts. 4) Dilute 18% EDP: 1.80g concentrate + "
    "8.20g perfumer's alcohol. 5) Macerate 14 days cool/dark, shake "
    "daily week 1, sniff days 7 and 14; if cloudy, paper-filter, rest "
    "48h, then bottle.\n"
    "Swap rule: leather too sharp, quinoline 0.20g + 0.10g extra Iso "
    "E Super, still 10.00g.\n"
    "Safety: patch-test one spray inside elbow, wait 24h; never on "
    "broken skin, stop if red/itchy, keep from flame and eyes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
