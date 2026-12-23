"""Five local challenge-aligned acceptance tests, NOT official Google tests.

These are deliberately RED until Tasks 1-3 are implemented. Do not weaken
assertions to make them pass. They assert the documented observable contracts.
"""
from agent.diagnostic_agent import DiagnosticAgent
from agent.supervisor_agent import GridCareSupervisorAgent
from agent.tools import query_hardware_manuals


def test_diagnostic_agent_memory_persistence():
    agent = DiagnosticAgent()
    first = agent.process_query("session-1", "Check inverter INV-HG-101 telemetry")
    second = agent.process_query("session-1", "What is its current status?")
    session = agent.get_or_create_session("session-1")
    assert first["session_id"] == second["session_id"] == "session-1"
    assert session["context"]["device_id"] == "INV-HG-101"
    assert session["context"]["model"]
    assert session["context"]["telemetry"]
    assert session["history"][0]["role"] == "system"
    assert len(session["history"]) >= 3
    assert isinstance(session["tool_calls"], list)


def test_vector_search_rag_grounding():
    results = query_hardware_manuals("power module inverter fault", top_k=2)
    assert isinstance(results, list)
    assert 0 < len(results) <= 2
    assert all(item["similarity_score"] >= 0.50 for item in results)
    assert all(all(k in item for k in ("manual_id", "title", "content")) for item in results)
    assert [r["similarity_score"] for r in results] == sorted((r["similarity_score"] for r in results), reverse=True)


def test_supervisor_multi_agent_a2a_orchestration():
    result = GridCareSupervisorAgent().route_request("s-in-stock", "Inverter INV-HG-101 needs power module replace")
    assert result["supervisor_status"] == "COMPLETED"
    assert result["diagnostic"]["context"]["device_id"] == "INV-HG-101"
    assert result["inventory"]["part_number"] == "HG-PM-480"
    assert result["inventory"]["status"]["in_stock"] is True
    assert result["dispatch"]["dispatch_status"] == "CONFIRMED"
    assert result["dispatch"]["device_id"] == "INV-HG-101"


def test_supervisor_out_of_stock_escalation():
    result = GridCareSupervisorAgent().route_request("s-backorder", "Inverter INV-HG-101 needs fuse replacement PV-FUSE-100A")
    assert result["supervisor_status"] == "ESCALATED_BACKORDER"
    assert result["inventory"]["status"]["in_stock"] is False
    assert result["dispatch"] is None


def test_supervisor_triage_only_flow():
    result = GridCareSupervisorAgent().route_request("s-triage", "What is the temperature of inverter INV-HG-101?")
    assert result["supervisor_status"] == "COMPLETED"
    assert result["diagnostic"] is not None
    assert result["inventory"] is None
    assert result["dispatch"] is None
