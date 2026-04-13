from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.models import Blacklist, Transaction


def compute_frequency(db: Session, wallet: str, within_hours: int = 24) -> int:
    cutoff = datetime.utcnow() - timedelta(hours=within_hours)
    return (
        db.query(Transaction)
        .filter(
            (Transaction.sender_wallet == wallet) | (Transaction.receiver_wallet == wallet),
            Transaction.timestamp >= cutoff,
        )
        .count()
    )


def calculate_risk(
    db: Session,
    amount: float,
    receiver_wallet: str,
    sender_wallet: str,
    cross_border: bool,
    rapid_movement: bool,
    anomaly_score: float,
) -> tuple[int, str, dict]:
    score = 0
    reasons = []

    if amount > 10000:
        score += 30
        reasons.append("large_amount")

    is_blacklisted = db.query(Blacklist).filter(Blacklist.wallet_address == receiver_wallet).first() is not None
    if is_blacklisted:
        score += 40
        reasons.append("blacklisted_receiver")

    frequency = compute_frequency(db, sender_wallet)
    if frequency > 5:
        score += 20
        reasons.append("high_frequency")

    if cross_border:
        score += 10
        reasons.append("cross_border")

    if rapid_movement:
        score += 10
        reasons.append("rapid_movement")

    if anomaly_score > 0.7:
        score += 15
        reasons.append("ml_anomaly")

    score = min(score, 100)
    if score <= 30:
        level = "Low"
    elif score <= 70:
        level = "Medium"
    else:
        level = "High"

    metadata = {"frequency": frequency, "is_blacklisted": is_blacklisted, "reasons": reasons}
    return score, level, metadata
