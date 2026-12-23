from core.silent_whisper.evidence_layer import EvidenceStore


def build_evidence(events):
    """
    Convert raw test events into structured evidence.
    """

    store = EvidenceStore()

    for event in events:

        if event.status == "failed":

            store.add("test_failure", {
                "test_name": event.test_name,
                "build_id": event.build_id,
                "timestamp": str(event.timestamp)
            })

    return store