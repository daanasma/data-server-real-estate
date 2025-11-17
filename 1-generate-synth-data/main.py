import numpy as np
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

# -----------------------------
# CONFIG
# -----------------------------
n_points = 10000
min_lon, max_lon = 2.5, 6.4
min_lat, max_lat = 49.5, 51.5
image_count = 325  # number of house images available
output_file_pq = "be_realestate.geoparquet"
output_file_json = "be_realestate.geojson"

# -----------------------------
# GENERATE RANDOM COORDINATES
# -----------------------------
lons = np.random.uniform(min_lon, max_lon, n_points)
lats = np.random.uniform(min_lat, max_lat, n_points)

# -----------------------------
# GENERATE ATTRIBUTES
# -----------------------------
df = pd.DataFrame({
    "id": np.arange(n_points),
    "lon": lons,
    "lat": lats,
    "price": np.random.randint(100_000, 1_000_000, n_points),
    "bedrooms": np.random.randint(1, 6, n_points),
    "bathrooms": np.random.randint(1, 4, n_points),
    "type": np.random.choice(["house", "apartment", "villa", "studio", "penthouse"], n_points),
    "area": np.random.randint(30, 400, n_points),
    "floor": np.random.randint(0, 11, n_points),
    "year_built": np.random.randint(1900, 2026, n_points),
    "has_garden": np.random.choice([True, False], n_points),
    "has_parking": np.random.choice([True, False], n_points),
    "has_pool": np.random.choice([True, False], n_points),
    "energy_class": np.random.choice(["A+", "A", "B", "C", "D", "E", "F", "G"], n_points),
    "image": np.random.randint(1, image_count + 1, n_points)  # reference 1.jpg - 325.jpg
})

# -----------------------------
# CREATE GEOMETRY
# -----------------------------
df['geometry'] = df.apply(lambda row: Point(row['lon'], row['lat']), axis=1)
gdf = gpd.GeoDataFrame(df, geometry='geometry', crs="EPSG:4326")
print("Finished making geodataframe")
# -----------------------------
# SAVE AS GEOPARQUET
# -----------------------------
gdf.to_parquet(output_file_pq, engine="pyarrow")
print(f"Saved synthetic Belgium real estate dataset to {output_file_pq}")

gdf.to_file(output_file_json, driver="GeoJSON")
print(f"Saved synthetic Belgium real estate dataset to {output_file_json}")
