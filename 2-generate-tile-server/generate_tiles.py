import os
import subprocess
import sys
from pathlib import Path
import duckdb
import shutil

# Define paths
root = Path(__file__).resolve().parents[1]
input_geojson_filename = "be_realestate.geojson"
mbtiles_filename = "be_realestate.mbtiles"
pmtiles_filename = "be_realestate_pm.pmtiles"
input_file = Path(root / "synth-data" / input_geojson_filename)


wsl_root = Path(r"\\wsl.localhost\Ubuntu\home\daanasma")
project_dir = Path(wsl_root / "Projects" / "data-server-real-estate")
# Ensure output directory exists
project_dir.mkdir(parents=True, exist_ok=True)
input_file_wsl = Path(project_dir / input_geojson_filename)
input_file_linux = f"/home/daanasma/Projects/data-server-real-estate/{input_geojson_filename}"
output_file_linux_mbtiles = f"/home/daanasma/Projects/data-server-real-estate/{mbtiles_filename}"
output_file_wsl_mbtiles = Path(project_dir / mbtiles_filename)
output_file_win_mbtiles = Path(root / "synth-data" / mbtiles_filename)
output_file_win_pmtiles = Path(root / "synth-data" / pmtiles_filename)

shutil.copy(input_file, input_file_wsl)

print(f'Finished copying {input_file} to linux ss')

print("Step 2 — converting GeoJSON to PMTiles...")
# Tippecanoe command
cmd = [
    "wsl",  # call WSL
    "tippecanoe",
    "-o", output_file_linux_mbtiles,     # output file
    "-zg",                       # auto-zoom based on feature density
    "--drop-densest-as-needed",  # simplify if needed
    "--force",  # <- overwrite existing tileset
    input_file_linux
]

subprocess.run(cmd, check=True)
print('Finished making the tilez on linux')
shutil.copy(output_file_wsl_mbtiles, output_file_win_mbtiles)
print('the tiles are now copied to windows')

print(f'step 3 -> make the  pmtiles starting from {output_file_win_mbtiles}')

cmd = [
    Path(root / "tools" / 'pmtiles.exe'),
    "convert",
    str(output_file_win_mbtiles),
    str(output_file_win_pmtiles)
]
subprocess.run(cmd, check=True)
