## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-10-25 - Pandas Anti-Pattern: DataFrame for Iteration
**Learning:** Creating a pandas DataFrame from a list of dictionaries purely to iterate over it row-by-row with `iterrows()` is a significant anti-pattern. `iterrows()` is extremely slow (O(n^2) scaling in some cases), and building a DataFrame only to unwrap it wastes memory and CPU.
**Action:** When extracting data to a list of tuples (e.g. for `execute_values` database insertion) from JSON/dictionaries, iterate directly over the native Python list of dictionaries instead of instantiating a DataFrame. If a DataFrame already exists, prefer `.itertuples(index=False)` or vectorized operations.
