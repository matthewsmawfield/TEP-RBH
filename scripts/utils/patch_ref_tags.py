"""
Byte-level schema-version patcher for CRDS reference files.

Operational reference files are written against asdf-transform schema versions
newer than the installed asdf-transform-schemas (max 0.6.0) recognizes. The
affected transforms (add/subtract/compose/concatenate/identity/remap_axes/
polynomial) are mathematically stable across these version increments, and
every replacement is exactly length-preserving, so the FITS/ASDF byte layout
is undisturbed. Patches in place; idempotent.
"""
import sys
from pathlib import Path

REPLACEMENTS = [
    (b"transform/add-1.4.0", b"transform/add-1.3.0"),
    (b"transform/subtract-1.4.0", b"transform/subtract-1.3.0"),
    (b"transform/compose-1.4.0", b"transform/compose-1.3.0"),
    (b"transform/concatenate-1.4.0", b"transform/concatenate-1.3.0"),
    (b"transform/identity-1.4.0", b"transform/identity-1.3.0"),
    (b"transform/remap_axes-1.5.0", b"transform/remap_axes-1.4.0"),
    (b"transform/polynomial-1.3.0", b"transform/polynomial-1.2.0"),
]
assert all(len(a) == len(b) for a, b in REPLACEMENTS)


def patch_file(path):
    data = path.read_bytes()
    counts = {}
    new = data
    for old, rep in REPLACEMENTS:
        n = new.count(old)
        if n:
            counts[old.decode().split("/")[-1]] = n
            new = new.replace(old, rep)
    if counts:
        path.write_bytes(new)
    return counts


def patch_tree(root):
    root = Path(root)
    results = {}
    for f in sorted(list(root.rglob("*.fits")) + list(root.rglob("*.asdf"))):
        c = patch_file(f)
        if c:
            results[str(f)] = c
    return results


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "data/rbh1_jwst/crds_cache/references"
    res = patch_tree(root)
    for f, c in res.items():
        print(f"{f}: {c}")
    print(f"patched {len(res)} files")
