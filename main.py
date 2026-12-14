"""Write the product photo prompt formula entry to OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY_TEXT = (
    "FORMULA (new item: swap only PRODUCT and FINISH; keep all other slots): "
    "[PRODUCT] in [FINISH], [BACKGROUND: seamless white sweep, soft contact shadow], "
    "[LIGHTING: softbox key 45° left, fill card right, rim light behind], "
    "[ANGLE: 30° three-quarter view], [LENS: 100mm macro, f/11, all sharp], "
    "[STYLE: photorealistic e-commerce catalog, true color], "
    "[FRAME: square, centered, fills 80%], [EXCLUDE: hands, props, invented text]. "
    "EXAMPLE: 30 ml serum dropper bottle in glossy amber glass, gold cap, white label, "
    "seamless white sweep, soft contact shadow, softbox key 45° left, fill card right, "
    "rim light behind, 30° three-quarter view, 100mm macro, f/11, all sharp, "
    "photorealistic e-commerce catalog, true color, square, centered, fills 80%, "
    "no hands, props or invented text."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
