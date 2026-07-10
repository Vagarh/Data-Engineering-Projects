## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-05-18 - Pandas iterrows() bottleneck in data loading
**Learning:** Converting dictionaries to Pandas DataFrames only to iterate over them using `df.iterrows()` in an Airflow pipeline creates enormous overhead. Each `iterrows()` iteration yields a new Pandas Series, causing massive performance and memory penalties.
**Action:** Always bypass Pandas DataFrames for row-by-row iteration (e.g. generating tuples for SQL inserts). Iterate directly over the source list of dictionaries using `dict.get()` instead. This can speed up execution by 10x-100x.
