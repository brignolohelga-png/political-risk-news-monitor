import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import ast


def main(in_path: str):
    
    # theme
    df = pd.read_csv(in_path)
    df["themes"] = df["themes"].apply(
        lambda x: ast.literal_eval(x) if isinstance(x, str) else []
    )

    # date
    df["published_utc"] = pd.to_datetime(df["published_utc"], utc=True, errors="coerce")
    df = df.dropna(subset=["published_utc"])
    df["date"] = df["published_utc"].dt.date

    # headline, theme
    exploded = df.explode("themes")
    exploded = exploded[exploded["themes"].notna() & (exploded["themes"] != "")]

    # count
    counts = (
        exploded.groupby(["date", "themes"])
        .size()
        .reset_index(name="count")
        .sort_values(["date", "themes"])
    )

    out_dir = Path("outputs")
    charts_dir = out_dir / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "counts.csv").write_text(counts.to_csv(index=False), encoding="utf-8")

    # one chart per theme
    for theme in counts["themes"].unique():
        theme_df = counts[counts["themes"] == theme].copy()
        theme_df["date"] = pd.to_datetime(theme_df["date"])

        plt.figure()
        plt.plot(theme_df["date"], theme_df["count"])
        plt.title(f"Headline mentions: {theme}")
        plt.xticks(rotation=45, ha="right")

        dmin = theme_df["date"].min()
        dmax = theme_df["date"].max()

        # If only one day of data, widen axis by ±1 day
        if dmin == dmax:
            plt.xlim(dmin - pd.Timedelta(days=1), dmax + pd.Timedelta(days=1))
        else:
            plt.xlim(dmin, dmax)

        plt.tight_layout()
        plt.savefig(charts_dir / f"{theme}.png", dpi=150)
        plt.close()

    print("Saved plots + outputs/counts.csv")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        raise SystemExit(
            "Usage: python src\\build_dashboard_data.py data\\processed\\classified_*.csv"
        )

    main(sys.argv[1])