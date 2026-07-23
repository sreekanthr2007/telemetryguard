# TelemetryGuard 🛡️
## AI-Driven Telemetry Correlation Agent for Banking Threat Detection

TelemetryGuard is a unified AI agent that ingests telemetry from multiple banking data streams (login/session logs, transaction logs, approval/access logs, onboarding/KYC data, and API gateway logs) and correlates signals across these streams to detect, score, and respond to threats in real time.

Prepared for **FinSpark'26 — Bank of Maharashtra National Cybersecurity Hackathon** (Problem Statement 2).

---

## 🏗️ Repository Architecture & Work Division

```
telemetryguard/
├── backend/
│   ├── app/
│   │   ├── schemas/              <-- Common 5-stream Event Envelope & Alert Schemas
│   │   ├── core/                 <-- [Person 1: H] FastAPI Ingestion & Composite Aggregator Engine
│   │   ├── store/                <-- [Person 1: H] Rolling Per-Entity Profile Baseline Store
│   │   ├── detectors/
│   │   │   ├── base_detector.py  <-- Base Detector Abstract Interface & Dynamic Registry
│   │   │   ├── session_auth/     <-- [Person 2: SK] ATO, Credential Stuffing, CNP Detectors
│   │   │   └── graph_compliance/ <-- [Person 3: SA] Mule Graph, Insider, Synthetic ID, API Abuse
│   │   ├── explanation/          <-- [H / D] LLM Narrative Explanation Generator (Claude API)
│   │   └── simulator/            <-- [Person 4: D] Synthetic Entity & 7 Scenario Trigger Engine
│   ├── tests/                    <-- Unit Tests per detector module
│   └── main.py                   <-- FastAPI Application Bootstrap
└── frontend/                     <-- [Person 4: D] React + Vite Enterprise SOC Dashboard
    ├── src/
    │   ├── views/                <-- Sentinel-Style SOC Alert Queue, Entity Investigation, Graph View, etc.
    │   └── components/           <-- Slide-in Drawer, 1-Click Scenario Trigger Bar, Push Modal
```

---

## 👥 4-Member Team Assignments

| Team Member | Git Branch | Module Ownership | Key Responsibilities |
| :--- | :--- | :--- | :--- |
| **H** | `feature/h-backend-core` | `backend/app/core/` | Ingestion API, Feature Store, Aggregator (+15 Correlation Bonus), WebSockets |
| **SK** | `feature/sk-session-detectors` | `backend/app/detectors/session_auth/` | ATO Detector, Credential Stuffing Detector, CNP Fraud Detector |
| **SA** | `feature/sa-graph-detectors` | `backend/app/detectors/graph_compliance/` | Mule Account Graph, Insider Threat, Synthetic Identity, API Abuse |
| **D** | `feature/d-frontend-simulator` | `frontend/`, `backend/app/simulator/` | Data Generator, 7 Scenario Triggers, React SOC Queue, Graph Viz |

---

## 🚀 Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

---

## 📜 License
MIT License - Created for FinSpark'26 Hackathon.
