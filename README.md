# GIS Automation Toolkit

A beginner-friendly GIS automation toolkit demonstrating common geoprocessing and data-quality workflows with **ArcPy** and **open-source Python geospatial libraries**.

The scripts are intentionally written in a straightforward style with editable settings, simple loops and comments explaining each step. The aim is to keep the code understandable and easy to explain—not to use advanced Python patterns unnecessarily.

## Project status

**Early development.** This repository currently contains two practical workflows: batch shapefile reprojection and shapefile data-quality checking with geometry repair.

## Editions

| Edition | Main library | Environment |
|---|---|---|
| ArcPy | ArcPy | Python environment installed with ArcGIS Pro |
| Open source | GeoPandas, Shapely | Standard Python environment with requirements installed |

## Workflow 1: Batch reproject shapefiles

The ArcPy and open-source scripts:
1. Read all shapefiles from an input folder.
2. Check whether the source coordinate system is defined.
3. Reproject each shapefile to the selected EPSG code.
4. Save the result in an output folder.
5. Print progress and any errors.

### Step 1: Set your folders

Open the script and change these three settings near the top:

```python
input_folder = r"C:\GIS\Input"
output_folder = r"C:\GIS\Output"
target_epsg = 4326
```

Use folders that exist on your computer for the input and output. The script creates the output folder if needed.

### Step 2: Run the open-source edition

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python opensource/batch_reproject.py
```

### Step 3: Run the ArcPy edition

Open and run `arcpy/batch_reproject.py` using the Python environment configured for ArcGIS Pro. ArcPy is not installed through the open-source requirements file.

## Workflow 2: Python GIS Data Quality Checker

A separate beginner-friendly project is available in the [python-gis-data-quality folder](python-gis-data-quality/).

It:
1. Scans an input folder for shapefiles.
2. Checks CRS availability and feature counts.
3. Counts empty geometries and detects invalid geometries.
4. Attempts to repair invalid geometries using GeoPandas' `make_valid()`.
5. Saves successfully repaired copies as GeoPackage files without changing the originals.
6. Generates a CSV quality report and a processing summary.

See the [project README](python-gis-data-quality/README.md) for setup, usage, test cases and important GIS notes.

## Planned capabilities

- [x] Batch shapefile reprojection scripts (ArcPy and GeoPandas)
- [x] Shapefile quality checks and CSV reporting
- [x] Basic invalid geometry repair and GeoPackage export
- [ ] Batch vector data preparation and export
- [ ] Attribute field creation and calculation
- [ ] Spatial joins and buffer generation
- [ ] More robust automated tests and error handling

## Important notes

- The source shapefile must have a defined coordinate system before reprojection. The starter reprojection scripts skip files with an unknown CRS.
- EPSG:4326 is only an example. Choose the target coordinate system appropriate for your data and analysis.
- The reprojection scripts do not select a geographic transformation for datums that require one; check the results and transformation requirements for your data.
- A missing CRS should not be assigned arbitrarily. Confirm it from reliable source information.
- Geometry repair can change geometry structure, such as converting a Polygon into a MultiPolygon or GeometryCollection. Inspect repaired outputs before using them.
- Use synthetic or openly licensed sample datasets only. Do not commit employer, customer, proprietary, licensed or confidential datasets.

## Author

**Abhijith Sastry**  
GIS Professional | Python Automation | Geospatial Data Analysis

- GitHub: https://github.com/abhijithsastry
- Portfolio: https://abhijithsastry.github.io/
- LinkedIn: https://www.linkedin.com/in/abhijith-sastry-8437109/
