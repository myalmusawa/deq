# Section 6.7: thermal conductivities of three pipe materials, as published by their
# makers (see the data sources at the end of the book), saved to
# data/ch6/insulation_k.csv for the programs of the case study.
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

def foam(theta):
    """AF/ArmaFlex Evo tubes AF-1..AF-4: declared conductivity at mean temp theta."""
    return (33 + 0.1 * theta + 0.0008 * theta**2) / 1000

rows = [("elastomeric foam (AF/ArmaFlex Evo)", 0, foam(0), "src:armaflex"),
        ("elastomeric foam (AF/ArmaFlex Evo)", 17.5, foam(17.5), "src:armaflex"),
        ("elastomeric foam (AF/ArmaFlex Evo)", 45, foam(45), "src:armaflex"),
        ("glass wool (ISOVER Climpipe Section Alu2)", 10, 0.033, "src:isover"),
        ("glass wool (ISOVER Climpipe Section Alu2)", 50, 0.036, "src:isover"),
        ("glass wool (ISOVER Climpipe Section Alu2)", 100, 0.043, "src:isover"),
        ("PVC (Iplex conduit)", "", 0.19, "src:iplex")]
with open(DATA / "insulation_k.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["material", "mean_temp_C", "k_W_per_mK", "source"])
    for name, th, k, src in rows:
        w.writerow([name, th, f"{k:.4f}", src])
        print(f"{name:42s} {str(th):>5s}  k = {k:.4f}")
