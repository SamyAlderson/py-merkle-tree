from __future__ import annotations

from merkle_tree import MerkleTree

def main() -> None:
    leaves = ["block-0", "block-1", "block-2", "block-3", "block-4"]
    tree = MerkleTree(leaves)
    print("root:", tree.root)
    for index, leaf in enumerate(leaves):
        proof = tree.proof(index)
        print(index, leaf, "verified:", MerkleTree.verify(tree.root, leaf, proof))


if __name__ == "__main__":
    main()
