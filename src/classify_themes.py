import pandas as pd
import yaml
import re
from pathlib import Path

def load_themes(path="config/themes.yml"):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text

def classify_title(title: str, themes: dict) -> list[str]:
    t = normalize(title)
    hits = []
    for theme, keywords in themes.items():
        for kw in keywords:
            if kw.lower() in t:
                hits.append(theme)
                break
    return hits

def main(in_path: str):
    themes = load_themes()
    df = pd.read_csv(in_path)

    df["themes"] = df["title"].fillna("").apply(lambda x: classify_title(x, themes))
    df["theme_count"] = df["themes"].apply(len)

    out_dir = Path("data/processed")
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / Path(in_path).name.replace("headlines_", "classified_")
    df.to_csv(out_path, index=False)
    print(f"Saved classified data to {out_path}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        raise SystemExit(
            "Usage: python src\\classify_themes.py data\\raw\\headlines_YYYYMMDD_HHMM.csv"
        )
    main(sys.argv[1])