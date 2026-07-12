## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.

## 2024-10-26 - Pandas iterrows Optimization in Airflow
**Learning:** Using `pandas.DataFrame.iterrows()` inside an Airflow PythonOperator task (like building an SQL insert script) to iterate over rows is incredibly slow. Converting a JSON or Python list of dictionaries (commonly from XComs) into a DataFrame *just* to iterate over it using `iterrows()` is an anti-pattern that creates a significant performance bottleneck.
**Action:** When building structures like bulk inserts, if the data is already in a Python list of dictionaries (from JSON or XCom), avoid converting it to a DataFrame. Iterate directly over the dictionaries (e.g., `for row in data:`), which can provide a ~100x+ speedup.
