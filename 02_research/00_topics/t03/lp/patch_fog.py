"""Apply Evo-1's fog fix to the installed rlinf-liberoplus 0.1.5 (run once at image build).

The packaged fog() adds a 256x256 plasma map to the camera image, so any other image
size fails. RLinf Evo-1 renders 448x448, and LIBERO-Plus noise levels 31-40 call fog().
Evo-1 resizes the map to the image (libero-plus-eval/libero-plus-eval.patch, Evo-1 commit
20208538); this script makes the same change. The original file is kept as
env_wrapper.py.orig, and both versions are tried on a 448x448 image.
"""
import ast
import shutil
import sysconfig
from pathlib import Path

import numpy as np

F = Path(sysconfig.get_paths()["purelib"]) / "liberoplus/liberoplus/envs/env_wrapper.py"
OLD_IMPORT = "from skimage.filters import gaussian\n"
NEW_IMPORT = OLD_IMPORT + "from skimage.transform import resize\n"
OLD = ("    x = np.array(x) / 255.\n"
       "    max_val = x.max()\n"
       "    x += c[0] * plasma_fractal(wibbledecay=c[1])[:256, :256][..., np.newaxis]\n")
NEW = ("    x = np.array(x, dtype=np.float32) / 255.\n"
       "    h, w, ch = x.shape\n"
       "\n"
       "    noise = plasma_fractal(wibbledecay=c[1])\n"
       "    noise = resize(noise, (h, w), order=1, preserve_range=True)\n"
       "    noise = noise[..., np.newaxis]\n"
       "    noise = np.repeat(noise, ch, axis=-1)\n"
       "\n"
       "    max_val = x.max()\n"
       "    x += c[0] * noise\n")


def fog_from(src: str):
    """fog() of one source text, without importing the module (it needs MuJoCo and Wand)."""
    from skimage.transform import resize
    keep = [n for n in ast.parse(src).body
            if isinstance(n, ast.FunctionDef) and n.name in ("plasma_fractal", "fog")]
    g = {"np": np, "resize": resize}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(F), "exec"), g)
    return g["fog"]


def main() -> None:
    src = F.read_text()
    assert src.count(OLD) == 1 and src.count(OLD_IMPORT) == 1, f"unexpected {F}"
    new = src.replace(OLD_IMPORT, NEW_IMPORT).replace(OLD, NEW)
    img = np.random.default_rng(0).integers(0, 256, (448, 448, 3), dtype=np.uint8)
    try:
        fog_from(src)(img, severity=1)
        print("original fog: ran at 448x448")
    except ValueError as e:
        print(f"original fog: ValueError at 448x448 ({e})")
    out = fog_from(new)(img, severity=1)
    assert out.shape == img.shape, out.shape
    shutil.copy2(F, F.with_suffix(".py.orig"))
    F.write_text(new)
    print(f"patched fog: {out.shape} at 448x448; wrote {F}")


if __name__ == "__main__":
    main()
