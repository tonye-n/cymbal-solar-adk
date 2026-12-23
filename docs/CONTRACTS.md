# Lab 2 observable contracts (local interpretation)

Based on the supplied task description, not on Google's unavailable source.

## Session
`{session_id, history: [{role: system, content: prompt}], context: {device_id: None, model: None, telemetry: {}}, tool_calls: []}`.
Keep state across queries with the same session ID. In-memory state does not survive Cloud Run restarts or scale across instances.

## Retrieval
`query_hardware_manuals(query_text, top_k=2)` embeds query and each manual, computes cosine similarity, filters scores >= 0.50, sorts descending and returns top K. The local embedding simulation must be deterministic. Test against meaningful synthetic manuals.

## Orchestration
Always triage first. Only the **original user query** determines replacement intent. Map fuse to PV-FUSE-100A, fan to HG-FAN-ASSY, cell to PV-CELL-900, otherwise HG-PM-480. In-stock dispatch uses diagnostic device ID and inventory depot; out-of-stock escalates without dispatch; triage-only skips both.

`A2AMessage` is a local Pydantic envelope, not an interoperable network A2A service.

## Test provenance
`tests/test_scaffold.py`: green scaffold checks. `tests/test_multi_agent.py`: five local acceptance tests expected to fail before implementation. Google's actual test assertions and starter interfaces are unavailable; reconcile if the official repo becomes available.
