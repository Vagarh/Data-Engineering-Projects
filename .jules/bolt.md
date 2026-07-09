## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-10-25 - Pandas DataFrame Iteration
**Learning:** `df.iterrows()` in Pandas is extremely slow, especially when only creating simple data structures (e.g., tuples) for insertion into databases (e.g., using `psycopg2.extras.execute_values()`). It creates a new `pd.Series` object for every single row.
**Action:** When the raw data is already a list of dictionaries (from `json.loads()`), iterate over the list of dictionaries directly rather than converting it to a DataFrame and using `df.iterrows()`. This simple change yielded an ~80x performance boost in a Python-based ETL pipeline script.
