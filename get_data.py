import hashlib
import os
import shutil
import urllib.request
import zipfile

# Always put data in <repo root>/data, no matter where this is run from,
# so notebooks in lectures/<name>/ can read it at ../../data/
ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, 'data')

# Primary source: Zenodo (https://zenodo.org/records/18235955)
ZENODO_URL = 'https://zenodo.org/records/18235955/files/data.zip?download=1'
ZENODO_MD5 = 'b6c3f85c884aa43bf2f071d2a5e5cbd9'

# Fallback: individual files on GitHub (a subset of the Zenodo data)
GITHUB_URL = 'https://raw.githubusercontent.com/ds4e/undergrad_ml/main/src/'
GITHUB_FILES = [
    'CardiacPatientData.csv',
    'airbnb_hw.csv',
    'diabetes-dataset.csv',
    'golub.csv',
    'heart_failure_clinical_records_dataset.csv',
    'pierce_county_house_sales.csv',
    'pretrial_data.csv',
    'divorce/about.txt',
    'divorce/divorce_data.csv',
    'divorce/questions.txt',
    'divorce/reference.tsv',
]

DONE_MARKER = os.path.join(DATA_DIR, '.zenodo_complete')


def _download(url, dest):
    """Download url to dest via a .part file, so a failure never leaves a partial file."""
    # Some servers reject urllib's default User-Agent, so send a normal one.
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (get_data.py)'})
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + '.part'
    with urllib.request.urlopen(req, timeout=60) as resp, open(tmp, 'wb') as out:
        shutil.copyfileobj(resp, out)
    os.replace(tmp, dest)


def _md5(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def _from_zenodo(force):
    zip_path = os.path.join(ROOT, 'data.zip')

    if force or not os.path.exists(zip_path) or _md5(zip_path) != ZENODO_MD5:
        print("Downloading course data from Zenodo...")
        _download(ZENODO_URL, zip_path)
        if _md5(zip_path) != ZENODO_MD5:
            os.remove(zip_path)
            raise RuntimeError("Downloaded data.zip failed its checksum")
        print("Download complete")

    print("Extracting data files...")
    with zipfile.ZipFile(zip_path, 'r') as zf:
        zf.extractall(DATA_DIR)
    open(DONE_MARKER, 'w').close()
    print("Data extracted")


def _from_github(force):
    for name in GITHUB_FILES:
        dest = os.path.join(DATA_DIR, *name.split('/'))
        if os.path.exists(dest) and not force:
            continue
        print(f"Downloading {name}...")
        _download(GITHUB_URL + name, dest)


def download_data(force=False):
    """Download course data into <repo root>/data.

    Tries Zenodo first (the full dataset). If that fails, falls back to the
    files hosted on GitHub, which are a subset, and says so.
    """
    if os.path.exists(DONE_MARKER) and not force:
        return DATA_DIR

    try:
        _from_zenodo(force)
    except Exception as e:
        print(f"Zenodo download failed ({type(e).__name__}: {e})")
        print("Falling back to GitHub (some datasets may be missing)...")
        _from_github(force)

    return DATA_DIR


if __name__ == "__main__":
    download_data()
