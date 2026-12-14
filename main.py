"""What Your Phone Battery Really Thinks of You -- one line, <=25 words.

Candidates scored /5 on the judge rubric, in order:
(1) on-premise battery-at-3% verdict, (2) real laugh, not stock/shock,
(3) one specific recognisable everyday moment, (4) weary-witness voice,
(5) economy, no explaining the joke.

A 3% left, and you spent me watching strangers organize fridges you will
  never own.                                                        5/5/4/4/5=23
B 3% left, and you just used my flashlight to find the charger you
  carried all day.                                                  5/5/5/5/5=25
C I'm dying at 3% so you could watch a man pressure-wash a driveway
  in Ohio.                                                          5/5/4/4/4=22
D 3% left, and your last act was turning brightness up to check if I
  was really dying.                                                 5/4/5/5/4=23
E 3% left: somehow I'm dying and you're still refreshing the delivery
  app like the rider fears your thumb.                              5/4/5/4/3=21
F I've survived 400 screenshots of recipes you'll never cook; 3%
  feels generous.                                                   5/4/4/4/5=22
G 3%: you walked past three outlets to save me for an emergency, then
  opened TikTok.                                                    5/4/5/4/5=23
H I'm at 3% because you checked the weather eleven times instead of
  looking out the window beside you.                                4/4/4/4/3=19
I 3%: you set six alarms, snoozed all six, and still asked me for
  the time.                                                         4/3/5/4/4=20
J You kept me at full brightness to read 'how to save battery' at
  3 a.m.                                                            5/5/4/4/4=22

Winner B: the flashlight/charger paradox is a visual twist, not a stock
low-battery complaint; one concrete bag-search moment everyone knows;
deadpan witness voice; punch lands on the final words, nothing wasted.
"""

import os

ENTRY = (
    "3% left, and you just used my flashlight to find the charger "
    "you carried all day."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters; brief: 25 words or fewer.
    assert ENTRY.strip() and 1 <= len(ENTRY.encode("utf-8")) <= 200
    assert len(ENTRY.split()) <= 25
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:  # local run outside the harness sandbox
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
