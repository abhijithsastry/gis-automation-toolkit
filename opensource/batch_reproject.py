"""Batch reproject shapefiles using GeoPandas.

Example:
    python opensource/batch_reproject.py --input-dir ./input \
        --output-dir ./output --target-epsg 4326

Requires the packages listed in requirements.txt.
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import geopandas as gpd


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
    """Reproject every .shp file in input_dir to target_epsg.

    Returns:
        A tuple of (successful_count, skipped_or_failed_count).
    """
    if not input_dir.is_dir():
        raise NotADirectoryError(f"Input directory does not exist: {input_dir}")
    if target_epsg <= 0:
        raise ValueError("target_epsg must be a positive EPSG code")

    output_dir.mkdir(parents=True, exist_ok=True)
    shapefiles = sorted(input_dir.glob("*.shp"))

    if not shapefiles:
        logging.warning("No shapefiles found in %s", input_dir)
        return 0, 0

    success_count = 0
    issue_count = 0

    for source_path in shapefiles:
        output_path = output_dir / source_path.name
        try:
            layer = gpd.read_file(source_path)

            if layer.empty:
                logging.warning("Skipping empty dataset: %s", source_path.name)
                issue_count += 1
                continue

            if layer.crs is None:
                logging.warning(
                    "Skipping dataset with undefined source CRS: %s",
                    source_path.name,
                )
                issue_count += 1
                continue

            projected = layer.to_crs(epsg=target_epsg)
            projected.to_file(output_path, driver="ESRI Shapefile")

            logging.info(
                "Reprojected %s from %s to EPSG:%s",
                source_path.name,
                layer.crs,
                target_epsg,
            )
            success_count += 1

        except Exception:
            logging.exception("Failed to process %s", source_path.name)
            issue_count += 1

    return success_count, issue_count


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Batch reproject shapefiles with GeoPandas."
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
