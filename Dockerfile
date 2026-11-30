# Idon-Lafia backend + dashboard. Build from the repo root:
#   docker compose up -d --build
FROM python:3.11-slim

# LightGBM needs OpenMP at runtime.
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY phc_triage/backend/requirements.txt /tmp/requirements.txt
# The saved model (models/bundle.joblib) was trained with these versions;
# other scikit-learn / LightGBM versions may fail to load it.
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
    && pip install --no-cache-dir scikit-learn==1.8.0 lightgbm==4.7.0 pandas==3.0.1 \
       numpy==2.4.2 scipy==1.17.1 shap==0.51.0 joblib==1.5.3

# The backend reads ml/, data/baseline/, models/ and dashboard/ next to it,
# and .env two levels up (/app/.env, mounted by docker-compose.yml).
COPY phc_triage /app/phc_triage

WORKDIR /app/phc_triage/backend
EXPOSE 5005
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5005"]
