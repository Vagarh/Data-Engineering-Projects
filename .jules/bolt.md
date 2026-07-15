## 2024-10-24 - Streamlit Database Fetch Caching
**Learning:** In Streamlit dashboards, placing `pd.read_sql()` directly in the main script execution path without caching causes the full dataset to be queried from the database and downloaded over the network on every single widget interaction (re-render). This creates a massive performance bottleneck as the data volume grows.
**Action:** Always wrap expensive data fetching operations (like `pd.read_sql`) in Streamlit with `@st.cache_data(ttl=X)` to ensure the data is fetched only once or periodically, making widget interactions lightning fast.
## 2024-10-25 - Avoid Pandas for simple file transfers
**Learning:** In data pipelines, using `pd.read_csv()` followed by `df.to_csv()` just to transfer a file (e.g. uploading to MinIO/S3) is a massive performance bottleneck. It parses the entire CSV into memory as a DataFrame and serializes it back out, which uses extreme amounts of memory (often >10x the file size) and CPU.
**Action:** For simple file transfers where the data isn't being transformed, use direct stream or copy methods like `fs.put()` or `shutil.copy()`. This drops memory usage and processing time to almost zero.
