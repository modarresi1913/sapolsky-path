"""DAG integrity checks for sapolsky_dag.json (WP-M1-2; metric 3 of PLAN.md).

Checks: unique ids, edge endpoints exist, acyclicity (Kahn), provenance
(evidence_level + source on every node and edge), orphan nodes, and minimum
counts (>=30 nodes, >=40 edges). Exits 0 with a notice while the file is
absent so the bootstrap pipeline stays green; the checks become blocking as
soon as the DAG lands.
"""
import json
import sys
from collections import deque
from pathlib import Path

MIN_NODES = 30
MIN_EDGES = 40
REQUIRED_PROVENANCE = ("evidence_level", "source")


def check(data, errors):
    nodes = data.get("nodes")
    edges = data.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        errors.append("top level must contain 'nodes' and 'edges' lists")
        return
    ids = set()
    for node in nodes:
        nid = node.get("id")
        if not nid:
            errors.append("node without 'id'")
            continue
        if nid in ids:
            errors.append(f"duplicate node id: {nid}")
        ids.add(nid)
        layer = node.get("layer")
        if layer and not nid.startswith(f"{layer}-"):
            errors.append(f"node {nid}: id does not start with its layer prefix '{layer}-'")
        for field in REQUIRED_PROVENANCE:
            if not node.get(field):
                errors.append(f"node {nid}: missing '{field}' (provenance)")
    adjacency = {nid: [] for nid in ids}
    indegree = {nid: 0 for nid in ids}
    degree = {nid: 0 for nid in ids}
    seen_edges = set()
    for edge in edges:
        src, dst = edge.get("from"), edge.get("to")
        key = (src, dst)
        if key in seen_edges:
            errors.append(f"duplicate edge {src}->{dst}")
        seen_edges.add(key)
        if src not in ids or dst not in ids:
            errors.append(f"edge {src}->{dst}: unknown endpoint")
            continue
        adjacency[src].append(dst)
        indegree[dst] += 1
        degree[src] += 1
        degree[dst] += 1
        for field in REQUIRED_PROVENANCE:
            if not edge.get(field):
                errors.append(f"edge {src}->{dst}: missing '{field}' (provenance)")
    order, queue = [], deque(n for n, d in indegree.items() if d == 0)
    while queue:
        cur = queue.popleft()
        order.append(cur)
        for nxt in adjacency[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if len(order) != len(ids):
        errors.append("graph contains a cycle (topological sort incomplete)")
    orphans = sorted(n for n, d in degree.items() if d == 0)
    if orphans:
        errors.append(f"orphan nodes (no edges): {', '.join(orphans)}")
    if len(ids) < MIN_NODES:
        errors.append(f"node count {len(ids)} below minimum {MIN_NODES}")
    if len(seen_edges) < MIN_EDGES:
        errors.append(f"edge count {len(seen_edges)} below minimum {MIN_EDGES}")


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else Path("knowledge/sapolsky_dag.json")
    if not path.exists():
        print(f"[skip] {path} not seeded yet (WP-M1-2); checks activate once it lands")
        return 0
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[fail] {path}: invalid JSON ({exc})")
        return 1
    errors = []
    check(data, errors)
    if errors:
        for err in errors:
            print(f"[fail] {err}")
        return 1
    n = len(data.get("nodes", []))
    e = len(data.get("edges", []))
    print(f"[ok] DAG integrity: {n} nodes, {e} edges, acyclic, full provenance")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
