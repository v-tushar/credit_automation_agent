from langgraph.graph import StateGraph, END
from .state import CreditState
from .nodes import consent_node, ingest_node, fe_node, risk_node, policy_node, offer_node

graph = StateGraph(CreditState)
graph.add_node("consent", consent_node)
graph.add_node("ingest", ingest_node)
graph.add_node("fe", fe_node)
graph.add_node("risk", risk_node)
graph.add_node("policy", policy_node)
graph.add_node("offer", offer_node)

graph.set_entry_point("consent")
graph.add_edge("consent", "ingest")
graph.add_edge("ingest", "fe")
graph.add_edge("fe", "risk")
graph.add_edge("risk", "policy")
graph.add_edge("policy", "offer")
graph.add_edge("offer", END)

app = graph.compile()
