# Idon-Lafia

**10Alytics Global Hackathon 2026**

## Overview

Idon-Lafia is a PHC (Primary Health Centre) triage and monitoring system designed to help healthcare administrators identify and prioritize facilities that need attention.

## Features

- **Risk-based Triage**: ML-powered prioritization of PHC facilities
- **Real-time Dashboard**: Interactive visualization of facility status
- **WhatsApp Integration**: Automated notifications to field officers
- **Reporting Analytics**: Track facility performance and identify trends
- **Multi-level Views**: State overview, LGA officer lists, and facility details

## Tech Stack

### Backend
- Python + FastAPI
- scikit-learn, LightGBM for ML models
- Pandas for data processing
- Cloudflare Tunnel for secure exposure

### Frontend
- HTML, CSS, JavaScript (vanilla)
- Chart.js for visualizations
- Firebase Hosting

## Getting Started

### Backend Setup

```bash
cd phc_triage/backend
pip install -r requirements.txt
python main.py
```

Backend runs on port 5005 by default.

### Frontend Deployment

```bash
firebase deploy --only hosting
```

Deployed at: https://idon-lafiya.web.app

## Project Structure

```
├── phc_triage/
│   ├── backend/          # FastAPI backend
│   │   ├── main.py       # API routes
│   │   ├── scoring.py    # ML scoring logic
│   │   ├── train.py      # Model training
│   │   └── data/         # Data and models
│   └── dashboard/        # Frontend
│       ├── index.html    # Officer list view
│       ├── state.html    # State overview
│       ├── facility.html # Facility details
│       └── static/       # CSS and JS
├── firebase.json         # Firebase config
└── .firebaserc          # Firebase project
```

## Development

### Running Locally

1. Start backend:
   ```bash
   cd phc_triage/backend
   python main.py
   ```

2. Create Cloudflare tunnel:
   ```bash
   cloudflared tunnel --url http://localhost:5005
   ```

3. Update `phc_triage/dashboard/static/js/config.js` with tunnel URL

4. Deploy frontend:
   ```bash
   firebase deploy --only hosting
   ```

## Hackathon Context

Built for **10Alytics Global Hackathon 2026**

### Problem Statement
Healthcare administrators struggle to prioritize which PHC facilities to visit when resources are limited.

### Solution
Idon-Lafia uses machine learning to analyze facility reporting patterns, service volumes, and infrastructure data to predict which facilities are most likely experiencing problems, enabling data-driven field visit prioritization.

## License

Built for 10Alytics Global Hackathon 2026
