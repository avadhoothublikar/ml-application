import requests
import datetime
from tqdm import tqdm 
import os

def download_ecfr_title(title, date=None):
    if date is None:
        date = datetime.date.today().strftime("%Y-%m-%d")

    url = f"https://www.ecfr.gov/api/versioner/v1/full/{date}/title-{title}.xml"
    print(f"Downloading: {url}")

    # Streaming request
    r = requests.get(url)
    if r.status_code != 200:
        print("Failed to download:", r.status_code, r.text)
        return
    
    # Prepare download folder
    output_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(output_dir, exist_ok=True)
    filename = f"title-{title}-{date}.xml"
    path = os.path.join(output_dir, filename)

    # Get total size (if provided)
    total_size = int(r.headers.get('content-length', 0))
    block_size = 1024  # 1 KB

    with open(path, "wb") as f, tqdm(
        total = total_size,  unit='iB', unit_scale=True, desc=filename
    ) as bar:
        for data in r.iter_content(block_size):
            f.write(r.content)
            bar.update(len(data))

    print(f"Saved: {path}")

download_ecfr_title(title=7, date="2025-12-26")