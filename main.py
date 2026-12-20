"""One-line sick-day excuse entry.

Variants considered (rubric: specific, visual, final twist, office-relatable):
1. Thermometer 101, couch says finally, boss-voice buffering at 12%.
2. Caught what the office plant has: wilting by the window, unwatered.
3. Sneezed so hard my calendar cleared itself; Outlook scared to reschedule.
4. Fever, chills, and a doctor's note typed by my cat sitting on the laptop.
5. Stomach doing parkour, head a drum solo, HR begging me to stop describing it.
6. Knees filed a formal complaint when I stood; my bed won the appeal.
7. Coughed once and the houseplants leaned away like a synergy meeting started.
8. Woke up sounding like a haunted printer: low toner, paper jam, beeping.
9. So contagious my router blinked red and my laptop asked for a mask.
10. Fever peaked, soup judging me, blanket promoted to middle management.
11. Sneezed into my coffee; now it has more culture than team-building.
12. Body in airplane mode: no signal, fever icon, desperate to recharge.
13. Read the same email six times and replied 'per my last sneeze'.
14. Throat sandpaper, voice a kazoo, office needs no kazoo standup.

Winner by rubric: variant 13, sharpened below. It is specific (six reads
of one email), visual (the reply), office-relatable (email phrasing), and
the twist lands at the end instead of trailing off generically.
"""

import os

LINE = (
    "I'm calling in sick: I read the same email six times, "
    "replied 'per my last sneeze,' and even my laptop told me to log off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
