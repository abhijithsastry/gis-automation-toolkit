# Batch reproject shapefiles using ArcPy
# Run this script using the Python environment installed with ArcGIS Pro.

import os
import glob
import arcpy

# 1. Set your folder paths and target coordinate system here.
input_folder = r"C:\GIS\Input"
output_folder = r"C:\GIS\Output"
target_epsg = 4326  # Example: WGS 84


# 2. Create the output folder if it does not already exist.
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 3. Find all shapefiles in the input folder.
shapefiles = glob.glob(os.path.join(input_folder, "*.shp"))

if not shapefiles:
    print("No shapefiles found. Check the input folder path.")

# 4. Set the target coordinate system using its EPSG code.
target_spatial_reference = arcpy.SpatialReference(target_epsg)

# 5. Process each shapefile one by one.
for shapefile in shapefiles:
    try:
        print("Processing:", os.path.basename(shapefile))

        # Read the shapefile's current coordinate system.
        description = arcpy.Describe(shapefile)
        source_spatial_reference = description.spatialReference

        # Check whether the source coordinate system is defined.
        if source_spatial_reference.name == "Unknown":
            print("Skipped: coordinate system is not defined.")
            continue

        # Create the output file path.
        output_name = os.path.basename(shapefile)
        output_path = os.path.join(output_folder, output_name)

        # Reproject the shapefile.
        arcpy.management.Project(
            shapefile,
            output_path,
            target_spatial_reference
        )

        print("Completed:", output_path)

    except Exception as error:
        # Show the error and continue with the next shapefile.
        print("Error processing", shapefile)
        print(error)

print("Batch reprojection finished.")
