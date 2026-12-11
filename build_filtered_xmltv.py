import gzip
import json
import urllib.request
import xml.etree.ElementTree as ET

SOURCE_URL = "https://xmltvfr.fr/xmltv/xmltv_fr.xml.gz"
OUTPUT_GZ = "filtered_tv_guide.xml.gz"
OUTPUT_JSON = "programmes.json"

ALLOWED_CHANNELS = {
    # Généralistes & TNT
    "tf1",
    "france 2", "france2", "f2",
    "france 3", "france3", "f3",
    "france 4", "france4", "f4",
    "france 5", "france5", "f5",
    "m6",
    "arte", "arte français", "arte francais",
    "lcp", "public sénat", "public senat", "lcp - public sénat", "lcp - public senat",
    "w9",
    "tmc",
    "tfx",
    "bfmtv", "bfm tv",
    "cnews", "c news",
    "lci",
    "franceinfo", "france info", "franceinfo:",
    "cstar", "c star",
    "t18",
    "novo19", "novo 19",
    "tf1 séries films", "tf1 series films",
    "6ter", "6 ter",
    "rmc story",
    "rmc découverte", "rmc decouverte",
    "rmc life",
    "paris première", "paris premiere",
    "comédie+", "comedie+",
    "comedy central",
    "ab1",
    "rtl9", "rtl 9",
    "téva", "teva",
    "tv breizh",
    "tv5 monde", "tv5monde",
    "bfm business",
    "bfm grands reportages",
    "euronews", "euronews français", "euronews francais",
    "france 24", "france24", "france 24 français", "france 24 francais",
    "la chaîne météo", "la chaine meteo",
    "animaux",
    "chasse & pêche", "chasse & peche", "chasse et peche",
    "crime district",
    "discovery channel", "discovery",
    "histoire tv", "histoire",
    "id", "investigation discovery",
    "kto",

    # Cinéma
    "canal+", "canal plus",
    "canal+ box office", "canal box office",
    "canal+ cinéma(s)", "canal+ cinema(s)", "canal+ cinéma", "canal+ cinema", "canal+ cinemas",
    "canal+ docs", "canal docs",
    "canal+ grand écran", "canal+ grand ecran",
    "ciné+ classic", "cine+ classic",
    "ciné+ émotion", "cine+ emotion",
    "ciné+ family", "cine+ family",
    "ciné+ festival", "cine+ festival",
    "ciné+ frisson", "cine+ frisson",
    "13e rue", "13eme rue",
    "action",

    # Sport
    "la chaîne l'équipe", "la chaine l'equipe", "la chaîne l'equipe", "la chaine l'équipe",
    "l'équipe", "l'equipe", "la chaine l equipe", "la chaîne l equipe",
    "canal+ sport", "canal sport",
    "canal+ sport 360", "canal sport 360",
    "canal+ foot", "canal foot",
    "canal+ premier league", "canal premier league",
    "bein sports 1", "beinsports 1", "bein 1",
    "bein sports 2", "beinsports 2", "bein 2",
    "bein sports 3", "beinsports 3", "bein 3",
    "eurosport 1", "eurosport1",
    "eurosport 2", "eurosport2",
    "golf+", "golf plus",
    "infosport+", "infosport plus",
    "equidia",
    "automoto la chaîne", "automoto la chaine", "automoto",
    "ligue 1+", "ligue 1+ 2", "ligue 1+ 3", "ligue 1+ 4", "ligue 1+ 5",
    "ligue 1+ 6", "ligue 1+ 7", "ligue 1+ 8", "ligue 1+ 9", "ligue 1+ 10",
    "canal+ live 1", "canal+ live 2", "canal+ live 3", "canal+ live 4", "canal+ live 5",
    "canal+ live 6", "canal+ live 7", "canal+ live 8", "canal+ live 9", "canal+ live 10",
    "canal+ live 11", "canal+ live 12", "canal+ live 13", "canal+ live 14", "canal+ live 15",
    "canal+ live 16", "canal+ live 17", "canal+ live 18", "canal+ live 19",
    "rmc sport 1", "rmc sport live 2", "rmc sport live 3",

    # Jeunesse
    "gulli",
    "canal+ kids", "canal kids",
    "boomerang",
    "canal j", "canalj",
    "cartoon network",
    "cartoonito",
    "disney channel", "disney",
    "dreamworks tv", "dreamworks",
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


def main() -> None:
    req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "TvGuideAutomation/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()

    xml_bytes = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    root = ET.fromstring(xml_bytes)

    keep_ids: set[str] = set()
    channels_out: list[dict] = []

    for ch_elem in root.findall("channel"):
        ch_id = (ch_elem.attrib.get("id") or "").strip()
        disp_names = [(d.text or "").strip() for d in ch_elem.findall("display-name")]
        if ch_id and matches_channel(ch_id, disp_names):
            keep_ids.add(ch_id)
            channels_out.append({
                "id": ch_id,
                "name": disp_names[0] if disp_names else ch_id,
                "aliases": disp_names,
            })

    programmes_out: dict[str, list[dict]] = {cid: [] for cid in keep_ids}
    for prog_elem in list(root.findall("programme")):
        ch_ref = (prog_elem.attrib.get("channel") or "").strip()
        if ch_ref not in keep_ids:
            root.remove(prog_elem)
            continue

        title_text = ((prog_elem.find("title") or {}).text or "").strip() if prog_elem.find("title") is not None else "Programme"
        cat_text = ((prog_elem.find("category") or {}).text or "").strip() if prog_elem.find("category") is not None else ""
        desc_text = ((prog_elem.find("desc") or {}).text or "").strip() if prog_elem.find("desc") is not None else ""

        programmes_out[ch_ref].append({
            "start": prog_elem.attrib.get("start", ""),
            "stop": prog_elem.attrib.get("stop", ""),
            "title": title_text,
            "category": cat_text,
            "desc": desc_text,
        })

    filtered_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    with gzip.open(OUTPUT_GZ, "wb", compresslevel=9) as f_gz:
        f_gz.write(filtered_xml)

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f_json:
        json.dump(
            {
                "channels": channels_out,
                "programmes": programmes_out,
            },
            f_json,
            ensure_ascii=False,
        )


if __name__ == "__main__":
    main()
