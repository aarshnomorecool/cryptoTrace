from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import AuditLog, User
from app.schemas import KYCVerifyRequest
from app.security import encrypt_json, hash_kyc_payload

router = APIRouter(prefix="/kyc", tags=["kyc"])


@router.post("/verify")
def verify_kyc(
    payload: KYCVerifyRequest,
    db: Session = Depends(get_db),
    actor=Depends(require_roles("admin", "exchange")),
):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    kyc_data = {
        "full_name": payload.full_name,
        "id_number": payload.id_number,
        "country": payload.country,
    }
    user.kyc_hash = hash_kyc_payload(kyc_data)
    user.kyc_encrypted = encrypt_json(kyc_data)
    db.add(
        AuditLog(
            actor_email=actor.email,
            action="kyc_verify",
            payload=f"user_id={payload.user_id}",
        )
    )
    db.commit()

    return {"status": "verified", "user_id": user.id, "kyc_hash": user.kyc_hash}
