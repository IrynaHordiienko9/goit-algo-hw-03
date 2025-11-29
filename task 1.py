from pathlib import Path
import shutil
import argparse


def recursive_copy(source, destination):
    try:
        for entry in Path(source).iterdir():
            if entry.is_dir():
                recursive_copy(entry, destination)
            elif entry.is_file():
                ext = entry.suffix[1:] if entry.suffix else 'no_extension'
                target_dir = Path(destination) / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(entry, target_dir)
    except Exception as e:
        print(f"Помилка: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Копіює файли рекурсивно та сортує їх за розширенням.")
    parser.add_argument("source", help="Вихідна директорія")
    parser.add_argument("destination", nargs="?", default="dist", help="Директорія призначення (за замовчуванням dist)")
    args = parser.parse_args()

    if not Path(args.source).exists():
        print("Вихідна директорія не існує.")
    else:
        recursive_copy(args.source, args.destination)
        print("Готово: всі файли скопійовано та розсортовано.")
