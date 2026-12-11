
from charts import (
    load_history,
    movers,
    trend_chart,
    index_chart,
    movers_chart,
    activity_chart
)


# Load price history from database
history = load_history()

print("History shape:", history.shape)
print("\nData types:")
print(history.dtypes)

print("\nFirst 3 rows:")
print(history.head(3))


# Find biggest price changes
m = movers(history)

print("\nBiggest price drops:")
print(m.nsmallest(3, "change_pct"))


# Chart 1: Product price trend
top = m.nsmallest(
    1, "change_pct"
).iloc[0]

fig1 = trend_chart(
    history,
    top["source"],
    top["product"]
)

fig1.write_html("chart1_trend.html")
fig1.show()


# Chart 2: Price index by website
fig2 = index_chart(history)

fig2.write_html("chart2_index.html")
fig2.show()


# Chart 3: Biggest price changes
fig3 = movers_chart(history)

fig3.write_html("chart3_movers.html")
fig3.show()


# Chart 4: Daily price changes
fig4 = activity_chart(history)

fig4.write_html("chart4_activity.html")
fig4.show()


print("\nAll four charts created successfully!")
