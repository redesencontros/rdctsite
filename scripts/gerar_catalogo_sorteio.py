
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent

IMAGES_DIR = ROOT / "ativos" / "imagens" / "sorteio"
OUTPUT = IMAGES_DIR / "manifest.json"

EXTENSIONS = {
    ".avif",
    ".gif",
    ".jpeg",
    ".jpg",
    ".png",
    ".svg",
    ".webp",
}


def main():
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    images = sorted(
        (
            path.relative_to(ROOT).as_posix()
            for path in IMAGES_DIR.rglob("*")
            if path.is_file()
            and path.suffix.lower() in EXTENSIONS
            and path.name != "manifest.json"
            and not any(
                part.startswith(".")
                for part in path.relative_to(IMAGES_DIR).parts
            )
        ),
        key=str.lower
    )

    catalog = {
        "images": images
    }

    OUTPUT.write_text(
        json.dumps(
            catalog,
            ensure_ascii=False,
            indent=4
        ) + "\n",
        encoding="utf-8"
    )

    print(f"{len(images)} imagem(ns) encontrada(s).")
    print(f"Manifesto atualizado: {OUTPUT}")


if __name__ == "__main__":
    main()
