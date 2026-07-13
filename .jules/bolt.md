## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-11-20 - Pandas iterrows() anti-pattern for DB insertion
**Learning:** In ETL pipelines, taking a perfectly good list of dictionaries, converting it into a Pandas DataFrame, and then using `df.iterrows()` just to prepare a list of tuples for `execute_values` is a massive performance bottleneck. `iterrows()` creates a Series for each row, adding huge O(n) object creation overhead and memory pressure, especially in Airflow workers.
**Action:** When preparing data for bulk database insertions (like `psycopg2`'s `execute_values`), iterate directly over native Python data structures (lists of dictionaries) using simple loops. Avoid Pandas entirely if its only purpose is to act as an intermediate, slow iterator.
