
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parents[1]

raw_dir = ROOT / "data" / "raw"
processed_dir = ROOT / "data" / "processed" / "ligand_input_copies"

compounds = ["daidzein", "phloridzin", "puerarin", "vitexin"]

def sha256(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()

print("PTP1B Ligand File Validation")
print("-" * 35)

all_valid = True

for compound in compounds:
    filename = f"{compound}_3d.sdf"

    raw_file = raw_dir / filename
    processed_file = processed_dir / filename

    if not raw_file.exists() or not processed_file.exists():
        print(f"{compound}: MISSING FILE")
        all_valid = False
        continue

    if sha256(raw_file) == sha256(processed_file):
        print(f"{compound}: VERIFIED - identical to raw input")
    else:
        print(f"{compound}: FAILED - files differ")
        all_valid = False

print("-" * 35)
print("Overall status:", "PASS" if all_valid else "CHECK REQUIRED")
