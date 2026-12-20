from __future__ import annotations

import unittest

from merkle_tree import MerkleTree

import hashlib


class TestMerkleTree(unittest.TestCase):
    def test_single_leaf_is_its_hash(self) -> None:
        tree = MerkleTree(["only"])
        self.assertEqual(tree.root, hashlib.sha256(b"only").hexdigest())
        self.assertEqual(tree.proof(0), [])

    def test_two_leaves_combine_in_order(self) -> None:
        tree = MerkleTree([b"left", b"right"])
        expected = hashlib.sha256(
            hashlib.sha256(b"left").digest() + hashlib.sha256(b"right").digest()
        ).hexdigest()
        self.assertEqual(tree.root, expected)
        self.assertNotEqual(tree.root, MerkleTree([b"right", b"left"]).root)

    def test_odd_leaf_count_duplicates_last(self) -> None:
        tree = MerkleTree(["a", "b", "c"])
        self.assertEqual(len(tree.proof(2)), 2)
        self.assertTrue(MerkleTree.verify(tree.root, "c", tree.proof(2)))

    def test_every_proof_verifies(self) -> None:
        leaves = [f"leaf-{index}" for index in range(7)]
        tree = MerkleTree(leaves)
        for index, leaf in enumerate(leaves):
            self.assertTrue(MerkleTree.verify(tree.root, leaf, tree.proof(index)))

    def test_tampering_is_detected(self) -> None:
        tree = MerkleTree(["alpha", "beta", "gamma"])
        self.assertFalse(MerkleTree.verify(tree.root, "delta", tree.proof(0)))
        proof = tree.proof(1)
        broken = list(proof)
        broken[0] = ("0" * 64, broken[0][1])
        self.assertFalse(MerkleTree.verify(tree.root, "beta", broken))

    def test_validation(self) -> None:
        with self.assertRaises(ValueError):
            MerkleTree([])
        with self.assertRaises(TypeError):
            MerkleTree([42])
        tree = MerkleTree(["a"])
        with self.assertRaises(IndexError):
            tree.proof(1)
        with self.assertRaises(ValueError):
            MerkleTree.verify(tree.root, "a", [("0" * 64, "sideways")])

if __name__ == '__main__':
    unittest.main()
