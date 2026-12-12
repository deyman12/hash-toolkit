"""Hash Toolkit CLI."""
import argparse
import hashlib
import sys

from hash_toolkit._keccak import keccak256
from hash_toolkit._secp import hash160

ALGORITHMS = {
    "sha256": lambda d: hashlib.sha256(d).digest(),
    "double-sha256": lambda d: hashlib.sha256(
        hashlib.sha256(d).digest()).digest(),
    "sha512": lambda d: hashlib.sha512(d).digest(),
    "sha3-256": lambda d: hashlib.sha3_256(d).digest(),
    "keccak256": keccak256,
    "blake2b": lambda d: hashlib.blake2b(d).digest(),
    "blake2s": lambda d: hashlib.blake2s(d).digest(),
    "hash160": hash160,
    "ripemd160": lambda d: hashlib.new("ripemd160",
                                       d).digest(),
}


def digest(algorithm: str, data: bytes) -> str:
    return ALGORITHMS[algorithm](data).hex()


def main(argv=None):
    parser = argparse.ArgumentParser(prog="hash-toolkit")
    parser.add_argument("algorithm",
                        choices=sorted(ALGORITHMS) + ["all"])
    parser.add_argument("input",
                        help="text, @file, or 0x hex")
    args = parser.parse_args(argv)
    if args.input.startswith("@"):
        with open(args.input[1:], "rb") as f:
            data = f.read()
    elif args.input.startswith("0x"):
        data = bytes.fromhex(args.input[2:])
    else:
        data = args.input.encode()
    names = sorted(ALGORITHMS) if args.algorithm == "all" \
        else [args.algorithm]
    for name in names:
        try:
            print(f"{name:16} {digest(name, data)}")
        except Exception as exc:
            print(f"{name:16} unavailable ({exc})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
