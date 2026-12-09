# Carnet Pulse

Carnet Pulse is the dashboard of the Carnet product team, built in the lectures of M08 D03 (Web Dashboard Design). Carnet is a fictional note-taking app made in Paris; its data is generated for this course.

The app has two pages:

- **Overview** (`overview.py`): new users per month and per country, upgrade rates by device and by channel, with filters in the sidebar. It reads `data/carnet_users.csv`.
- **Upgrade predictor** (`predictor.py`): a form that sends a user profile to the Carnet API (`POST /predict-upgrade`) and shows the probability that this user moves to Premium within 60 days. The predictions of the session stay in a table.

`app.py` only sets the page configuration and the navigation between the two pages.

## Files

```text
carnet-pulse/
├── .streamlit/config.toml   # theme: Carnet navy for the widgets, cream sidebar
├── app.py                   # page config and navigation (st.navigation)
├── overview.py              # the dashboard
├── predictor.py             # the form that calls the Carnet API
├── data/carnet_users.csv    # 28,341 users, January 2025 to October 2026
└── requirements.txt
```

## Run it on your computer

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

The predictor page needs the Carnet API. Start it in a second terminal, from its own folder:

```bash
uvicorn main:app --reload
```

## Settings

| Environment variable | Default                 | Role                     |
| -------------------- | ----------------------- | ------------------------ |
| `CARNET_API_URL`     | `http://localhost:8000` | Address of the Carnet API |

Example, with the API somewhere else:

```bash
CARNET_API_URL=https://carnet-api.example.com streamlit run app.py
```

In production, run the app with:

```bash
streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

On a Linux server without a screen, Streamlit runs headless by default: it opens no browser and asks no question.

Tested on 2026-11-30 with Python 3.13 and the versions of `requirements.txt` (streamlit 1.67.0, pandas 3.1.1, plotly 7.2.0, httpx 0.29.0).
