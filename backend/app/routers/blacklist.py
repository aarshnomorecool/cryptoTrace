from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import AuditLog, Blacklist
from app.schemas import BlacklistAddRequest

router = APIRouter(prefix="/blacklist", tags=["blacklist"])


@router.post("/add")
def add_blacklist(payload: BlacklistAddRequest, db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange"))):
    entry = db.query(Blacklist).filter(Blacklist.wallet_address == payload.wallet_address).first()
    if entry:
        entry.reason = payload.reason
    else:
        entry = Blacklist(wallet_address=payload.wallet_address, reason=payload.reason)
        db.add(entry)

    db.add(
        AuditLog(
            actor_email=actor.email,
            action="blacklist_add",
            payload=f"wallet={payload.wallet_address}",
        )
    )
    db.commit()
    return {"status": "blacklisted", "wallet_address": payload.wallet_address}
