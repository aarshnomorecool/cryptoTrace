import csv
import io

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_roles
from app.models import Transaction

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/transactions.csv")
def export_transactions_csv(db: Session = Depends(get_db), actor=Depends(require_roles("admin", "investigator"))):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["tx_hash", "sender", "receiver", "amount", "risk_score", "risk_level", "timestamp"])

    for tx in db.query(Transaction).order_by(Transaction.timestamp.desc()).limit(1000).all():
        writer.writerow([
            tx.tx_hash,
            tx.sender_wallet,
            tx.receiver_wallet,
            tx.amount,
            tx.risk_score,
            tx.risk_level,
            tx.timestamp.isoformat(),
        ])

    output.seek(0)
    return StreamingResponse(iter([output.getvalue()]), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=transactions.csv"})


@router.get("/transactions.pdf")
def export_transactions_pdf(db: Session = Depends(get_db), actor=Depends(require_roles("admin", "investigator"))):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    y = 760
    pdf.setFont("Helvetica", 10)
    pdf.drawString(50, y, "CryptoTrace Transactions Report")
    y -= 20

    txs = db.query(Transaction).order_by(Transaction.timestamp.desc()).limit(100).all()
    for tx in txs:
        line = f"{tx.tx_hash[:12]}... {tx.sender_wallet[:8]} -> {tx.receiver_wallet[:8]} amount={tx.amount} risk={tx.risk_level}"
        pdf.drawString(50, y, line)
        y -= 14
        if y < 50:
            pdf.showPage()
            pdf.setFont("Helvetica", 10)
            y = 760

    pdf.save()
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=transactions.pdf"})
