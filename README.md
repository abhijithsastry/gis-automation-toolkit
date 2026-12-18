# GIS Automation Toolkit

A beginner-friendly, dual-edition GIS automation toolkit demonstrating common geoprocessing tasks with **ArcPy** and **open-source Python geospatial libraries**.

The scripts are intentionally written in a straightforward style with editable settings, simple loops and comments explaining each step. The aim is to keep the code understandable and easy to explain—not to use advanced Python patterns unnecessarily.

## Project status

**Early development.** The first workflow is batch shapefile reprojection. Run the scripts with your own test data before relying on them for production work.

## Editions

| Edition | Main library | Environment |
|---|---|---|
| ArcPy | ArcPy | Python environment installed with ArcGIS Pro |
| Open source | GeoPandas | Standard Python environment with requirements installed |

## First workflow: batch reproject shapefiles

Both scripts:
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

## Planned capabilities

- [x] Initial batch shapefile reprojection scripts
- [ ] Batch vector data preparation and export
- [ ] Attribute field creation and calculation
- [ ] Geometry validation and repair reporting
- [ ] Spatial joins and buffer generation
- [ ] Basic logging and automated tests
- [ ] Documentation and example outputs

## Important notes

- The source shapefile must have a defined coordinate system. These starter scripts skip files with an unknown CRS.
- EPSG:4326 is only an example. Choose the target coordinate system appropriate for your data and analysis.
- These scripts use a simple reprojection workflow. They do not select a geographic transformation for datums that require one; check the results and transformation requirements for your data.
- Use synthetic or openly licensed sample datasets only. Do not commit employer, customer, proprietary, licensed or confidential datasets.

## Author

**Abhijith Sastry**  
GIS Professional | Python Automation | Geospatial Data Analysis

- GitHub: https://github.com/abhijithsastry
- Portfolio: https://abhijithsastry.github.io/
- LinkedIn: https://www.linkedin.com/in/abhijith-sastry-8437109/
