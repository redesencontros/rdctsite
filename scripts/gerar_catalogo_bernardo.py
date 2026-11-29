
from pathlib import Path
import json

# Raiz do repositório
ROOT = Path(__file__).resolve().parent.parent

# Pasta de conteúdos do Bernardo
CONTENT_DIR = ROOT / "bernardostumpf" / "conteudos"

# Catálogo gerado
OUTPUT_FILE = ROOT / "bernardostumpf" / "catalogo.json"

SUPPORTED_TYPES = {
    ".jpg": "image",
    ".jpeg": "image",
    ".png": "image",
    ".gif": "image",
    ".webp": "image",

    ".mp4": "video",
    ".webm": "video",

    ".mp3": "audio",
    ".wav": "audio",
    ".ogg": "audio",

    ".txt": "text",
    ".html": "html",
    ".htm": "html",
    ".js": "script",
    ".url": "embed",
}


def main():
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)

    catalog = []

    for file_path in sorted(CONTENT_DIR.rglob("*")):

        if not file_path.is_file():
            continue

        extension = file_path.suffix.lower()

        if extension not in SUPPORTED_TYPES:
            continue

        item_type = SUPPORTED_TYPES[extension]

        # Caminho relativo à página bernardostumpf/
        relative_path = file_path.relative_to(
            ROOT / "bernardostumpf"
        ).as_posix()

        item = {
            "type": item_type,
            "src": relative_path,
            "title": file_path.stem
        }

        # Arquivo .url: lê e valida a URL
        if item_type == "embed":

            url = file_path.read_text(
                encoding="utf-8-sig"
            ).strip()

            if not (
                url.startswith("https://")
                or url.startswith("http://")
            ):
                print(f"URL inválida ignorada: {file_path}")
                continue

            item["src"] = url

        catalog.append(item)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT_FILE.write_text(
        json.dumps(
            catalog,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print(f"{len(catalog)} conteúdo(s) encontrado(s).")
    print(f"Catálogo atualizado: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
