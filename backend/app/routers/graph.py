from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.services.graph_service import build_wallet_graph

router = APIRouter(prefix="/graph", tags=["graph"])


@router.get("/{wallet}")
def wallet_graph(wallet: str, db: Session = Depends(get_db), actor=Depends(require_roles("admin", "exchange", "investigator"))):
    return build_wallet_graph(db, wallet)
