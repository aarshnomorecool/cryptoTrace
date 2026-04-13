from collections import defaultdict

from sqlalchemy.orm import Session

from app.models import Transaction


def build_wallet_graph(db: Session, seed_wallet: str, depth: int = 2) -> dict:
    edges = []
    nodes = set([seed_wallet])
    frontier = {seed_wallet}

    for _ in range(depth):
        next_frontier = set()
        if not frontier:
            break

        txs = (
            db.query(Transaction)
            .filter((Transaction.sender_wallet.in_(frontier)) | (Transaction.receiver_wallet.in_(frontier)))
            .all()
        )

        for tx in txs:
            edges.append(
                {
                    "source": tx.sender_wallet,
                    "target": tx.receiver_wallet,
                    "tx_hash": tx.tx_hash,
                    "amount": tx.amount,
                    "risk_level": tx.risk_level,
                }
            )
            nodes.add(tx.sender_wallet)
            nodes.add(tx.receiver_wallet)
            next_frontier.add(tx.sender_wallet)
            next_frontier.add(tx.receiver_wallet)

        frontier = next_frontier - nodes

    adjacency = defaultdict(list)
    for e in edges:
        adjacency[e["source"]].append(e["target"])

    # Predictive laundering path is an experimental best-effort next-hop suggestion.
    predictions = []
    for node in list(nodes)[:20]:
        next_hops = adjacency.get(node, [])
        if next_hops:
            predictions.append({"from": node, "likely_next": next_hops[:3]})

    return {
        "nodes": [{"id": n} for n in nodes],
        "edges": edges,
        "predictions": predictions,
    }
