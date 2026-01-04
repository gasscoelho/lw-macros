from pathlib import Path

from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent


def png_to_ico(
    png_path: Path,
    ico_path: Path,
    sizes=None,
):
    if sizes is None:
        sizes = [
            (16, 16),
            (24, 24),
            (32, 32),
            (48, 48),
            (64, 64),
            (128, 128),
            (256, 256),
        ]

    img = Image.open(png_path).convert("RGBA")
    img.save(ico_path, format="ICO", sizes=sizes)

    print(f"ICO created: {ico_path}")


def main():
    png_to_ico(
        png_path=BASE_DIR / "assets" / "images" / "app-icon-1024.png",
        ico_path=BASE_DIR / "assets" / "images" / "app.ico",
    )


if __name__ == "__main__":
    main()
