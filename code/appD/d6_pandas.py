import pandas as pd
d = pd.read_csv("data/ch4/wadi_jizan_flows_1953_1963.csv", comment="#")
print(d.columns.tolist()[:5])         # ['year', 'jan', 'feb', 'mar', 'apr']
full = d[d.year_total.notna()]        # only the rows with a full year
print(full[["year", "year_total"]])   # 1954 130.52, 1959 73.39, ...
