from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import Alert, AuditLog, Transaction
from app.schemas import TransactionRecordRequest, TransactionResponse
from app.services.anomaly import detector
from app.services.blockchain import validate_tx_hash
from app.services.risk import calculate_risk

router = APIRouter(prefix="/transaction", tags=["transaction"])


@router.post("/record", response_model=TransactionResponse)
def record_transaction(
    payload: TransactionRecordRequest,
    db: Session = Depends(get_db),
    actor=Depends(require_roles("admin", "exchange")),
):
    exists = db.query(Transaction).filter(Transaction.tx_hash == payload.tx_hash).first()
    if exists:
        raise HTTPException(status_code=400, detail="Transaction already recorded")

    tx_check = validate_tx_hash(payload.tx_hash)
    if not tx_check.get("valid"):
        raise HTTPException(status_code=400, detail=f"Blockchain validation failed: {tx_check.get('reason')}")

    now = payload.timestamp or datetime.utcnow()
    recent = (
        db.query(Transaction)
        .filter(Transaction.sender_wallet == payload.sender_wallet)
        .order_by(Transaction.timestamp.desc())
        .first()
    )
    rapid_movement = bool(recent and (now - recent.timestamp) < timedelta(minutes=15))

    velocity = payload.amount / 15 if rapid_movement else payload.amount / 60
    anomaly_score = detector.score(payload.amount, velocity)

    risk_score, risk_level, metadata = calculate_risk(
        db=db,
        amount=payload.amount,
        receiver_wallet=payload.receiver_wallet,
        sender_wallet=payload.sender_wallet,
        cross_border=payload.cross_border,
        rapid_movement=rapid_movement,
        anomaly_score=anomaly_score,
    )

    tx = Transaction(
        tx_hash=payload.tx_hash,
        sender_wallet=payload.sender_wallet,
        receiver_wallet=payload.receiver_wallet,
        amount=payload.amount,
        crypto_type=payload.crypto_type,
        timestamp=now,
        exchange_id=payload.exchange_id,
        risk_score=risk_score,
        risk_level=risk_level,
        rapid_movement=rapid_movement,
        anomaly_score=anomaly_score,
    )
    db.add(tx)

    if risk_level == "High":
        db.add(
            Alert(
                tx_hash=payload.tx_hash,
                wallet_address=payload.receiver_wallet,
                risk_level=risk_level,
                message=f"High-risk transaction detected ({','.join(metadata['reasons'])})",
            )
        )

    db.add(
        AuditLog(
            actor_email=actor.email,
            action="transaction_record",
            payload=f"tx_hash={payload.tx_hash}",
        )
    )

    db.commit()
    db.refresh(tx)
    return tx


@router.get("/{tx_hash}", response_model=TransactionResponse)
def get_transaction(tx_hash: str, db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange", "investigator"))):
    tx = db.query(Transaction).filter(Transaction.tx_hash == tx_hash).first()
    if not tx:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return tx
