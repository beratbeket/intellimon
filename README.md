<div align="center">

<a href="https://beratbeket-intellimon.hf.space">
  <img src="https://img.shields.io/badge/IntelliMon-Intelligent%20Monitor-6366f1?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMnM0LjQ4IDEwIDEwIDEwIDEwLTQuNDggMTAtMTBTMTcuNTIgMiAxMiAyem0tMSAxNHYtNEg3bDUtOHY0aDRsLTUgOHoiLz48L3N2Zz4=" alt="IntelliMon"/>
</a>

<h1>🖥️ IntelliMon</h1>

<h3><em>Intelligent System Monitor with Predictive Analytics & AI Reporting</em></h3>

<a href="https://beratbeket-intellimon.hf.space">
  <img src="https://img.shields.io/badge/🚀%20Canlı%20Demo-beratbeket--intellimon.hf.space-22c55e?style=for-the-badge" alt="Live Demo"/>
</a>

</div>

<div align="center">
<h1>🤝 Owners</h1>

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/beratbeket">
        <b>beratbeket</b>
      </a>
      <br/>
      <sub>· Linear Regression · LLM Integration · Main</sub>
    </td>
    <td align="center">
      <a href="https://github.com/semrapasa">
        <b>semrapasa</b>
      </a>
      <br/>
      <sub>·  Main · System Monitor  · LLM Integration</sub>
    </td>
  </tr>
</table>
</div>
---
<br/>


[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-4285F4?style=flat-square&logo=google&logoColor=white)](https://deepmind.google/gemini)
[![Gradio](https://img.shields.io/badge/Gradio-UI-FF7C00?style=flat-square&logo=gradio&logoColor=white)](https://gradio.app)
[![HuggingFace](https://img.shields.io/badge/🤗%20Spaces-Live%20Demo-FFD21E?style=flat-square)](https://huggingface.co/spaces)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)](LICENSE)

<br/>

**IntelliMon** is an AIOps-grade system monitoring tool that combines real-time hardware telemetry,
machine learning–based prediction, and large language model reporting into a single live dashboard with natural language.

[🚀 Live Demo](#) · [📖 Documentation](#how-it-works) · [🐛 Report Bug](../../issues)

---

</div>

## ✨ Features

| Feature | Description |
|---|---|
| 📡 **Real-time Telemetry** | CPU & RAM sampled every second via `psutil`, visualized with live ASCII bar charts |
| 🔮 **Predictive Analytics** | `LinearRegression` trained on a sliding 60-sample window, forecasting CPU load **10 seconds ahead** |
| 🚨 **Anomaly Detection** | Flags and counts anomalies exceeding the **80% threshold** on either CPU or RAM |
| 🧾 **Session Logging** | Tracks total log entries and anomaly count across the full monitoring session |
| 🤖 **AI Health Report** | On session end, **Gemini 2.5 Flash** generates a natural-language, action-oriented system health report with metrics from system monitor |
| 📊 **Daily Summary** | Automatically prints session-level log and anomaly counts upon shutdown |

---

## 🏗️ How It Works

```
┌─────────────────────────────────────────────────────────┐
│                    IntelliMon Pipeline                  │
│                                                         │
│  psutil (1s)                                            │
│  ──────────► [ Sliding Window : 60 samples ]            │
│                        │                                │
│               ┌─────────┴──────────┐                    │
│               ▼                    ▼                    │
│        Anomaly Check         LinearRegression           │
│        (CPU/RAM > 80%)       fit → predict +10s         │
│               │                    │                    │
│               └─────────┬──────────┘                    │
│                         ▼                               │
│                  Gradio UI (2s refresh)                 │
│                         │                               │
│              [ on STOP ] │                              │
│                         ▼                               │
│               Gemini 2.5 Flash API                      │
│               → Markdown Health Report                  │
└─────────────────────────────────────────────────────────┘
```

### Prediction Logic

```python
# Sliding window — last 60 data points only
if len(cpu_list) > liste_limiti:
    cpu_list.pop(0)

# Linear Regression on temporal index
X = pd.DataFrame(range(len(cpu_listesi)))
model = LinearRegression().fit(X, cpu_listesi)

# Forecast 10 steps ahead
tahmin = model.predict([[len(cpu_listesi) + 10]])[0]
tahmin = max(0, min(100, tahmin))   # clamp to valid range to avoid nonsense percentages

# Trend arrow
egim = model.coef_[0]
ok = "📈" if egim > 0 else "📉" if egim < 0 else "---"
```

> **Design Note:** RAM regression was intentionally disabled. RAM usage on the test machine
> exhibited step-wise growth patterns incompatible with linear assumptions, causing the slope
> to diverge. CPU showed consistent linear behaviour under typical loads.

### AI Report Prompt Architecture

The Gemini prompt is structured as a **role-injected, format-constrained** request:

```
Role    → "AIOps expert"
Context → Live metrics (avg/max CPU, avg/max RAM, log count, anomaly count)
Output  → Markdown report with 3 fixed sections:
          1. General Health Status (one-line verdict)
          2. Findings & Anomaly Analysis
          3. Action Recommendations
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Monitoring** | `psutil` | Hardware telemetry (CPU, RAM) |
| **ML** | `scikit-learn` · `pandas` · `numpy` | Linear regression, data wrangling |
| **AI** | `google-genai` Gemini 2.5 Flash | Natural language health report |
| **UI** | `Gradio Blocks` | Live dashboard, timers, controls |
| **Deploy** | Hugging Face Spaces | Cloud hosting |

---

## 🚀 Getting Started

### Prerequisites

```bash
python >= 3.10
```

### Installation

```bash
git clone https://github.com/<your-username>/intellimon.git
cd intellimon
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

> 🔒 The API key is injected via `os.environ` and never hardcoded.
> On Hugging Face Spaces, set it under **Settings → Secrets**.

### Run

```bash
python app.py
```

Navigate to `http://localhost:7860` to open the dashboard.

---

## 📸 Dashboard Overview

```
┌──────────────────────────────────────────────────────────┐
│  🖥️  AIOps Proaktif Sistem İzleme & AI Raporlama         │
│  ● Sistem Durumu: Otomatik Başlatıldı (Çalışıyor...)     │
│  [▶️ İzlemeyi Başlat]  [⏸️ İzlemeyi Durdur]               │
├────────────────────────────┬─────────────────────────────┤
│  Anlık Donanım Durumu      │  Doğrusal Regresyon Tahmini │
│  CPU: %34 ██████████----   │  10s sonrası: %38.2 📈      │
│  RAM: %61 ██████████████-- │                             │
├────────────────────────────┴─────────────────────────────┤
│  Sistem Durdurma Özeti                                   │
│  Toplam Log: 312 | Anomali: 7                            │
├──────────────────────────────────────────────────────────┤
│  📊 AI Sistem Sağlık Raporu                              │
│  **Genel Durum:** Stabil                                 │
│  **Bulgular:** CPU anlık fırlamalar gösterdi...          │
│  **Aksiyon:** Thread havuzunu inceleyin...               │
└──────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
intellimon/
├── main.py              # Main application — Gradio UI & timer logic
├── system_monitor.py   # psutil telemetry, anomaly detection, session logging
├── forecast.py        # LinearRegression wrapper, trend calculation
├── ai_report.py      # Gemini API integration, prompt engineering
├── requirements.txt
└── README.md
```

---


## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

<div align="center">

*Built with curiosity and too much coffee* ☕

⭐ Star this repo if you found it useful!

</div>
