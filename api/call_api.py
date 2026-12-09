import httpx

URL = "http://localhost:8000/predict-upgrade"

new_users = [
    {
        "device": "iOS",
        "channel": "Word of mouth",
        "active_days_30d": 12,
        "notes_30d": 20,
        "shared_notes_30d": 2,
    },
    {
        "device": "iOS",
        "channel": "Partner school",
        "active_days_30d": 28,
        "notes_30d": 45,
        "shared_notes_30d": 8,
    },
    {
        "device": "Web",
        "channel": "Social ads",
        "active_days_30d": 2,
        "notes_30d": 3,
        "shared_notes_30d": 0,
    },
]

for profile in new_users:
    response = httpx.post(URL, json=profile)
    response.raise_for_status()
    result = response.json()
    print(profile["device"], profile["channel"], profile["active_days_30d"], "days")
    print("  upgrade probability:", result["upgrade_probability"])
