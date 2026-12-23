"""Task 1: stateful diagnostic agent practice scaffold."""
from typing import Any
from .prompt import DIAGNOSTIC_AGENT_SYSTEM_PROMPT
from .tools import get_inverter_telemetry, query_hardware_manuals

class DiagnosticAgent:
    def __init__(self) -> None:
        self.system_prompt = DIAGNOSTIC_AGENT_SYSTEM_PROMPT
        # TODO 1: initialise self._sessions = {}
        raise NotImplementedError("Task 1 TODO 1: initialise session storage")

    def get_or_create_session(self, session_id: str) -> dict[str, Any]:
        # TODO 2: store system-prompt history, device context and tool_calls.
        raise NotImplementedError("Task 1 TODO 2: session persistence")

    def _extract_device_id(self, query: str) -> str | None:
        # Local practice helper; adjust when official scaffold becomes available.
        import re
        match = re.search(r"\bINV-[A-Z]+-\d+\b", query.upper())
        return match.group(0) if match else None

    def process_query(self, session_id: str, query: str) -> dict[str, Any]:
        # TODO 3: extract device ID, retrieve telemetry, update context.
        # TODO 4: retrieve query_hardware_manuals(query, top_k=2) with safe fallback.
        raise NotImplementedError("Task 1 TODOs 3-4: telemetry and RAG grounding")
