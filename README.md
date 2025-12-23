# Political Risk News Monitor

This is a beginner Python project that monitors global news headlines and categorizes them into political risk themes such as protests, political violence, economic crises, and elections.

The tool scrapes recent headlines from major international news outlets using RSS feeds, classifies them using a simple keyword-based approach, and produces:
- a classified dataset of headlines
- summary charts showing daily theme frequency
- a short written risk brief

## How it works
1. Fetch recent news headlines from RSS feeds
2. Assign political risk themes using predefined keywords
3. Aggregate daily counts by theme
4. Generate charts and a written brief

## How to run
1. Fetch headlines:  python src/fetch_rss.py  ---> this creates a file in data/raw/ like headlines_YYYYMMDD_HHMM.csv
2. Classify headlines into themes:  python src/classify_themes.py data/raw/headlines_YYYYMMDD_HHMM.csv  ---> this creates a file in data/processed/ like classified_YYYYMMDD_HHMM.csv
3. Generate charts:  python src/build_dashboard_data.py data/processed/classified_YYYYMMDD_HHMM.csv  ---> charts will appear in outputs/charts/, and theme counts in outputs/counts.csv
4. Generate the brief:  python src/make_report.py data/processed/classified_YYYYMMDD_HHMM.csv  ---> the brief is saved to outputs/briefs/brief.md

## Limitations
- Headline-only classification misses context
- RSS feeds include only recent articles, not the full archives
- This is a simplified, rule-based monitoring tool and cannot be used for predictions
