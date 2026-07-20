## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.
## 2025-02-18 - Pandas iterrows Optimization
**Learning:** Converting a list of dictionaries to a Pandas DataFrame solely to use `iterrows()` for iterating and preparing database insert statements is extremely slow. `iterrows()` is a known performance anti-pattern.
**Action:** Always iterate directly over the list of dictionaries when preparing database insert records. This provides a ~100x performance improvement.
