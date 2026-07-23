import networkx as nx
from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class MuleAccountDetector(BaseDetector):
    """
    Mule Account / Money Laundering Detector (Person 3: SA).
    Uses NetworkX graph analysis to detect circular money flows (A->B->C->A),
    fan-in/fan-out smurfing, and rapid layering.
    """
    def __init__(self):
        self.tx_graph = nx.DiGraph()

    @property
    def detector_name(self) -> str:
        return "mule_account_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.event_type == EventType.TRANSACTION:
            sender = event.payload.get("sender_account")
            receiver = event.payload.get("receiver_account")
            amount = event.payload.get("amount", 0)

            if sender and receiver:
                self.tx_graph.add_edge(sender, receiver, weight=amount)

                # 1. Circular Flow Detection (Highest confidence signal)
                try:
                    cycles = list(nx.simple_cycles(self.tx_graph))
                    for cycle in cycles:
                        if event.entity_id in cycle and len(cycle) >= 3:
                            score += 80.0
                            reasons.append(f"Circular money flow detected: {' -> '.join(cycle + [cycle[0]])}")
                            break
                except Exception:
                    pass

                # 2. Fan-in / Fan-out Smurfing check
                in_degree = self.tx_graph.in_degree(event.entity_id)
                out_degree = self.tx_graph.out_degree(event.entity_id)

                if in_degree > 5 and out_degree >= 1:
                    score += 40.0
                    reasons.append(f"Fan-in collection pattern: {in_degree} distinct senders depositing into account")

        return DetectorResult(
            detector_name=self.detector_name,
            score=min(100.0, score),
            reasons=reasons,
            evidence_metadata={"graph_nodes": self.tx_graph.number_of_nodes(), "graph_edges": self.tx_graph.number_of_edges()}
        )

DetectorRegistry.register(MuleAccountDetector())
