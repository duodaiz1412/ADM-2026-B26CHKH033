"""Make a standalone SVG bar chart from the two measured E1 CSVs."""
import csv
from pathlib import Path

lab = Path(__file__).resolve().parents[1] / "reports/lab1"
values = []
for idx in (1, 2):
    with (lab / f"evidence/e1_local{idx}.csv").open(newline="", encoding="utf-8") as f:
        values.append(float(next(csv.DictReader(f))["median_s"]))
scale = 260 / max(values)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="660" height="420" viewBox="0 0 660 420">',
         '<rect width="660" height="420" fill="white"/>',
         '<g font-family="sans-serif" fill="#142c40" text-anchor="middle">',
         '<text x="330" y="32" font-size="20">E1 — Median thời gian xử lý (giây)</text>',
         '<path d="M90 56V335H600" fill="none" stroke="#64748b"/>']
for x, label, value in zip((220, 470), ("local[1]", "local[2]"), values):
    height = value * scale
    y = 335 - height
    parts += [f'<rect x="{x-55}" y="{y:.2f}" width="110" height="{height:.2f}" fill="#187a76"/>',
              f'<text x="{x}" y="{y-8:.2f}">{value:.4f} s</text>',
              f'<text x="{x}" y="366">{label}</text>']
parts += ['<text x="330" y="398">3 lượt mỗi cấu hình • không tính thời gian khởi động</text>', '</g></svg>']
out = lab / "figures/e1_median.svg"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n".join(parts), encoding="utf-8")
print(out)
