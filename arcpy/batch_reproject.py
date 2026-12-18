"""Batch reproject shapefiles using ArcPy.

Run with the Python environment configured for ArcGIS Pro.

Example:
    python arcpy/batch_reproject.py --input-dir ./input \
        --output-dir ./output --target-epsg 4326
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import arcpy


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def reproject_shapefiles(
    input_dir: Path,
    output_dir: Path,
    target_epsg: int,
) -> tuple[int, int]:
    """Reproject every .shp file in input_dir to target_epsg."""
    if not input_dir.is_dir():
        raise NotADirectoryError(f"Input directory does not exist: {input_dir}")
    if target_epsg <= 0:
        raise ValueError("target_epsg must be a positive EPSG code")

    output_dir.mkdir(parents=True, exist_ok=True)
    shapefiles = sorted(input_dir.glob("*.shp"))

    if not shapefiles:
        logging.warning("No shapefiles found in %s", input_dir)
        return 0, 0

    target_sr = arcpy.SpatialReference(target_epsg)
    if target_sr.name in ("Unknown", ""):
        raise ValueError(f"ArcPy could not resolve EPSG:{target_epsg}")

    success_count = 0
    issue_count = 0

    for source_path in shapefiles:
        output_path = output_dir / source_path.name
        try:
            description = arcpy.Describe(str(source_path))
            source_sr = description.spatialReference

            if source_sr is None or source_sr.name in ("Unknown", ""):
                logging.warning(
                    "Skipping dataset with undefined source CRS: %s",
                    source_path.name,
                )
                issue_count += 1
                continue

            arcpy.management.Project(
                in_dataset=str(source_path),
                out_dataset=str(output_path),
                out_coor_system=target_sr,
            )

            logging.info(
                "Reprojected %s from %s to %s",
                source_path.name,
                source_sr.name,
                target_sr.name,
            )
            success_count += 1

        except arcpy.ExecuteError:
            logging.error(
                "ArcPy failed for %s: %s",
                source_path.name,
                arcpy.GetMessages(2),
            )
            issue_count += 1
        except Exception:
            logging.exception("Failed to process %s", source_path.name)
            issue_count += 1

    return success_count, issue_count


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Batch reproject shapefiles with ArcPy."
    )
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--target-epsg", type=int, required=True)
    return parser.parse_args()


def main() -> int:
    configure_logging()
    args = parse_args()

    try:
        succeeded, issues = reproject_shapefiles(
            args.input_dir,
            args.output_dir,
            args.target_epsg,
        )
    except (NotADirectoryError, ValueError) as error:
        logging.error("%s", error)
        return 2

    logging.info("Finished. Successful: %s | Skipped/failed: %s", succeeded, issues)
    return 0 if issues == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
