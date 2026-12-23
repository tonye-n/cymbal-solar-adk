# Cymbal Solar ADK: Lab 2 independent practice repository

**Not the official starter repository. No challenge implementation tasks have been completed.**

## Local setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
pytest -q tests/test_scaffold.py
```

## Test-driven workflow
The five **approved** local acceptance tests are defined now in `tests/test_multi_agent.py`, named exactly as in the challenge. They are expected to FAIL until implemented. Run them individually after each task:

```bash
pytest -q tests/test_multi_agent.py::test_diagnostic_agent_memory_persistence
pytest -q tests/test_multi_agent.py::test_vector_search_rag_grounding
pytest -q tests/test_multi_agent.py
```

The scaffold smoke tests are separate in `tests/test_scaffold.py`. Do not interpret green scaffold tests as completion of the challenge. See `docs/CONTRACTS.md` for expected data contracts and `docs/DEPLOYMENT.md` for cloud deployment and cleanup.

## Work order
1. Task 1: `agent/diagnostic_agent.py` session store, context, telemetry and safe RAG fallback.
2. Task 2: `agent/tools.py` deterministic local embeddings, cosine similarity and retrieval ranking.
3. Task 3: `agent/supervisor_agent.py` conditional inventory/dispatch and escalation.
4. Task 4: `app/main.py` wiring, Docker build, Cloud Run deployment and HTTP validation.

The task 1 test may require a safe RAG fallback while Task 2 remains incomplete. Use the official source if it becomes available to reconcile signatures and fixtures.
