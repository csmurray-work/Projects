"""Generate a compact, deterministic SVG from aggregate Kaplan–Meier steps."""
import csv
from hashlib import sha256
from pathlib import Path
import sys
from survival_analysis import DIGEST, estimate

path = Path(sys.argv[1])
if sha256(path.read_bytes()).hexdigest() != DIGEST:
    raise ValueError("Unexpected data version")
with path.open(newline="") as f:
    data = list(csv.DictReader(f))

svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 435">',
       '<title>Estimated survival and numbers at risk over the first 360 days</title>',
       '<rect width="760" height="435" fill="#fff"/>',
       '<g font-family="sans-serif" font-size="14" fill="#20364a">',
       '<text x="22" y="26" font-size="19" font-weight="bold">Estimated survival · first 360 days</text>']
for percent in range(0, 101, 20):
    y = 288 - 2.3 * percent
    svg.append(f'<path d="M116 {y}H728" stroke="#dae4ed"/>')
    svg.append(f'<text x="66" y="{y+4}">{percent}%</text>')
svg.append('<text x="16" y="319">Day</text><text x="16" y="350">At risk</text>')
for day in range(0, 361, 60):
    svg.append(f'<text x="{116+1.7*day}" y="319" text-anchor="middle">{day}</text>')
for arm, label, color, y in [('1','Standard','#075199',378), ('2','Test','#a23a00',405)]:
    records = [(int(r['time']), int(r['status'])) for r in data if r['trt'] == arm]
    curve = estimate(records)[2]
    steps = ''.join(f'H{116+1.7*t:.1f}V{288-230*s:.2f}' for t, _, s in curve if t <= 360)
    svg.append(f'<path d="M116 58{steps}H728" stroke="{color}" stroke-width="2.5" fill="none"/>')
    svg.append(f'<text x="16" y="{y}" fill="{color}" font-weight="bold">{label}</text>')
    for day in range(0, 361, 60):
        count = sum(t >= day for t, _ in records)
        svg.append(f'<text x="{116+1.7*day}" y="{y}" fill="{color}" text-anchor="middle">{count}</text>')
Path('survival.svg').write_text('\n'.join(svg + ['</g></svg>']) + '\n')
