## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-10-25 - Pandas Iterrows Performance in Airflow
**Learning:** In Airflow pipelines, converting a list of dictionaries (from JSON) into a pandas DataFrame solely to iterate over it with `.iterrows()` for database insertion preparation introduces massive overhead.
**Action:** Always prefer iterating directly over the list of dictionaries or using `itertuples(index=False)` if a DataFrame already exists. This avoids pandas Series creation overhead and improves insertion preparation speed by ~100x.
