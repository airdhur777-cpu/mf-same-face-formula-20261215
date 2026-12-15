import os

TEXT = """SAME-FACE FORMULA
LOCK (verbatim): Mara Vale, 34, oval face, wide-set amber eyes, straight thick brows, short straight nose, full lower lip, mole on left cheek, warm tan skin, visible pores, black centre-part bob, blunt fringe.
STYLE+LIGHT (verbatim): matte gouache editorial illustration, ink outlines, muted teal/ochre/rust, paper grain; soft key upper-left, cool rim right, low contrast, 4500K.
TEMPLATE: [LOCK]+[STYLE+LIGHT], [SCENE], [POSE=chin level, slight smile], [WARDROBE=rust coat], [CAMERA=85mm eye-level waist-up]. Change only [] slots; new character: replace LOCK once. Avoid: extra fingers, face morph, beauty filter, neon, harsh shadow.
SCENES (same locks): 1 rainy bookshop, umbrella, rust coat; 2 night train, reading, teal scarf; 3 dawn market, reaching for oranges, ochre jacket.
CHECK pass/fail: mole left, amber wide-set eyes, bob/fringe unchanged? key left/rim right? palette teal/ochre/rust only? 5 fingers, paper grain, no plastic skin? Any fail: reroll, never edit locks."""


def write_entry():
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    assert 1 <= len(TEXT) <= 1000
    write_entry()


if __name__ == "__main__":
    main()
