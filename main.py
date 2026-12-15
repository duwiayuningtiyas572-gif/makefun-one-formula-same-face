import os

FORMULA = """MARA'S MOLE NEVER MOVES: LOCK+STYLE verbatim; only SLOTS vary.
LOCK(swap=character): Mara,34, oval narrow-jaw face; wide-set brown eyes (1-eye gap); straight brows; short straight nose, round tip; full-lower/thin-upper lips, left corner up; warm-olive porous skin; black center-part, straight hairline+tiny widow's peak; FIXED 3mm mole 1cm under LEFT eye: never moves/mirrors/fades.
STYLE+LIGHT: matte gouache, grainy paper, no gloss; ONLY #F2E3C9 #C96F4A #315C4D #1E2A32; key upper-left 45deg 3200K, cool rim R-rear 135deg, medium contrast.
SLOTS(defaults): SCENE=cafe|POSE=chin-on-hand|WARDROBE=rust|CAMERA=50mm eye-level|EXPRESSION=half-smile
LOCK x3: 1 tram/grip-rail/green-coat/35mm 2 market/oranges/cream-shirt/85mm 3 rooftop/parapet-lean/rust-dress/50mm
CHECK pass/fail: eye-gap/brows, nose/lips, mole-L/same-spot, hairline/peak, 5 fingers, no likeness drift, key UL-warm/rim-R, 4-hex/no palette creep, grain/matte non-plastic skin. FAIL: reroll/fix slot only, never redesign LOCK.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
