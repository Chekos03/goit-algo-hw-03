import sys
from pathlib import Path
import shutil

def parse_args():
    args = sys.argv[1:]
    if len(args) == 0:
        raise ValueError("Потрібно вказати шлях до вихідної директорії")
    if len(args) == 1:
        source = Path(args[0])
        destination = Path("dist")
    elif len(args) == 2:
        source = Path(args[0])
        destination = Path(args[1])
    else:
        raise ValueError("Забагато аргументів")
    
    if not source.exists():
        raise FileNotFoundError("Вихідна директорія не існує")
    
    if not source.is_dir():
        raise NotADirectoryError("Вихідний шлях не є директорією")
    
    if destination.exists():
        if not destination.is_dir():
            raise NotADirectoryError("Шлях призначення існує, але це не директорія")
    else:
        destination.mkdir(parents=True)

    return source, destination


def walk_directory(current_path: Path, destination_path: Path):
    for item in current_path.iterdir():
        if item == destination_path:
            continue
        if item.is_file():
            try:
                copy_file(item, destination_path)
            except Exception:
                continue
            continue
        if item.is_dir():
            try:
                walk_directory(item, destination_path)
            except Exception:
                continue
            continue

def copy_file(source_file: Path, destination_root: Path):
    try:
        suffix = source_file.suffix.lower() 
        if suffix:
            folder_name = suffix[1:] 
        else:
            folder_name = "no_extension"

        ext_dir = destination_root / folder_name
        ext_dir.mkdir(parents=True, exist_ok=True)
        target_path = ext_dir / source_file.name
        shutil.copy2(source_file, target_path)

    except Exception as err:
        print(f"Помилка копіювання '{source_file}': {err}")


def main():
    try:
        source, destination = parse_args()
        print(f"Читання директорії: {source}")
        print(f"Файли будуть скопійовані в: {destination}")
        walk_directory(source, destination)
        print("Копіювання завершено!")
    except Exception as err:
        print(f"Помилка: {err}")

if __name__ == "__main__":
    main()








