# 🏆 FIFA World Cup 2026 - Smart Stadium Operational Intelligence Platform

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Live%20Operational-brightgreen.svg)]()

> Multi-agent AI platform designed for FIFA World Cup 2026 venue operations. Features a 15-minute predictive bottleneck intervention engine, multi-lingual spectator guidance, regional transport coordination, and a peak 60,000-person egress simulation command center.

---

## 🏛️ System Architecture

```mermaid
graph TD
    SubIoT[Stadium IoT Sensors & Transit APIs] --> Ingestion[Data Ingestion Pipeline]
    Ingestion --> Orchestrator[Primary Orchestrator Agent]
    
    Orchestrator <--> CrowdAgent[Crowd Flow Analytics Sub-Agent]
    Orchestrator <--> FanAgent[Fan Experience & Multilingual Sub-Agent]
    Orchestrator <--> TransportAgent[Sustainable Mobility Sub-Agent]
    
    CrowdAgent --> BottleneckPredictor[15-min Predictive Bottleneck Engine]
    FanAgent --> MultilingualDispatch[Dynamic Fan Guidance & Multilingual Alerting]
    TransportAgent --> TransitOptimizer[Transit API & Bus Egress Dispatch]
    
    Orchestrator --> DashboardUI[Real-time Operational Command Center UI]
```

### Agent Roles & Responsibilities

1. **Primary Orchestrator Agent (`agents/orchestrator.py`)**:
   - Manages inter-agent communications and message buses.
   - Synthesizes cross-agent strategies and measures system execution latencies.
   - Calculates real-time **Security Risk Index** (0.00 to 1.00).

2. **Crowd Flow Analytics Sub-Agent (`agents/crowd_flow.py`)**:
   - Ingests turnstile rates, optical density (%), and velocity metrics across stadium exit gates (Gates A-F).
   - Runs a **15-minute forward projection algorithm** to flag choke points before crowd crush occurs.

3. **Fan Experience & Multilingual Support Sub-Agent (`agents/fan_experience.py`)**:
   - Generates dynamic localized venue announcements in 5 official languages (**English, Spanish, French, Arabic, Portuguese**).
   - Tracks spectator sentiment index and dispatches digital floor lighting arrows.

4. **Sustainable Mobility & Transport Coordination Sub-Agent (`agents/transport_coordination.py`)**:
   - Integrates regional transit APIs (Metro Line, Shuttle Bus, Rideshare, Parking Garage).
   - Dynamically requests express metro headway adjustments (down to 2.5 min intervals) and dispatches zero-emission shuttle fleets.

---

## 📂 Repository Layout

```
fifa2026_stadium_intelligence/
├── agents/
│   ├── __init__.py
│   ├── orchestrator.py             # Primary Command Center Orchestrator
│   ├── crowd_flow.py               # Crowd Flow & 15-min Bottleneck Analytics
│   ├── fan_experience.py           # Fan Experience & Multilingual Broadcasts
│   └── transport_coordination.py   # Sustainable Transit & Fleet Dispatch
├── simulation/
│   ├── __init__.py
│   └── exit_event.py               # 60,000-Person Stadium Egress Simulator
├── public/
│   ├── index.html                  # Command Center UI HTML Schema
│   ├── styles.css                  # Modern Glassmorphism Stylesheet
│   └── app.js                      # Real-time WebSocket / Polling Dashboard Logic
├── models.py                       # Dataclasses & Sub-agent Communication Schemas
├── server.py                       # HTTP REST Server & Telemetry Stream Engine
├── verify_simulation.py            # Verification & Performance Audit Script
├── requirements.txt                # Python Dependencies
├── .gitignore                      # Git Ignore Rules
└── README.md                       # Project Overview & Setup Guide
```

---

## ⚡ Quick Start

### Prerequisites
- Python 3.8 or higher installed on your machine.
- Web Browser (Chrome, Firefox, Edge, Safari).

### Running the Server & Web Dashboard

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/fifa2026_stadium_intelligence.git
   cd fifa2026_stadium_intelligence
   ```

2. **Start the Operational Command Center Server**:
   ```bash
   python server.py
   ```

3. **Open the Web Dashboard**:
   Navigate to [http://localhost:8080](http://localhost:8080) in your web browser.

4. **Run Automated Simulation Audit**:
   In a separate terminal window:
   ```bash
   python verify_simulation.py
   ```

---

## 📊 60,000-Person Exit Event Benchmark Results

| Metric | Result | Benchmark Target |
| :--- | :--- | :--- |
| **Spectators Cleared** | **30,689 / 60,000** (Peak Window) | > 25,000 |
| **Prevented Bottlenecks (15-Min Lead)** | **4 Predictive Interventions** | > 2 |
| **End-to-End Multi-Agent Latency** | **7.68 ms** | **< 50 ms** |
| **Peak Security Risk Index** | **0.320** (MODERATE / MITIGATED) | < 0.50 |
| **Fan Satisfaction Score** | **86.6%** | > 80% |

---

## 📄 License
This project is open-source under the MIT License.
"# fifa2026_stadium_intelligence" 
