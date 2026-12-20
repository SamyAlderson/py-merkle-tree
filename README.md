# py-merkle-tree

Builds a binary Merkle tree over arbitrary leaves and produces compact inclusion proofs that can be verified independently.

A data structure written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- SHA-256 over decoded sibling hashes, Bitcoin-style
- Odd levels duplicate the last hash
- Verification is a static method with no shared state

Domain: data-structure. Keywords: `cryptography`, `merkle-tree`, `integrity`.

## Layout

```text
.
├── merkle_tree.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_merkle_tree.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from merkle_tree import MerkleTree

tree = MerkleTree(["alpha", "beta", "gamma"])
proof = tree.proof(1)
print(MerkleTree.verify(tree.root, "beta", proof))  # True
print(MerkleTree.verify(tree.root, "evil", proof))  # False
```

## API

| Symbol | Description |
| --- | --- |
| `MerkleTree(leaves)` | Build the tree from str or bytes leaves. |
| `tree.root` | Hex SHA-256 root hash. |
| `tree.proof(index)` | Inclusion proof as (hash, side) pairs. |
| `MerkleTree.verify(root, leaf, proof)` | Check a proof statically. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

The tree is built once and immutable. Duplicating the last node is a known second-preimage caveat shared with early Bitcoin trees.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.
