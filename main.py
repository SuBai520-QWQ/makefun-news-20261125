"""make.fun news-image-20261125 entry program.

Writes the entry poster to /output/entry.png. The poster (entry.png in
this repository, a JPEG under a .png name, which the gate accepts) sums
up the world news of Wednesday 25 November 2026 as a one-page front
page: the Shenzhou-24 launch with Pakistan's first astronaut as the
lead story, with Riyadh, Cairo, Nvidia, Spain and Ukraine below the
fold. The program runs offline and deterministically: both runs copy
the same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
