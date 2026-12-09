# scripts/inspect_dataset.py
import os
from pathlib import Path

ROOT = Path('data')

def sample_files(p: Path, n=5):
    files = [f.name for f in sorted(p.iterdir()) if f.is_file()]
    return files[:n]

def inspect():
    if not ROOT.exists():
        print("data/ folder not found. Make sure you're running from project root.")
        return

    print(f"Inspecting dataset under: {ROOT.resolve()}\n")
    for variant in sorted([p for p in ROOT.iterdir() if p.is_dir()]):
        print(f"== Variant: {variant.name} ==")
        for split in sorted([p for p in variant.iterdir() if p.is_dir()]):
            print(f"  - Split: {split.name}")
            # list immediate subfolders
            subfolders = [d.name for d in sorted(split.iterdir()) if d.is_dir()]
            if subfolders:
                print(f"      subfolders (possible classes): {subfolders}")
                for sub in sorted([d for d in split.iterdir() if d.is_dir()]):
                    count = sum(1 for _ in sub.rglob('*') if _.is_file())
                    print(f"        -> {sub.name}: {count} files; sample: {sample_files(sub)}")
            else:
                # no subfolders — list files and sample filenames
                files = [f for f in sorted(split.iterdir()) if f.is_file()]
                print(f"      files in folder: {len(files)} files; sample: {sample_files(split)}")
        print()

if __name__ == '__main__':
    inspect()
