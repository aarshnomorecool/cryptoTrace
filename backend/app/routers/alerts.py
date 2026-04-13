from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import Alert
from app.schemas import AlertResponse

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("", response_model=list[AlertResponse])
def list_alerts(db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange", "investigator"))):
    return db.query(Alert).order_by(Alert.created_at.desc()).limit(200).all()
