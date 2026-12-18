# GIS Automation Toolkit

A dual-edition GIS automation toolkit demonstrating equivalent geoprocessing workflows with **ArcPy** and **open-source Python geospatial libraries**.

The goal is to build practical, documented, repeatable GIS utilities and compare implementation approaches across the Esri and open-source ecosystems.

## Project status

**Early development.** The repository currently contains the project foundation and the first batch-reprojection examples. Features will be marked complete only after implementation, testing and documentation.

## Editions

| Edition | Main libraries | Intended environment |
|---|---|---|
| ArcPy | ArcPy, ArcGIS Pro | Python environment installed with ArcGIS Pro |
| Open source | GeoPandas, Shapely, PyProj, GDAL | Standard Python environment |

## Repository structure

```text
gis-automation-toolkit/
├── arcpy/
│   └── batch_reproject.py
├── opensource/
│   └── batch_reproject.py
├── tests/
├── sample_data/
├── docs/
├── requirements.txt
└── README.md
```

## First workflow: batch reproject shapefiles

Both scripts accept an input folder, output folder and target EPSG code. They process shapefiles in the input folder, skip files without a defined source coordinate reference system, write outputs using the target CRS and report processing results.

### Open-source edition

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python opensource/batch_reproject.py --input-dir ./sample_data/input --output-dir ./sample_data/output --target-epsg 4326
```

### ArcPy edition

Run the script with the Python environment configured for ArcGIS Pro:

```bash
python arcpy/batch_reproject.py --input-dir ./sample_data/input --output-dir ./sample_data/output --target-epsg 4326
```

The ArcPy script must be executed in an environment where ArcPy is available. ArcPy is not installed through the open-source requirements file.

## Planned capabilities

- [x] Initial batch shapefile reprojection examples
- [ ] Batch vector data preparation and export
- [ ] Attribute field creation and calculation
- [ ] Geometry validation and repair reporting
- [ ] Spatial joins and buffer generation
- [ ] Logging, error handling and automated tests
- [ ] Documentation and example outputs

## Data and confidentiality

Use synthetic or openly licensed sample datasets only. Do not commit employer, customer, proprietary, licensed or otherwise confidential datasets, credentials, connection strings or internal workflows.

## Development principles

- Keep equivalent workflows consistent across both editions.
- Validate inputs and report failures clearly.
- Document dependencies and execution environments.
- Avoid claiming performance or correctness until measured and tested.
- Keep sample data small and reproducible.

## Author

**Abhijith Sastry**  
GIS Professional | Python Automation | Geospatial Data Analysis

- GitHub: https://github.com/abhijithsastry
- Portfolio: https://abhijithsastry.github.io/
- LinkedIn: https://www.linkedin.com/in/abhijith-sastry-8437109/
