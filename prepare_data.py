from pathlib import Path
import pandas as pd

raw = Path(__file__).resolve().parent / "data" / "raw"
raw.mkdir(parents=True, exist_ok=True)

base = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/"

def load_xpt(name):
    path = raw / f"{name}.xpt"
    source = path if path.exists() else base + f"{name}.xpt"
    return pd.read_sas(source, format="xport")

demo = load_xpt("DEMO_J")
bmx = load_xpt("BMX_J")
ghb = load_xpt("GHB_J")
diq = load_xpt("DIQ_J")

p1 = demo[
    ["SEQN", "RIDAGEYR", "RIAGENDR",
     "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]
].merge(
    bmx[["SEQN", "BMXBMI"]], on="SEQN",
    how="left", validate="one_to_one"
).merge(
    ghb[["SEQN", "LBXGH"]], on="SEQN",
    how="left", validate="one_to_one"
)

eligible = p1.merge(
    diq[["SEQN", "DIQ010"]], on="SEQN",
    how="left", validate="one_to_one"
)

eligible = eligible.loc[
    (eligible["RIDAGEYR"] >= 20) & (eligible["DIQ010"] == 2)
]

eligible = eligible.dropna(subset=["BMXBMI", "LBXGH"])
eligible = eligible.loc[eligible["LBXGH"] < 6.5].copy()

eligible["prediabetes"] = (eligible["LBXGH"] >= 5.7).astype(int)

export = p1.merge(
    eligible[["SEQN", "prediabetes"]],
    on="SEQN", how="left", validate="one_to_one"
)

export["in_analysis"] = export["prediabetes"].notna().astype(int)

export.to_csv(raw / "nhanes_p1_survey.csv", index=False)

print("Total participants:", len(export))
print("Analytical sample:", export["in_analysis"].sum())