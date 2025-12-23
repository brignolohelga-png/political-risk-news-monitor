import pandas as pd
import ast
from pathlib import Path

def main(in_path: str, out_path: str = "outputs/briefs/brief.md"):
    df = pd.read_csv(in_path)

    df["themes"] = df["themes"].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else [])
    df["published_utc"] = pd.to_datetime(df["published_utc"], utc=True, errors="coerce")
    df = df.dropna(subset=["published_utc"]).sort_values("published_utc", ascending=False)

    # take most recent headlines
    recent = df.head(250)

    theme_to_rows = {}
    for _, row in recent.iterrows():
        for theme in row["themes"]:
            theme_to_rows.setdefault(theme, []).append(row)

    lines = []
    lines.append("# Political Risk News Brief")
    lines.append("")
    lines.append("This brief was generated automatically from RSS news headlines.")
    lines.append("")

    for theme, rows in sorted(theme_to_rows.items(), key=lambda kv: len(kv[1]), reverse=True):
        lines.append(f"## {theme} ({len(rows)} mentions)")
        for r in rows[:5]:
            lines.append(f"- {r['title']}  ")
            lines.append(f"  ({r['published_utc']})  ")
            lines.append(f"  {r['link']}")
        lines.append("")

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        raise SystemExit(
            "Usage: python src\\make_report.py data\\processed\\classified_YYYYMMDD_HHMM.csv"
        )
    main(sys.argv[1])