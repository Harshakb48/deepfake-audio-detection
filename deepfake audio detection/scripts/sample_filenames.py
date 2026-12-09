# scripts/sample_filenames.py
from pathlib import Path

ROOT = Path('data')
SAMPLE_PER_FOLDER = 20

def sample():
    if not ROOT.exists():
        print("data/ not found. Run from project root.")
        return
    for variant in sorted([p for p in ROOT.iterdir() if p.is_dir()]):
        print(f"\n== Variant: {variant.name} ==")
        # find the single nested folder (like for-2seconds or for-norm)
        nested = [p for p in variant.iterdir() if p.is_dir()]
        if not nested:
            print("  (no nested folder found under variant)")
            continue
        # For each split under that nested folder
        for split in sorted([p for p in nested[0].iterdir() if p.is_dir()]):
            print(f"  - Split: {split.name} (samples up to {SAMPLE_PER_FOLDER})")
            files = [f.name for f in sorted(split.iterdir()) if f.is_file()]
            if not files:
                print("      (no files)")
            else:
                for fname in files[:SAMPLE_PER_FOLDER]:
                    print("     ", fname)

if __name__ == '__main__':
    sample()
