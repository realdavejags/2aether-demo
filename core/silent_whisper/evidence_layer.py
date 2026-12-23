from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List, Any


@dataclass
class EvidenceRecord:
    """
    Represents a single piece of evidence used by Silent Whisper.
    """
    evidence_type: str
    data: Dict[str, Any]
    confidence: float = 1.0
    timestamp: datetime = datetime.utcnow()


class EvidenceStore:
    """
    Central evidence storage used by Silent Whisper reasoning engines.

    Engines should not depend on each other directly.
    Instead, they read and write evidence to this store.
    """

    def __init__(self):
        self.evidence: Dict[str, List[EvidenceRecord]] = defaultdict(list)

    def add(self, evidence_type: str, data: Dict[str, Any], confidence: float = 1.0):
        """
        Add a new piece of evidence to the store.
        """

        record = EvidenceRecord(
            evidence_type=evidence_type,
            data=data,
            confidence=confidence,
            timestamp=datetime.utcnow()
        )

        self.evidence[evidence_type].append(record)

    def get(self, evidence_type: str) -> List[EvidenceRecord]:
        """
        Retrieve evidence records of a specific type.
        """
        return self.evidence.get(evidence_type, [])

    def all(self) -> Dict[str, List[EvidenceRecord]]:
        """
        Return the entire evidence store.
        """
        return dict(self.evidence)