"""Green baseline checks, separate from the five assessed behaviours."""
from agent.prompt import DIAGNOSTIC_AGENT_SYSTEM_PROMPT
from agent.supervisor_agent import A2AMessage
from agent.tools import HARDWARE_KNOWLEDGE_BASE, get_inverter_telemetry, check_parts_inventory

def test_prompt_present():
    assert DIAGNOSTIC_AGENT_SYSTEM_PROMPT

def test_a2a_schema():
    msg = A2AMessage(sender="Supervisor", recipient="InventoryAgent", action="check_stock", payload={"part_number":"HG-PM-480"})
    assert msg.payload["part_number"] == "HG-PM-480"

def test_seed_data():
    assert len(HARDWARE_KNOWLEDGE_BASE) >= 6
    assert get_inverter_telemetry("INV-HG-101")["device_id"] == "INV-HG-101"
    assert check_parts_inventory("PV-FUSE-100A")["in_stock"] is False
