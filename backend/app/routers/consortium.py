from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import AuditLog, ExchangeIntel
from app.schemas import IntelShareRequest

router = APIRouter(prefix="/consortium", tags=["consortium"])


@router.post("/share")
def share_intel(payload: IntelShareRequest, db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange"))):
    intel = ExchangeIntel(
        source_exchange_id=payload.source_exchange_id,
        target_wallet=payload.target_wallet,
        risk_note=payload.risk_note,
        confidence=payload.confidence,
    )
    db.add(intel)
    db.add(
        AuditLog(
            actor_email=actor.email,
            action="intel_share",
            payload=f"wallet={payload.target_wallet}",
        )
    )
    db.commit()
    return {"status": "shared", "wallet": payload.target_wallet}


@router.get("/intel")
def list_intel(db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange", "investigator"))):
    rows = db.query(ExchangeIntel).order_by(ExchangeIntel.created_at.desc()).limit(300).all()
    return [
        {
            "source_exchange_id": row.source_exchange_id,
            "target_wallet": row.target_wallet,
            "risk_note": row.risk_note,
            "confidence": row.confidence,
            "created_at": row.created_at,
        }
        for row in rows
    ]
