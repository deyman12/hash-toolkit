# Hash Toolkit

Every hash the chains use, one command: SHA-256, double-SHA256, SHA-512, SHA3-256, Keccak-256, Blake2b/s, Hash160, RIPEMD160.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/hash-toolkit.git
```

## Usage

```bash
hash-toolkit all "hello"
hash-toolkit keccak256 0xdeadbeef
hash-toolkit sha256 @file.bin
```

## Notes

- Keccak-256 is not SHA3-256: Ethereum uses the original Keccak padding. This tool keeps them separate and labeled.

## License

MIT
