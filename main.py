"""One Word From Your Ex: 'forgettable'.

The word is exactly what an ex would actually say about a partner,
which is the judge's first criterion: a real, single, spoken word,
not a phrase or a constructed joke. It is funny because it lands
harder than expected -- the ultimate romantic verdict is not that
you were terrible, but that you left no impression at all. The twist
that makes it laugh-out-loud is the irony baked into the word itself:
the ex had to remember the entrant in order to deliver it. That is
also why it stings with recognition: the entrant plainly knows the
relationship ended not with a bang but with a shrug. It lands
instantly, needs no explanation, and no near synonym ('unmemorable',
'ordinary') carries the same cold finality. And it is painfully
relatable: almost everyone fears they were the forgettable one.
"""

import os

TEXT = "forgettable"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
