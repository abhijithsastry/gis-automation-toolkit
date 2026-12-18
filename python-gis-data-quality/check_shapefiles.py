# Python GIS Data Quality Checker
# This script checks shapefiles and creates a CSV quality report.
# Invalid geometries are repaired into separate GeoPackage files.
# Original input files are never changed.

import geopandas as gpd
import os
import glob
import csv

# STEP 1: SET PROJECT FOLDERS

# Find the folder where this Python script is saved
project_folder = os.path.dirname(os.path.abspath(__file__))

# Set input and output folders
input_folder = os.path.join(project_folder, "data")
output_folder = os.path.join(project_folder, "output")

# Create output folder if it does not exist
os.makedirs(output_folder, exist_ok=True)

# STEP 2: FIND ALL SHAPEFILES

shapefiles = glob.glob(os.path.join(input_folder, "*.shp"))

print("Shapefiles found:", len(shapefiles))

# Create an empty list to store report results
report = []

# Create counters for the final summary
passed_count = 0
check_required_count = 0
repaired_count = 0

# STEP 3: PROCESS EACH SHAPEFILE

for file in shapefiles:

    print("\n-----------------------------------")
    print("Processing:", os.path.basename(file))
    print("-----------------------------------")

    try:

        # Read the shapefile
        data = gpd.read_file(file)

        # Get feature count
        feature_count = len(data)

        # Check whether a CRS is available
        if data.crs is None:
            crs = "Missing"
            crs_status = "Missing"
        else:
            crs = str(data.crs)
            crs_status = "Available"

        # Check whether the dataset contains features
        if feature_count == 0:
            dataset_status = "Empty"
        else:
            dataset_status = "Contains features"

        # Count empty geometries
        empty_geometries = data.geometry.is_empty.sum()

        # Count invalid geometries
        invalid_geometries = (~data.geometry.is_valid).sum()

        # Set the initial repair status
        repair_status = "Not required"

        # STEP 4: REPAIR INVALID GEOMETRIES

        if invalid_geometries > 0:

            print("Attempting geometry repair...")

            # Make a copy so the original data is not changed
            repaired_data = data.copy()

            # Repair invalid geometries
            repaired_data.geometry = repaired_data.geometry.make_valid()

            # Check geometry validity after repair
            remaining_invalid = (~repaired_data.geometry.is_valid).sum()

            print("Invalid geometries after repair:", remaining_invalid)

            # Save the repaired data only if all geometries are valid
            if remaining_invalid == 0:

                repaired_folder = os.path.join(
                    output_folder, "repaired"
                )

                os.makedirs(repaired_folder, exist_ok=True)

                # Create an output filename
                file_name = os.path.splitext(
                    os.path.basename(file)
                )[0]

                output_file = os.path.join(
                    repaired_folder,
                    file_name + "_repaired.gpkg"
                )

                # Save the repaired dataset as GeoPackage
                repaired_data.to_file(
                    output_file,
                    driver="GPKG"
                )

                repair_status = "Repaired and saved"
                repaired_count += 1

                print("Repaired file saved:", output_file)

            else:
                repair_status = "Repair unsuccessful"

        # STEP 5: DETERMINE THE ORIGINAL DATASET STATUS

        # The original dataset remains flagged if it had a quality issue,
        # even when a repaired copy was successfully created.
        if (
            crs_status == "Missing"
            or feature_count == 0
            or empty_geometries > 0
            or invalid_geometries > 0
        ):

            status = "CHECK REQUIRED"
            check_required_count += 1

        else:

            status = "PASS"
            passed_count += 1

        # Display results
        print("Features:", feature_count)
        print("CRS:", crs)
        print("CRS Status:", crs_status)
        print("Dataset Status:", dataset_status)
        print("Empty geometries:", empty_geometries)
        print("Invalid geometries:", invalid_geometries)
        print("Repair Status:", repair_status)
        print("Overall Status:", status)

        # STEP 6: ADD RESULTS TO THE REPORT

        report.append({
            "File Name": os.path.basename(file),
            "Feature Count": feature_count,
            "CRS": crs,
            "CRS Status": crs_status,
            "Dataset Status": dataset_status,
            "Empty Geometries": empty_geometries,
            "Invalid Geometries": invalid_geometries,
            "Repair Status": repair_status,
            "Status": status
        })

    except Exception as error:

        print("Error processing file:", error)

        check_required_count += 1

        report.append({
            "File Name": os.path.basename(file),
            "Feature Count": "Error",
            "CRS": "Unknown",
            "CRS Status": "Unknown",
            "Dataset Status": "Unknown",
            "Empty Geometries": "Unknown",
            "Invalid Geometries": "Unknown",
            "Repair Status": "Not attempted",
            "Status": "ERROR"
        })

# STEP 7: EXPORT THE CSV REPORT

report_file = os.path.join(
    output_folder,
    "gis_quality_report.csv"
)

columns = [
    "File Name",
    "Feature Count",
    "CRS",
    "CRS Status",
    "Dataset Status",
    "Empty Geometries",
    "Invalid Geometries",
    "Repair Status",
    "Status"
]

with open(
    report_file,
    "w",
    newline="",
    encoding="utf-8"
) as csvfile:

    writer = csv.DictWriter(
        csvfile,
        fieldnames=columns
    )

    writer.writeheader()
    writer.writerows(report)

print("\nQuality report created:", report_file)

# STEP 8: DISPLAY THE FINAL SUMMARY

print("\n===================================")
print("GIS DATA QUALITY SUMMARY")
print("===================================")

print("Total shapefiles:", len(shapefiles))
print("Passed:", passed_count)
print("Check required:", check_required_count)
print("Successfully repaired:", repaired_count)

print("===================================")
print("PROCESS COMPLETED")
print("===================================")
