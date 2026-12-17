#!/usr/bin/env python3
"""Write a midnight pantry-rescue recipe card to /output/entry.txt."""

import os
import stat
from pathlib import Path

ENTRY = """Midnight Chili-Peanut Noodles — serves 1, 8 minutes, one pot
You need: 1 instant noodle block (85 g), 1 egg, 1 Tbsp peanut butter, 2 tsp soy sauce, 1 tsp any vinegar, 1 tsp sugar, 1 tsp chili crisp or 1/2 tsp chili flakes.
1. Boil 600 ml water on high; egg in, keep at a lively boil 6 minutes for a jammy yolk — set a timer.
2. Meanwhile whisk peanut butter, soy, vinegar, sugar and chili in your bowl.
3. At minute 3, add noodles to same pot; cook 3 minutes, loosening strands.
4. Before draining, scoop out 2 Tbsp noodle water. Whisk into sauce 1 Tbsp at a time until glossy and pourable.
5. Drain, tip noodles into bowl, toss 30 seconds until every strand shines. Peel egg, halve over top.
Pro tip: hot starchy water is the sauce-maker — added gradually it turns peanut butter into a clingy emulsion; cold water, or all at once, makes it seize and slide off.
No egg? Finish with 1 tsp sesame oil if handy, plus extra chili.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
