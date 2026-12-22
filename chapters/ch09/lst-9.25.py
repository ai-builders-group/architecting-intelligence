# --8<-- [start:lst-9.25]
# src/ingestion/merkle_delta.py
from __future__ import annotations

import hashlib
import json
from typing import Protocol
from pydantic import BaseModel
import asyncpg

class MerkleNode(BaseModel):
    path: list[str]
    node_hash: str
    chunk_ids: list[str] | None = None  # Leaf nodes only
    base_hash: str | None = None  # Root only: the published version it replaces

class StalePublisher(RuntimeError):
    """Another version was published after this tree was computed."""

class MerkleDeltaDetector:
    """Hierarchical delta detection using Merkle trees."""
    
    def __init__(self, pool: asyncpg.Pool):
        self.pool = pool
    
    async def detect_delta(
        self,
        tenant_id: str,
        document_id: str,
        document_hash: str,
        new_chunks: list[dict]
    ) -> tuple[list[dict], list[str], list[str], list[MerkleNode] | None]:
        """
        Compare new chunks against the stored Merkle tree. Writes nothing.
        
        Returns:
            (chunks_to_process, chunks_to_preserve, to_delete, new_tree)
            new_tree is the unpublished candidate tree, or None if unchanged.
            Stage the vectors first. In one transaction check the old version,
            apply additions and deletions, then store new_tree last
            (_store_merkle_tree). A crash before that leaves the old version current.
        """
        # Build Merkle tree for new chunks (one branch per logical section)
        new_tree = self._build_merkle_tree(document_hash, new_chunks)
        
        async with self.pool.acquire() as conn:
            # Fetch the published root for this tenant and document (single row).
            # Its document_hash is the old version; every lookup below uses it.
            root = await conn.fetchrow(
                "SELECT document_hash, node_hash FROM document_merkle_tree"
                " WHERE tenant_id = $1 AND document_id = $2 AND node_path = $3",
                tenant_id, document_id,
                []  # Empty path = root
            )
            
            if not root:
                # New document - process all chunks, publish the tree after indexing
                return new_chunks, [], [], new_tree
            published = root['document_hash']
            
            # Compare root hashes
            new_root = next(n for n in new_tree if n.path == [])
            new_root.base_hash = published  # rechecked when the tree is stored
            if root['node_hash'] == new_root.node_hash:
                # No changes - skip everything
                return [], [c['chunk_id'] for c in new_chunks], [], None
            
            # Root differs - fetch branch hashes
            existing_branches = await conn.fetch(
                "SELECT node_path, node_hash FROM document_merkle_tree WHERE tenant_id = $1 AND document_id = $2 AND document_hash = $3 AND array_length(node_path, 1) = 1",
                tenant_id, document_id, published
            )
            
            existing_branch_map = {
                tuple(row['node_path']): row['node_hash']
                for row in existing_branches
            }
            
            # Find dirty branches
            dirty_branches = []
            for node in new_tree:
                if len(node.path) == 1:  # Branch level
                    path_tuple = tuple(node.path)
                    if (path_tuple not in existing_branch_map
                            or existing_branch_map[path_tuple] != node.node_hash):
                        dirty_branches.append(node.path[0])
            
            # Dirty chunk IDs come from the new tree: a clean branch has the same
            # IDs and hashes as the published one, so only dirty branches are work
            dirty_chunk_ids = {
                cid for node in new_tree
                if len(node.path) == 1 and node.path[0] in dirty_branches
                for cid in node.chunk_ids}
            
            # Partition chunks
            chunks_to_process = [c for c in new_chunks
                                 if c['chunk_id'] in dirty_chunk_ids]
            chunks_to_preserve = [c['chunk_id'] for c in new_chunks
                                  if c['chunk_id'] not in dirty_chunk_ids]
            
            # ... compute to_delete, then return the unpublished tree
            # Stored chunk IDs the new version lacks, so removed text leaves the index
            stored = await conn.fetch(
                "SELECT chunk_ids FROM document_merkle_tree WHERE tenant_id = $1 AND document_id = $2 AND document_hash = $3 AND chunk_ids IS NOT NULL",
                tenant_id, document_id, published
            )
            new_ids = {c['chunk_id'] for c in new_chunks}
            to_delete = [i for row in stored for i in row['chunk_ids'] if i not in new_ids]
            
            return chunks_to_process, chunks_to_preserve, to_delete, new_tree
    
    def _build_merkle_tree(self, document_hash: str, chunks: list[dict]) -> list[MerkleNode]:
        """Build hierarchical Merkle tree from chunks."""
        nodes = []
        
        # One branch per logical section (a chapter, say): an inserted paragraph changes
        # only its own section's branch, where fixed groups of 100 shift every later one
        by_section: dict[str, list[dict]] = {}
        for c in chunks:
            by_section.setdefault(c['section_id'], []).append(c)
        for section_id, branch_chunks in by_section.items():
            branch_id = f"section_{section_id}"
            
            # Hash the section and its ordered (chunk_id, content_hash) pairs:
            # a shifted duplicate changes an ID, so its branch is dirty
            pairs = [(c['chunk_id'], c['content_hash']) for c in branch_chunks]
            branch_hash = hashlib.sha256(json.dumps(
                [section_id, pairs], separators=(",", ":")).encode()
            ).hexdigest()
            
            nodes.append(MerkleNode(
                path=[branch_id],
                node_hash=branch_hash,
                chunk_ids=[c['chunk_id'] for c in branch_chunks]
            ))
        
        # Hash the root
        branch_hashes = [[n.path[0], n.node_hash] for n in nodes]
        root_hash = hashlib.sha256(json.dumps(
            branch_hashes, separators=(",", ":")).encode()
        ).hexdigest()
        
        nodes.append(MerkleNode(
            path=[],
            node_hash=root_hash
        ))
        
        return nodes
    
    async def _store_merkle_tree(self, conn: asyncpg.Connection, tenant_id: str, document_id: str, document_hash: str, tree: list[MerkleNode]) -> None:
        """Publish the tree. Call inside the transaction that applies the delta.

        Raises StalePublisher if the published version is no longer the one the
        tree was computed against (the root's base_hash; None if new).
        """
        from datetime import datetime, UTC
        
        # One publisher per tenant and document at a time, until commit
        await conn.execute(
            "SELECT pg_advisory_xact_lock(hashtextextended($1, 0))",
            json.dumps([tenant_id, document_id]))
        current = await conn.fetchval(
            "SELECT document_hash FROM document_merkle_tree"
            " WHERE tenant_id = $1 AND document_id = $2 AND node_path = $3",
            tenant_id, document_id, [])
        expected = next(n for n in tree if n.path == []).base_hash
        if current != expected:
            raise StalePublisher(f"published {current!r}, expected {expected!r}")
        
        # Delete the old version's tree, whatever its document_hash
        await conn.execute(
            "DELETE FROM document_merkle_tree"
            " WHERE tenant_id = $1 AND document_id = $2",
            tenant_id, document_id
        )
        
        # Insert new tree
        await conn.executemany(
            """
            INSERT INTO document_merkle_tree (tenant_id, document_id, document_hash, node_path, node_hash, chunk_ids, created_at)
            VALUES ($1, $2, $3, $4, $5, $6, $7)
            """,
            [
                (
                    tenant_id,
                    document_id,
                    document_hash,
                    node.path,
                    node.node_hash,
                    node.chunk_ids,
                    datetime.now(UTC)
                )
                for node in tree
            ]
        )
# --8<-- [end:lst-9.25]
