import os
import requests
import pandas as pd


def show_error(code, url):
    print("Error", code, "for URL:", url)

def gkg_download(url, data_dir):
    os.makedirs(data_dir, exist_ok=True)
    pieces = url.split("/")
    path = os.path.join(data_dir, pieces[-1])
    r = requests.get(url)
    if r.status_code == 200:
        with open(path, "wb") as f:
            f.write(r.content)
        if os.path.getsize(path) != len(r.content):
            print("Size mismatch for", path, "expected", len(r.content), "got", os.path.getsize(path))
    else:
        show_error(r.status_code, url)

def gkg_url(date):
    return "http://data.gdeltproject.org/gdeltv2/" + date.strftime("%Y%m%d%H%M%S") + ".gkg.csv.zip"

def extract_title(text):
    if pd.isna(text) or "<PAGE_TITLE>" not in text:
        return None
    else:
        after = text.split("<PAGE_TITLE>")[1]
        title = after.split("</PAGE_TITLE>")[0]
        return title

def company_pattern(names):
    pattern = r"\b(?:" + "|".join(names) + r")\b"
    return pattern

COMPANIES = {
    "LVMH": ["lvmh", "moet hennessy", "moët hennessy"],
    "TotalEnergies": ["totalenergies", "total energies"],
    "Airbus": ["airbus"],
    "Kering": ["kering"],
    "Schneider Electric": ["schneider electric"],
    "Capgemini": ["capgemini"],
    "Danone": ["danone"],
    "Pernod Ricard": ["pernod ricard"],
    "Stellantis": ["stellantis"],
    "BNP Paribas": ["bnp paribas", "bnp"],
    "Société Générale": ["societe generale", "société générale", "socgen"],
    "Safran": ["safran"],
    "Sanofi": ["sanofi"],
    "Air Liquide": ["air liquide"],
}

