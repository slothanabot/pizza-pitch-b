"""Pitch the 1 kg High-Protein Pizza — make.fun entry (account B).

Writes one short pitch for the 1 kg high-protein pizza to entry.txt in
the output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Deterministic: no network, no randomness, no file reads.
"""

import os


PITCH = (
    "One kilo. One pizza. All yours — and it still packs about 135 g of protein.\n"
    "\n"
    "The dough does the heavy lifting: 200 g self-raising flour kneaded with "
    "200 g fat-free Greek yoghurt. On top: 150 g passata, 120 g light mozzarella, "
    "200 g chicken breast, 20 g parmesan, and 110 g peppers and red onion. "
    "The yoghurt and chicken carry the protein; the cheese melts and the "
    "crust crunches.\n"
    "\n"
    "220°C, 12–15 minutes in your oven. No mixer, no proving. It smells like "
    "Friday night and eats like it — except the macros read like meal prep. "
    "Bake it, eat it all: protein target done by dinner.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
