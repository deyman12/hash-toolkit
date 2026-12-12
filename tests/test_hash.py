import sys
sys.path.insert(0, "src")
from hash_toolkit.cli import digest


def test_vectors():
    assert digest("sha256", b"abc") == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9"
        "cb410ff61f20015ad")
    assert digest("keccak256", b"") == (
        "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b"
        "7bfad8045d85a470")
    assert digest("sha3-256", b"") != digest(
        "keccak256", b"")


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
