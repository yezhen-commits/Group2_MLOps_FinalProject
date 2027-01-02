from pathlib import Path
import pandas as pd

OUT = Path("dataset/splits")

def main():
    if (OUT / "train.csv").exists():
        print("Splits already exist, nothing to do.")
        return
    df = pd.read_csv("dataset/creditcard.csv").sort_values("Time", kind="stable")
    n = len(df)
    parts = {
        "train": df.iloc[:n // 2],
        "val": df.iloc[n // 2 : n * 3 // 4],
        "test": df.iloc[n * 3 // 4 :],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    for name, part in parts.items():
        part.to_csv(OUT / f"{name}.csv", index=False)
        print(name, len(part), "rows,", part["Class"].sum(), "frauds")

if __name__ == "__main__":
    main()