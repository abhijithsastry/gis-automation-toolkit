# Python GIS Data Quality Checker

A beginner-friendly Python project that checks shapefiles for common data-quality issues, attempts to repair invalid geometries, and creates a CSV report.

This project is part of the [GIS Automation Toolkit](https://github.com/abhijithsastry/gis-automation-toolkit).

## Features

- Finds all shapefiles in the input folder.
- Reads spatial data using GeoPandas.
- Checks whether a coordinate reference system (CRS) is defined.
- Counts features in each shapefile.
- Identifies empty geometries.
- Identifies invalid geometries.
- Attempts to repair invalid geometries using GeoPandas' `make_valid()` method.
- Saves successful repairs as separate GeoPackage files.
- Keeps the original input shapefiles unchanged.
- Exports a CSV quality report.
- Displays a final processing summary.

## Project structure

```text
python-gis-data-quality/
├── data/
│   └── Place extracted shapefile datasets here
├── output/
│   └── Generated CSV report and repaired GeoPackages
├── check_shapefiles.py
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or later (use a Python version supported by your installed GeoPandas release).
- GeoPandas.
- Shapely 2.0 or later.
- Fiona or Pyogrio, installed as GeoPandas dependencies.

From the repository root, install the shared requirements:

```bash
python -m pip install -r requirements.txt
```

Alternatively, install GeoPandas directly:

```bash
python -m pip install geopandas
```

## How to run

1. Download or clone this repository.
2. Open the `python-gis-data-quality` folder in VS Code.
3. Extract your sample shapefiles into the `data` folder. Keep all sidecar files belonging to each shapefile together.
4. Open the VS Code terminal.
5. Run:

```bash
python check_shapefiles.py
```

The script locates the `data` and `output` folders relative to its own location, so it does not depend on the terminal's current working directory.

## Output

The script creates:

- `output/gis_quality_report.csv` — one report row per shapefile.
- `output/repaired/<filename>_repaired.gpkg` — a separate GeoPackage for each dataset whose invalid geometries were successfully repaired.

The CSV includes the filename, feature count, CRS, CRS status, dataset status, empty geometry count, invalid geometry count, repair status, and overall status.

## Test datasets used during development

The project was tested with public Natural Earth sample datasets:

- [Natural Earth 1:110m Cultural Vectors](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/)
- [Natural Earth 1:110m Physical Vectors](https://www.naturalearthdata.com/downloads/110m-physical-vectors/)

Two synthetic test cases were also used:

1. A self-intersecting polygon to test invalid-geometry detection and repair.
2. A polygon with no CRS information to test missing-CRS detection.

The expected test outcome was three clean datasets marked PASS and two deliberately problematic datasets marked CHECK REQUIRED. The invalid polygon produced a repaired GeoPackage; the missing-CRS dataset remained flagged.

Sample datasets and generated output files are not committed to this repository. Download public datasets from their original source or create your own test data.

## Important GIS notes

- A missing CRS should not be assigned arbitrarily. Confirm the correct CRS from reliable source information before assigning it.
- CRS assignment defines the meaning of existing coordinates; reprojection transforms coordinates from one known CRS to another.
- Geometry repair can change geometry structure, such as converting a Polygon into a MultiPolygon or GeometryCollection. Inspect repaired outputs before using them.
- The CSV status describes the original input dataset. An input with invalid geometry remains marked CHECK REQUIRED even if a repaired copy is successfully saved.
- This is a learning and demonstration project. Review outputs before using them in production workflows.

## Skills demonstrated

Python, GeoPandas, Shapely, file handling, loops, conditional statements, exception handling, CSV reporting, spatial data validation, geometry repair, and GeoPackage export.

## Author

**Abhijith Sastry**  
GIS Professional | Python Automation | Geospatial Data Analysis

- GitHub: https://github.com/abhijithsastry
- LinkedIn: https://www.linkedin.com/in/abhijith-sastry-8437109/
