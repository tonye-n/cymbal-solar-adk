# Cloud Run rehearsal (after implementation)

Use a dedicated personal project and verify billing/project/region before deployment. Example commands below are not executed by the scaffold.

```bash
export PROJECT_ID="your-explicit-project-id"
gcloud config set project "$PROJECT_ID"
gcloud builds submit . --tag "gcr.io/${PROJECT_ID}/gridcare-agent-service:v1"
gcloud run deploy gridcare-agent-service \
  --image "gcr.io/${PROJECT_ID}/gridcare-agent-service:v1" \
  --platform managed --region us-central1 --memory 1Gi --cpu 1 \
  --max-instances 4 --no-allow-unauthenticated
```

The real challenge specifies `--allow-unauthenticated`; use it only when intentionally reproducing that requirement. For a private rehearsal, use authenticated calls. The gcr.io naming convention may use Artifact Registry-backed storage; inspect actual storage before deletion.

## Validation
When the application is complete, GET `/health` should return `HEALTHY` and registered agents; POST `/agent/query` with `{"session_id":"test-live-1","query":"Inverter INV-HG-101 needs power module replace"}` should show completed diagnostic/inventory/dispatch flow. Scaffold `/health` intentionally returns `SCAFFOLD_ONLY`.

## Cleanup
```bash
gcloud run services delete gridcare-agent-service --region us-central1 --project "$PROJECT_ID"
```
Delete the exact image tag or digest in the registry where it was stored, and inspect Cloud Build source buckets, logs and any auxiliary resources. Do not delete shared repositories or unrelated images. Cloud Run can incur costs from requests and allocated resources, not only idle storage.
