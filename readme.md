# Upload GeoParquet to Google Cloud Storage

This document explains how to upload the synthetic Belgium real estate GeoParquet dataset to a **Google Cloud Storage (GCS) bucket**, for use with Cloud Run or other services.

---

## Authenticate with GCP

Make sure you have the **Google Cloud SDK** installed.
Also, enable billing.

```bash
gcloud auth login
```

```bash
gcloud config set project playground-many-points
```

Then create the bucket
```bash
gsutil mb -p playground-many-points -l europe-west1 gs://playground-real-estate
```
- -l specifies the location/region.
- If the bucket already exists, you can skip this step.

Allow it to be accessible publicly.
```bash
gcloud storage buckets add-iam-policy-binding gs://playground-real-estate 
  --member="allUsers" 
  --role="roles/storage.objectViewer"
```

You can disable this (something you would do to get using:
```bash
gcloud storage buckets remove-iam-policy-binding gs://playground-real-estate 
  --member="allUsers" 
  --role="roles/storage.objectViewer"
```
Upload the geoparquet file
```bash
gsutil cp synth-data/be_realestate.geoparquet gs://playground-real-estate/
```


After generating the tiles, you can upload/rename them to google cloud storage. This can also be done with gcloud i imagine.
```bash

tools\pmtiles.exe upload 1-generate-synth-data\be_realestate_pm.pmtiles be_realestate_today.pmtiles --bucket=gs://playground-real-estate
```


To access, you can add a json that allows for CORS from the DNS you will be using.
Check current version:
```bash
gcloud storage buckets describe gs://playground-real-estate --format="default(cors_config)"
```
Upload new file:
```bash
gcloud storage buckets update gs://playground-real-estate --cors-file=2-generate-tile-server/cors_testing.json
```
