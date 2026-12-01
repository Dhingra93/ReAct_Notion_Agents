import os
from datetime import datetime

import requests
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv(override=True)

BASE_URL = "https://api.notion.com/v1"


def notion_post(path: str, payload: dict) -> dict:
    headers = {
        "Authorization": f"Bearer {os.getenv('NOTION_API_KEY')}",
        "Notion-Version": "2022-06-28",
    }
    try:
        r = requests.post(f"{BASE_URL}/{path}", headers=headers, json=payload, timeout=15)
    except requests.RequestException as e:
        return {"error": str(e)}
    if not r.ok:
        return {"error": r.status_code, "details": r.text}
    return r.json()


@tool
def get_calendar_events(date: str) -> dict:
    """Get calendar events for one date. date must be YYYY-MM-DD."""
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return {"error": f"Invalid date '{date}'. Use YYYY-MM-DD."}

    data = notion_post(
        f"databases/{os.getenv('NOTION_CALENDAR_DB_ID')}/query",
        {"filter": {"property": "Date", "date": {"equals": date}}},
    )
    if "error" in data:
        return data

    events = []
    for page in data.get("results", []):
        props = page.get("properties", {})
        title = props.get("Event", {}).get("title", [])
        start = (props.get("Date", {}).get("date") or {}).get("start", "")
        events.append({
            "event": "".join(t.get("plain_text", "") for t in title) or "Untitled event",
            "time": start[11:16] or "All Day",
        })

    return {"date": date, "events": events}


@tool
def add_calendar_event(date: str, event: str, time: str = "") -> dict:
    """Add a calendar event. date: YYYY-MM-DD. event: description.
    time: 24-hour HH:MM in India time, or empty for an all-day event."""
    try:
        datetime.strptime(date, "%Y-%m-%d")
        if time:
            time = datetime.strptime(time, "%H:%M").strftime("%H:%M")
    except ValueError:
        return {"error": "Use date YYYY-MM-DD and time HH:MM (24-hour)."}

    start = f"{date}T{time}:00+05:30" if time else date

    data = notion_post("pages", {
        "parent": {"database_id": os.getenv("NOTION_CALENDAR_DB_ID")},
        "properties": {
            "Event": {"title": [{"text": {"content": event}}]},
            "Date": {"date": {"start": start}},
        },
    })
    if "error" in data:
        return data
    return {"added": event, "date": date, "time": time or "All Day"}