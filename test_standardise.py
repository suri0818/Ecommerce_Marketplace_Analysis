
from standardise import SITES, load_site, simulate_history

# Load and standardise the real CSV data
for source in SITES:
    snapshot = load_site(source)

    print("Source:", source)
    print("Original data shape:", snapshot.shape)
    print(snapshot.head(3))
    print(snapshot.dtypes)
    print()

    # Generate 14 days of price history
    history = simulate_history(snapshot)

    print("Simulated history")
    print("Rows:", len(history))
    print("Days:", history["scraped_date"].nunique())
    print("First day:", history["scraped_date"].min())
    print("Last day:", history["scraped_date"].max())
    print(history.head(5))
    print()
