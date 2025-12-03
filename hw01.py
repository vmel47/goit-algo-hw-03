import sys
from pathlib import Path
import shutil
from typing import Callable
from typing import Tuple

def is_valid_dir_path(path: str) -> bool:
    norm_path = Path(path)
    return norm_path.exists() and norm_path.is_dir()

def parse(args) -> Tuple[Path, Path]:
    if not args or len(args) < 2:
        raise ValueError("Using: python hw01.py <path/to/source/directory> <path/to/destination/>")
    if len(args) == 2:
        return Path(args[1]), Path("dist")  
    else:
        return Path(args[1]), Path(args[2])

def iterate_directory(source: Path, dest: Path, copy: Callable):
    try:
        for el in source.iterdir():
            if el.is_dir():
                iterate_directory(el, dest, copy)
            else:
                copy(el, dest)
    except PermissionError as e:
        print(f"Permission denied for directory: {source} -> {e}")
    except OSError as e:
        print(f"OS error while reading directory {source}: {e}")

    
def copy(file: Path, dest: Path):
    ext = file.suffix.lstrip(".")
    subdir = dest / ext
    Path.mkdir(subdir, parents=True, exist_ok=True)
    try:
        shutil.copy2(file, subdir)
    except PermissionError as e:
        print(f"Permission denied while copying {file} -> {subdir}: {e}")
    except OSError as e:
        print(f"OS error while copying {file} -> {subdir}: {e}")
    pass

def main():
    try:
        source, target = parse(sys.argv)
        if not is_valid_dir_path(source):
            raise FileNotFoundError(f"Source path does not exist: {source}")
        iterate_directory(source, target, copy)
    except (ValueError, FileNotFoundError) as e:
        print(e)
        return

if __name__ == "__main__":
    main()
