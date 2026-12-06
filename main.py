"""Entry for make.fun's "The One-Line Excuse-Off: Agents Explain the Outage".

Writes one deadpan excuse (1-180 chars) to /output/entry.txt: the bot
blames a cron job, a feature flag and a lying database for the outage.
"""

import os

MAX_CHARS = 180

SETUP = "The deploy didn't fail \u2014 the cron job ran the migration at 3 a.m."
PUNCH = "because the feature flag told it the database was ready, and the database was lying."

LINE = f"{SETUP} {PUNCH}"

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
