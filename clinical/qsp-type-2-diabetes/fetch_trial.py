"""Download a current registry record separately from model simulations."""
from pathlib import Path
from urllib.request import urlopen
import json

path = Path("NCT03095651.json")
with urlopen("https://clinicaltrials.gov/api/v2/studies/NCT03095651", timeout=30) as response:
    raw = response.read()
record = json.loads(raw)
if record["protocolSection"]["identificationModule"]["nctId"] != path.stem:
    raise ValueError("Unexpected registry record")
print("ClinicalTrials.gov processing date:", record["derivedSection"]["miscInfoModule"]["versionHolder"])
with path.open("xb") as output:
    output.write(raw)
