# Batch reproject shapefiles using GeoPandas
# This script reads every shapefile in an input folder and saves
# a reprojected copy in an output folder.

import os
import glob
import geopandas as gpd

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

# 4. Process each shapefile one by one.
for shapefile in shapefiles:
    try:
        print("Processing:", os.path.basename(shapefile))

        # Read the shapefile.
        data = gpd.read_file(shapefile)

        # Check whether the shapefile has a coordinate system.
        if data.crs is None:
            print("Skipped: coordinate system is not defined.")
            continue

        # Convert the data to the target coordinate system.
        reprojected_data = data.to_crs(epsg=target_epsg)

        # Keep the original file name in the output folder.
        output_name = os.path.basename(shapefile)
        output_path = os.path.join(output_folder, output_name)

        # Save the reprojected shapefile.
        reprojected_data.to_file(output_path)

        print("Completed:", output_path)

    except Exception as error:
        # Show the error and continue with the next shapefile.
        print("Error processing", shapefile)
        print(error)

print("Batch reprojection finished.")
