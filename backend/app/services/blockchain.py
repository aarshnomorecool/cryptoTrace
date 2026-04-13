from web3 import Web3

from app.config import get_settings

settings = get_settings()
web3_client = Web3(Web3.HTTPProvider(settings.blockchain_rpc_url))


def validate_tx_hash(tx_hash: str) -> dict:
    if not Web3.is_hex(tx_hash):
        return {"valid": False, "reason": "Invalid hex hash"}

    try:
        tx = web3_client.eth.get_transaction(tx_hash)
        return {
            "valid": True,
            "hash": tx.hash.hex(),
            "from": tx["from"],
            "to": tx["to"],
            "value_wei": int(tx["value"]),
            "chain_id": settings.blockchain_chain_id,
        }
    except Exception as exc:
        return {"valid": False, "reason": str(exc)}


def wallet_balance(address: str) -> dict:
    try:
        checksum = Web3.to_checksum_address(address)
        balance_wei = web3_client.eth.get_balance(checksum)
        return {
            "address": checksum,
            "balance_wei": int(balance_wei),
            "balance_eth": float(Web3.from_wei(balance_wei, "ether")),
        }
    except Exception as exc:
        return {"address": address, "error": str(exc)}
