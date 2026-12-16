# Dissidia Recomp HD textures: ASTC (phones)

The same textures as the `main` branch, converted to ASTC (ARM's `.astc` container) for Android, about 73% of the size of the PNGs.
Each file carries its mip levels after level 0 (a "PRMP" tail, see `texpack_astc.py`), so a GPU with ASTC samples the blocks as they
are; game builds before the tail decode level 0 and ignore it.
The game downloads this branch on phones and keeps it up to date from `hashes.txt` (`<id> <fnv1a64 of textures/<id>.astc>`).

Made from `main` with `games/dissidia/tools/texpack_astc.py` in the game repository: each texture gets the largest block (6x6, 5x5, 4x4)
that keeps the alpha-weighted PSNR at 40 dB or more. Do not edit these files by hand: change the PNG on `main` and convert again.

Upscales by schindlershadow with Real-ESRGAN (BSD-3-Clause). The artwork belongs to Square Enix; this is an unofficial fan project.
