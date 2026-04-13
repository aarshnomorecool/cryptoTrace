from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import AuditLog, Transaction, User, Wallet
from app.schemas import WalletAddRequest
from app.services.blockchain import wallet_balance

router = APIRouter(prefix="/wallet", tags=["wallet"])


@router.post("/add")
def add_wallet(
    payload: WalletAddRequest,
    db: Session = Depends(get_db),
    actor=Depends(require_roles("admin", "exchange")),
):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    existing = db.query(Wallet).filter(Wallet.wallet_address == payload.wallet_address).first()
    if existing:
        raise HTTPException(status_code=400, detail="Wallet already linked")

    wallet = Wallet(
        user_id=payload.user_id,
        wallet_address=payload.wallet_address,
        blockchain=payload.blockchain,
    )
    db.add(wallet)
    db.add(
        AuditLog(
            actor_email=actor.email,
            action="wallet_add",
            payload=f"wallet={payload.wallet_address}",
        )
    )
    db.commit()
    return {"status": "linked", "wallet": payload.wallet_address}


@router.get("/{address}")
def wallet_history(address: str, db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange", "investigator"))):
    txs = (
        db.query(Transaction)
        .filter((Transaction.sender_wallet == address) | (Transaction.receiver_wallet == address))
        .order_by(Transaction.timestamp.desc())
        .limit(200)
        .all()
    )
    return {
        "wallet": address,
        "balance": wallet_balance(address),
        "transactions": [
            {
                "tx_hash": tx.tx_hash,
                "sender": tx.sender_wallet,
                "receiver": tx.receiver_wallet,
                "amount": tx.amount,
                "risk": tx.risk_level,
                "timestamp": tx.timestamp,
            }
            for tx in txs
        ],
    }
