# claim.py

from dataclasses import dataclass
from typing import Optional, Dict, Any
import sqlite3
from datetime import datetime


@dataclass
class Claim:
    signal_id: int
    topic: str
    market: str
    instrument: str
    claim_type: str
    claim_summary: str
    hypothesis: Optional[str]
    counterfactual: Optional[str]
    confidence: Optional[float]
    status: str = "new"
    created_at: Optional[str] = None

    def assert_mutable(self) -> None:
        if self.status == "resolved":
            raise ValueError("Resolved claims are immutable.")

    @classmethod
    def from_signal(
        cls,
        signal: Dict[str, Any],
        *,
        market: str,
        instrument: str,
        claim_type: str,
        claim_summary: str,
        hypothesis: Optional[str] = None,
        counterfactual: Optional[str] = None,
    ) -> "Claim":
        """
        Create a Claim from a raw SignalBot signal.

        Interpretation fields MUST be provided explicitly.
        """
        return cls(
            signal_id=signal["id"],
            topic=signal["topic"],
            market=market,
            instrument=instrument,
            claim_type=claim_type,
            claim_summary=claim_summary,
            hypothesis=hypothesis,
            counterfactual=counterfactual,
            confidence=signal.get("confidence"),
            created_at=datetime.utcnow().isoformat()
        )

    def persist(self, db_path: str) -> None:
        if self.status == "resolved":
             raise ValueError("Cannot persist a resolved claim as new.")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO claims (
                signal_id,
                topic,
                market,
                instrument,
                claim_type,
                claim_summary,
                hypothesis,
                counterfactual,
                confidence,
                status,
                created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                self.signal_id,
                self.topic,
                self.market,
                self.instrument,
                self.claim_type,
                self.claim_summary,
                self.hypothesis,
                self.counterfactual,
                self.confidence,
                self.status,
                self.created_at,
            )
        )

        conn.commit()
        conn.close()
