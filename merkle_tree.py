"""Binary Merkle tree with SHA-256 inclusion proofs."""
from __future__ import annotations

import hashlib
from typing import List, Sequence, Tuple, Union


def _coerce(value: Union[str, bytes]) -> bytes:
    if isinstance(value, str):
        return value.encode("utf-8")
    if isinstance(value, (bytes, bytearray)):
        return bytes(value)
    raise TypeError("leaves must be str or bytes")


def _hash(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


class MerkleTree:
    """Immutable Merkle tree over a non-empty list of leaves."""

    def __init__(self, values: Sequence[Union[str, bytes]]) -> None:
        leaves = [_coerce(value) for value in values]
        if not leaves:
            raise ValueError("at least one leaf is required")
        self.leaf_count = len(leaves)
        levels: List[List[str]] = [[_hash(leaf) for leaf in leaves]]
        while len(levels[-1]) > 1:
            current = levels[-1]
            if len(current) % 2:
                current = current + [current[-1]]
            levels.append(
                [
                    _hash(bytes.fromhex(current[index]) + bytes.fromhex(current[index + 1]))
                    for index in range(0, len(current), 2)
                ]
            )
        self._levels = levels

    @property
    def root(self) -> str:
        return self._levels[-1][0]

    def proof(self, index: int) -> List[Tuple[str, str]]:
        """Return [(sibling_hash, "left" | "right"), ...] for one leaf."""
        if not 0 <= index < self.leaf_count:
            raise IndexError("leaf index out of range")
        proof: List[Tuple[str, str]] = []
        for level in self._levels[:-1]:
            if index % 2 == 0:
                sibling = level[index + 1] if index + 1 < len(level) else level[index]
                proof.append((sibling, "right"))
            else:
                proof.append((level[index - 1], "left"))
            index //= 2
        return proof

    @staticmethod
    def verify(
        root: str, leaf: Union[str, bytes], proof: Sequence[Tuple[str, str]]
    ) -> bool:
        current = _hash(_coerce(leaf))
        for sibling, side in proof:
            if side == "left":
                current = _hash(bytes.fromhex(sibling) + bytes.fromhex(current))
            elif side == "right":
                current = _hash(bytes.fromhex(current) + bytes.fromhex(sibling))
            else:
                raise ValueError(f"invalid proof side {side!r}")
        return current == root
