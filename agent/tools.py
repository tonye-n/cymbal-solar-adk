"""Synthetic telemetry, manuals and inventory for offline rehearsal."""
from typing import Any
import json
from pathlib import Path
_DATA = Path(__file__).resolve().parent.parent / "data"
from pydantic import BaseModel, Field

class InverterTelemetryQuery(BaseModel):
    device_id: str

class InverterTelemetryResponse(BaseModel):
    device_id: str
    model: str
    telemetry: dict[str, Any] = Field(default_factory=dict)

class ManualSearchQuery(BaseModel):
    query_text: str
    top_k: int = Field(default=2, ge=1)

class ManualSearchResult(BaseModel):
    manual_id: str
    title: str
    content: str
    similarity_score: float

class PartsInventoryQuery(BaseModel):
    part_number: str

class PartsInventoryResponse(BaseModel):
    part_number: str
    in_stock: bool
    depot: str | None = None
    qty: int = 0

HARDWARE_KNOWLEDGE_BASE = json.loads((_DATA / "hardware_manuals.json").read_text())

def get_inverter_telemetry(device_id: str) -> dict[str, Any]:
    records = json.loads((_DATA / "inverter_telemetry.json").read_text())
    return records.get(device_id, {"device_id": device_id, "model": "Unknown", "telemetry": {}})

def check_inverter_telemetry(query: InverterTelemetryQuery) -> InverterTelemetryResponse:
    return InverterTelemetryResponse(**get_inverter_telemetry(query.device_id))

def check_parts_inventory(part_number: str) -> dict[str, Any]:
    records = json.loads((_DATA / "parts_inventory.json").read_text())
    status = records.get(part_number, {"in_stock": False, "depot": None, "qty": 0})
    return {"part_number": part_number, **status}

def generate_text_embedding(text: str) -> list[float]:
    raise NotImplementedError("Practice TODO: choose a deterministic local embedding simulation")

def cosine_similarity(a: list[float], b: list[float]) -> float:
    raise NotImplementedError("Practice TODO: implement cosine similarity")

def query_hardware_manuals(query_text: str, top_k: int = 2) -> list[dict[str, Any]]:
    """Practice TODO: embed, score manuals, filter >= 0.50, sort and return top_k."""
    raise NotImplementedError("Task 2: implement vector retrieval")
