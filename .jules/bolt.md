## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-11-20 - Unnecessary DataFrame Creation & iterrows() Anti-pattern
**Learning:** Found an ETL anti-pattern where a list of dictionaries (from JSON/XCom) was converted into a Pandas DataFrame purely to iterate over its rows using `df.iterrows()` to prepare data for database insertion. `df.iterrows()` is notoriously slow, and allocating a DataFrame just to iterate over it introduces significant memory overhead and processing time compared to basic Python collections.
**Action:** Always iterate directly over the native Python list of dictionaries instead of converting it to a Pandas DataFrame if the only operation required is iteration. Avoid `df.iterrows()` whenever possible.
