
import json
from datetime import date

from charts import (
    load_history,
    movers,
    trend_chart,
    index_chart,
    movers_chart,
    activity_chart
)

from insights import compute_facts, facts_to_text


# Report styling
STYLE = """
body {
    font-family: Arial, sans-serif;
    max-width: 1000px;
    margin: 30px auto;
    padding: 0 16px;
    color: #1F2937;
}

h1 {
    color: #17324D;
}

h2 {
    color: #2F4F6F;
}

pre {
    background: #F3F4F6;
    padding: 12px;
    white-space: pre-wrap;
    line-height: 1.5;
}
"""


# Load price history
history = load_history()

# Calculate facts and summary
facts = compute_facts(history)

summary = facts_to_text(facts)


# Find product with biggest price drop
top = movers(history).nsmallest(
    1, "change_pct"
).iloc[0]


# Create four charts
figures = [
    trend_chart(
        history,
        top["source"],
        top["product"]
    ),
    index_chart(history),
    movers_chart(history),
    activity_chart(history)
]


# Convert charts into HTML
charts_html = "".join(
    fig.to_html(
        full_html=False,
        include_plotlyjs="cdn" if i == 0 else False
    )
    for i, fig in enumerate(figures)
)


# Build final HTML report
page = (
    "<!doctype html>"
    "<html>"
    "<head>"
    "<meta charset='utf-8'>"
    "<title>Price Report</title>"
    f"<style>{STYLE}</style>"
    "</head>"
    "<body>"
    "<h1>Price Report</h1>"
    f"<p>Generated on {date.today()}</p>"
    "<h2>Summary</h2>"
    f"<pre>{summary}</pre>"
    "<h2>Charts</h2>"
    f"{charts_html}"
    "</body>"
    "</html>"
)


# Save HTML report
with open(
    "report.html",
    "w",
    encoding="utf-8"
) as file:
    file.write(page)


# Save summary text
with open(
    "summary.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(summary)


# Save facts as JSON
with open(
    "facts.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(
        facts,
        file,
        indent=2
    )


print(
    "Saved report.html, summary.txt and facts.json"
)
