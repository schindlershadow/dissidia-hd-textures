#!/usr/bin/env python3
"""make_hashes.py - writes hashes.txt: one line per textures/<id>.png, "<id> <fnv1a64 of the file, 16 hex>".

The game reads hashes.txt to update an installed pack: it downloads only the textures whose hash differs from its copy.
Run it after changing any texture, and commit hashes.txt with the textures."""
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fnv(path):
    h = 1469598103934665603
    with open(path, "rb") as f:
        for b in f.read():
            h = ((h ^ b) * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def main():
    d = os.path.join(HERE, "textures")
    ids = sorted(f[:-4] for f in os.listdir(d) if f.endswith(".png"))
    with open(os.path.join(HERE, "hashes.txt"), "w") as out:
        out.write("# <id> <fnv1a64 of textures/<id>.png> - written by tools/make_hashes.py\n")
        for i in ids:
            out.write("%s %016x\n" % (i, fnv(os.path.join(d, i + ".png"))))
    print(len(ids), "textures")


if __name__ == "__main__":
    main()
