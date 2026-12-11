import json
import re
from datetime import datetime, timedelta, timezone
from urllib.parse import urljoin
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

LOCAL_TZ = ZoneInfo("Europe/Paris")
UFC_EVENTS_URL = "https://www.ufc.com/events"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9,fr;q=0.8",
}

MONTHS_FR = {
    1: "janv.", 2: "févr.", 3: "mars", 4: "avr.", 5: "mai", 6: "juin",
    7: "juil.", 8: "août", 9: "sept.", 10: "oct.", 11: "nov.", 12: "déc.",
}

DAYS_FR = {0: "Lun.", 1: "Mar.", 2: "Mer.", 3: "Jeu.", 4: "Ven.", 5: "Sam.", 6: "Dim."}


def format_local_dt(dt_utc: datetime) -> str:
    dt_local = dt_utc.astimezone(LOCAL_TZ)
    return f"{DAYS_FR[dt_local.weekday()]} {dt_local.day} {MONTHS_FR[dt_local.month]} · {dt_local.strftime('%Hh%M')} FR"


def parse_pst_event_datetime(date_text: str, time_text: str, ref_now: datetime) -> datetime | None:
    combined = f"{date_text} {time_text}".strip()
    m = re.search(
        r"(?:(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*)\s+(\d{1,2})(?:,?\s*(\d{4}))?",
        combined,
        re.IGNORECASE,
    )
    if not m:
        return None

    month_map = {
        "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
        "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
    }
    month = month_map[m.group(1)[:3].lower()]
    day = int(m.group(2))
    year = int(m.group(3)) if m.group(3) else ref_now.year

    if not m.group(3) and month < ref_now.month - 2:
        year += 1

    tm = re.search(r"(\d{1,2})(?::(\d{2}))?\s*(AM|PM)", combined, re.IGNORECASE)
    hour = int(tm.group(1)) if tm else 18
    minute = int(tm.group(2)) if (tm and tm.group(2)) else 0
    ampm = tm.group(3).upper() if tm else "PM"

    if ampm == "PM" and hour != 12:
        hour += 12
    elif ampm == "AM" and hour == 12:
        hour = 0

    try:
        la_tz = ZoneInfo("America/Los_Angeles")
        dt_la = datetime(year, month, day, hour, minute, tzinfo=la_tz)
        return dt_la.astimezone(timezone.utc)
    except Exception:
        return datetime(year, month, day, hour, minute, tzinfo=timezone.utc) + timedelta(hours=8)


def fetch_ufc_next_event(now_utc: datetime) -> list[dict]:
    resp = requests.get(UFC_EVENTS_URL, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    event_links = []
    seen_urls = set()
    for a in soup.select('a[href*="/event/"]'):
        href = a.get("href", "").strip()
        if not href or "/event/" not in href:
            continue
        full_url = urljoin("https://www.ufc.com", href.split("#")[0])
        if full_url not in seen_urls:
            seen_urls.add(full_url)
            event_links.append(full_url)

    if not event_links:
        raise RuntimeError("Aucun lien d'événement UFC trouvé sur ufc.com/events")

    for event_url in event_links:
        ev_resp = requests.get(event_url, headers=HEADERS, timeout=25)
        if not ev_resp.ok:
            continue
        ev_soup = BeautifulSoup(ev_resp.text, "html.parser")

        title_el = ev_soup.select_one("h1, .c-hero__headline")
        event_title = title_el.get_text(" ", strip=True) if title_el else event_url.split("/")[-1]

        venue_el = ev_soup.select_one(".c-hero__venue, .field--name-venue, [class*='venue']")
        venue_text = venue_el.get_text(" ", strip=True) if venue_el else ""

        if not venue_text:
            for el in ev_soup.find_all(["div", "p", "span"]):
                txt = el.get_text(" ", strip=True)
                if 8 < len(txt) < 120 and re.search(r"(Arena|Center|APEX|Stadium|Forum|Dome)", txt, re.I):
                    venue_text = txt
                    break

        page_text = ev_soup.get_text("\n", strip=True)
        date_match = re.search(
            r"((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,?\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2}(?:,?\s*\d{4})?)",
            page_text,
            re.IGNORECASE,
        )
        time_match = re.search(r"(\d{1,2}(?::\d{2})?\s*(?:AM|PM)\s*(?:PST|PDT|EST|EDT)?)", page_text, re.IGNORECASE)

        date_str = date_match.group(1) if date_match else ""
        time_str = time_match.group(1) if time_match else "6:00 PM PST"
        start_utc = parse_pst_event_datetime(date_str, time_str, now_utc)

        if start_utc and (start_utc + timedelta(hours=6)) < now_utc:
            continue

        main_card_fights = []
        fight_rows = ev_soup.select(
            ".c-listing-fight, .fight-card__fight, [class*='fight-card'] li, [class*='fight'] .c-listing-fight__content"
        )

        for row in fight_rows:
            if row.find_parent(attrs={"class": re.compile(r"prelim", re.I)}):
                continue

            names = [
                n.get_text(" ", strip=True)
                for n in row.select(".c-listing-fight__corner-name, .e-t3, [class*='corner-name']")
            ]
            clean_names = [n for n in names if n]
            if len(clean_names) >= 2:
                bout = f"{clean_names[0]} vs. {clean_names[1]}"
            else:
                row_txt = row.get_text(" ", strip=True)
                vs_m = re.search(
                    r"([A-ZÀ-ÿ][A-Za-zÀ-ÿ'’.-]+(?:\s+[A-ZÀ-ÿ][A-Za-zÀ-ÿ'’.-]+){1,3})\s+vs\.?\s+([A-ZÀ-ÿ][A-Za-zÀ-ÿ'’.-]+(?:\s+[A-ZÀ-ÿ][A-Za-zÀ-ÿ'’.-]+){1,3})",
                    row_txt,
                )
                if not vs_m:
                    continue
                bout = f"{vs_m.group(1)} vs. {vs_m.group(2)}"

            cat_el = row.select_one(".c-listing-fight__class-text, [class*='class-text'], [class*='weight']")
            weight_class = cat_el.get_text(" ", strip=True) if cat_el else "Carte principale"

            if bout not in [f["title"] for f in main_card_fights]:
                main_card_fights.append({"title": bout, "weight": weight_class})

        when_local = format_local_dt(start_utc) if start_utc else f"{date_str} · {time_str}".strip(" ·")
        venue_clean = venue_text or "Lieu à confirmer"
        group_label = f"{event_title} · {venue_clean} ({when_local})"

        if not main_card_fights:
            return [
                {
                    "group": group_label,
                    "when": f"Carte principale · {when_local}",
                    "title": event_title,
                    "detail": f"{venue_clean} · Liste des combats en cours de publication sur UFC.com",
                }
            ]

        result = []
        for idx, fight in enumerate(main_card_fights[:6]):
            role = "Main Event" if idx == 0 else ("Co-Main Event" if idx == 1 else "Carte principale")
            result.append(
                {
                    "group": group_label,
                    "when": f"{role} · {fight['weight']}",
                    "title": fight["title"],
                    "detail": f"{venue_clean} · {when_local}",
                }
            )
        return result

    raise RuntimeError("Aucun événement UFC futur exploitable trouvé")


def parse_f1_session_dt(date_str: str, time_str: str | None) -> datetime:
    clean_time = (time_str or "14:00:00Z").strip()
    if clean_time.endswith("Z"):
        return datetime.fromisoformat(f"{date_str}T{clean_time[:-1]}+00:00")
    if re.search(r"[+-]\d{2}:?\d{2}$", clean_time):
        return datetime.fromisoformat(f"{date_str}T{clean_time}")
    return datetime.fromisoformat(f"{date_str}T{clean_time}+00:00")


def fetch_f1_next_gp(now_utc: datetime) -> list[dict]:
    years = [now_utc.year, now_utc.year + 1]
    upcoming_races = []

    for yr in years:
        url = f"https://api.jolpi.ca/ergast/f1/{yr}.json"
        resp = requests.get(url, timeout=20)
        if not resp.ok:
            continue
        races = resp.json().get("MRData", {}).get("RaceTable", {}).get("Races", [])
        for race in races:
            race_dt = parse_f1_session_dt(race["date"], race.get("time"))
            if race_dt + timedelta(hours=4) >= now_utc:
                upcoming_races.append(race)

    if not upcoming_races:
        raise RuntimeError("Aucun Grand Prix F1 à venir trouvé via Jolpica")

    gp = upcoming_races[0]
    circuit = gp.get("Circuit", {})
    loc = circuit.get("Location", {})
    circuit_name = circuit.get("circuitName", "Circuit")
    city = loc.get("locality", "")
    country = loc.get("country", "")
    place_str = ", ".join([p for p in [circuit_name, city, country] if p])
    group_label = f"Manche {gp.get('round', '?')} · {gp.get('raceName', 'Grand Prix')} ({city or circuit_name})"

    raw_sessions = [
        ("Essais Libres 1", gp.get("FirstPractice")),
        ("Essais Libres 2", gp.get("SecondPractice")),
        ("Qualifications Sprint", gp.get("SprintQualifying")),
        ("Course Sprint", gp.get("Sprint")),
        ("Essais Libres 3", gp.get("ThirdPractice")),
        ("Qualifications", gp.get("Qualifying")),
        ("Course", {"date": gp.get("date"), "time": gp.get("time")}),
    ]

    output = []
    for label, sess in raw_sessions:
        if not sess or not sess.get("date"):
            continue
        dt_utc = parse_f1_session_dt(sess["date"], sess.get("time"))
        output.append(
            {
                "group": group_label,
                "when": format_local_dt(dt_utc),
                "title": f"{label} — {gp.get('raceName', 'Grand Prix')}",
                "detail": place_str,
            }
        )

    return output


def main() -> None:
    now_utc = datetime.now(timezone.utc)
    existing = {"F1": [], "UFC": []}

    try:
        with open("sports_events.json", "r", encoding="utf-8") as f:
            loaded = json.load(f)
            if isinstance(loaded.get("F1"), list):
                existing["F1"] = loaded["F1"]
            if isinstance(loaded.get("UFC"), list):
                existing["UFC"] = loaded["UFC"]
    except FileNotFoundError:
        pass

    try:
        existing["F1"] = fetch_f1_next_gp(now_utc)
        print(f"F1 mis à jour ({len(existing['F1'])} séances)")
    except Exception as exc:
        print(f"Avertissement F1 : {exc}")

    try:
        existing["UFC"] = fetch_ufc_next_event(now_utc)
        print(f"UFC mis à jour ({len(existing['UFC'])} entrées)")
    except Exception as exc:
        print(f"Avertissement UFC : {exc}")

    payload = {
        "updatedAt": now_utc.isoformat(),
        "F1": existing["F1"],
        "UFC": existing["UFC"],
    }

    with open("sports_events.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
