import gzip
import json
import urllib.request
import xml.etree.ElementTree as ET

SOURCE_URL = "https://xmltvfr.fr/xmltv/xmltv_fr.xml.gz"
OUTPUT_GZ = "filtered_tv_guide.xml.gz"
OUTPUT_JSON = "programmes.json"

ALLOWED_CHANNELS = {
    "tf1", "france 2", "france 3", "france 4", "france 5", "m6", "arte", "w9", "tmc",
    "6ter", "rmc story", "rmc découverte", "rmc decouverte",
    "canal+", "canal+ box office", "canal+ cinéma(s)", "canal+ cinema(s)", "canal+ cinéma",
    "canal+ docs", "canal+ grand écran", "canal+ grand ecran",
    "ciné+ classic", "cine+ classic", "ciné+ émotion", "cine+ emotion",
    "ciné+ family", "cine+ family", "ciné+ festival", "cine+ festival",
    "ciné+ frisson", "cine+ frisson",
    "la chaîne l'équipe", "la chaine l'equipe", "l'équipe", "l'equipe",
    "canal+ sport", "canal+ sport 360", "canal+ foot", "canal+ premier league",
    "bein sports 1", "bein sports 2", "bein sports 3",
    "eurosport 1", "eurosport 2",
    "ligue 1+", "ligue 1+ 2", "ligue 1+ 3", "ligue 1+ 4", "ligue 1+ 5",
    "ligue 1+ 6", "ligue 1+ 7", "ligue 1+ 8", "ligue 1+ 9", "ligue 1+ 10",
    "canal+ live 1", "canal+ live 2", "canal+ live 3", "canal+ live 4", "canal+ live 5",
    "canal+ live 6", "canal+ live 7", "canal+ live 8", "canal+ live 9", "canal+ live 10",
    "canal+ live 11", "canal+ live 12", "canal+ live 13", "canal+ live 14", "canal+ live 15",
    "canal+ live 16", "canal+ live 17", "canal+ live 18", "canal+ live 19",
    "rmc sport 1", "rmc sport live 2", "rmc sport live 3"
}


def matches_channel(ch_id: str, display_names: list[str]) -> bool:
    candidates = [ch_id.strip().lower()] + [d.strip().lower() for d in display_names if d]
    for c in candidates:
        if c in ALLOWED_CHANNELS:
            return True
        for allowed in ALLOWED_CHANNELS:
            if c.startswith(allowed + " ") or c.startswith(allowed + "."):
                return True
    return False


req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "TvGuideAutomation/1.0"})
with urllib.request.urlopen(req, timeout=30) as resp:
    raw = resp.read()

xml_bytes = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
root = ET.fromstring(xml_bytes)

kept_ids = set()
channels_map = {}
new_root = ET.Element("tv")
for attr_k, attr_v in root.attrib.items():
    new_root.set(attr_k, attr_v)

for ch in root.findall("channel"):
    cid = ch.get("id", "")
    names = [dn.text.strip() for dn in ch.findall("display-name") if dn.text and dn.text.strip()]
    if matches_channel(cid, names):
        kept_ids.add(cid)
        channels_map[cid] = names[0] if names else cid
        new_root.append(ch)

programmes_list = []
for prog in root.findall("programme"):
    ch_id = prog.get("channel", "")
    if ch_id in kept_ids:
        new_root.append(prog)
        title = (prog.findtext("title") or "").strip()
        desc = (prog.findtext("desc") or "").strip()
        category = (prog.findtext("category") or "").strip()
        programmes_list.append({
            "channel_id": ch_id,
            "channel": channels_map.get(ch_id, ch_id),
            "start": prog.get("start", ""),
            "stop": prog.get("stop", ""),
            "title": title,
            "category": category,
            "desc": desc
        })

out_xml = ET.tostring(new_root, encoding="utf-8", xml_declaration=True)
with gzip.open(OUTPUT_GZ, "wb") as f_out:
    f_out.write(out_xml)

payload = {
    "channels": [
        {"id": cid, "name": channels_map[cid]}
        for cid in sorted(kept_ids, key=lambda k: channels_map[k].lower())
    ],
    "programmes": programmes_list
}

with open(OUTPUT_JSON, "w", encoding="utf-8") as f_json:
    json.dump(payload, f_json, ensure_ascii=False, separators=(",", ":"))

print(f"OK : {len(kept_ids)} chaînes et {len(programmes_list)} programmes -> {OUTPUT_GZ} + {OUTPUT_JSON}")
