"""Gera/verifica SHA-256 dos nove CSVs originais, sem dependências externas."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [f"data/datatran{year}.csv" for year in range(2017, 2026)]
MANIFEST = ROOT / "CHECKSUMS.txt"

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("acao", choices=["gerar", "verificar"])
    args = parser.parse_args()
    missing = [name for name in FILES if not (ROOT / name).is_file()]
    if missing:
        parser.exit(1, "Arquivos ausentes: " + ", ".join(missing) + "\n")
    actual = {name: digest(ROOT / name) for name in FILES}
    if args.acao == "gerar":
        MANIFEST.write_text("".join(f"{h}  {name}\n" for name, h in actual.items()), encoding="utf-8")
        print("Manifesto gerado para nove arquivos.")
    else:
        expected = {}
        for line in MANIFEST.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                h, name = line.split(maxsplit=1)
                expected[name.strip()] = h
        if expected != actual:
            parser.exit(1, "Manifesto incompleto ou hashes divergentes.\n")
        print("Nove hashes conferem.")

if __name__ == "__main__":
    main()
