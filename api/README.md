# Carnet API

The reference API of the lectures of M08 D02 "Build APIs with FastAPI". Carnet is a fictional note-taking app made in Paris; its data is generated for this course.

The API serves the sign-ups of Carnet by country, the users, and the upgrade model of the data team. Carnet Pulse, the dashboard of the team, calls it.

## Files

| File | What it holds |
| --- | --- |
| `main.py` | The FastAPI app: six endpoints, validation, documentation, the model loaded with `lifespan` |
| `data/carnet_users.csv` | 28,341 users who signed up between 2025-01-01 and 2026-10-31 |
| `model/train_model.py` | Trains the upgrade model and saves it |
| `model/carnet_upgrade_model.joblib` | The trained scikit-learn pipeline |
| `call_api.py` | Calls the prediction endpoint for three users with `httpx` |
| `requirements.txt` | The pinned libraries |

## Setup

Run every command from this folder (`carnet-api`), with Python 3.13:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The model file is already in `model/`. To train it again (same data, same split, same model):

```bash
python model/train_model.py
```

## Run

```bash
uvicorn main:app --reload
```

Then open http://localhost:8000/docs. In a container, Uvicorn must listen on every address, without `--reload`: `uvicorn main:app --host 0.0.0.0 --port 8000`.

## Endpoints

| Method and path | Answer |
| --- | --- |
| `GET /` | `{"message": "Welcome to the Carnet API. Read the documentation at /docs"}` |
| `GET /countries` | Every country, the largest first: `{"country": "DE", "signups": 4816, "upgrade_rate": 0.117}` |
| `GET /countries/{country}` | One country; `404` for an unknown code |
| `GET /users?country=DE&device=iOS&limit=10` | The first users, with optional filters; `limit` from 1 to 100 (default 10) |
| `GET /users/{user_id}` | One user; `404` for an unknown id |
| `POST /predict-upgrade` | The probability that a new user moves to Premium within 60 days |

Example:

```bash
curl -X POST http://localhost:8000/predict-upgrade \
  -H "Content-Type: application/json" \
  -d '{"device": "iOS", "channel": "Word of mouth", "active_days_30d": 12, "notes_30d": 20, "shared_notes_30d": 2}'
```

Answer: `{"upgrade_probability":0.058}`

A wrong body (for example `"device": "Windows Phone"` or `"active_days_30d": 45`) gets a `422` with the list of errors.

## Notes

- The joblib file depends on the version of scikit-learn: keep `scikit-learn==1.9.1`, or train the model again after an upgrade.
- Never load a joblib or pickle file that you did not create: loading it can run any code.
- The data and the model load once, when the server starts. Restart the server after you replace the CSV or the model.
