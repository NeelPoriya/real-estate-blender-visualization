"""Validate evidence links and animated footprints, then optionally export a flat review sheet."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

from shapely import Polygon, STRtree


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def display_polygon(layout, pointer):
    prefix = "assets/maps/layout.json#/"
    if not pointer.startswith(prefix):
        raise ValueError(f"Unknown display layer: {pointer}")
    node = layout
    for key in pointer[len(prefix):].split("/"):
        node = node[key.replace("~1", "/").replace("~0", "~")]
    polygon = Polygon(node)
    if not polygon.is_valid or not polygon.area:
        raise ValueError(f"Invalid display polygon: {pointer}")
    return polygon


def check(root):
    plots = root / "research/plot_information"
    sites = read(plots / "sites.json")
    buildings = read(plots / "buildings.json")
    layout = read(root / "assets/maps/layout.json")
    with (root / "documentation/frame_index.csv").open(encoding="utf-8") as stream:
        frames = list(csv.DictReader(stream))
    if not frames or not sites or any(int(r["frame"]) != i for i, r in enumerate(frames)):
        raise ValueError("Missing sites or discontinuous reference clock")

    polygons = {}
    for key, site in sites.items():
        i = site["source_frame"]
        if not 0 <= i < len(frames) or not (root / site["reference"]).samefile(
                root / f"reference/extracted_frames/f{i:04d}.png"):
            raise ValueError(f"{key}: check evidence still F{i}")
        if not site["verification"]:
            raise ValueError(f"{key}: missing verification limits")
        if site["verified_owner"] is not None and not site.get("title_source"):
            raise ValueError(f"{key}: ownership needs its own title source")
        if site.get("registration") and not (site.get("registered") and site.get("sources")):
            raise ValueError(f"{key}: registration needs a date and reference")
        if site["centroid_lon_lat"] is not None and not (site.get("osm_way") or site.get("coordinate_source")):
            raise ValueError(f"{key}: unsourced geography, do not geocode a display polygon")
        if site.get("display_geometry"):
            polygons[key] = display_polygon(layout, site["display_geometry"])

    grouped = defaultdict(list)
    shapes = []
    names = set()
    for core in buildings:
        key, name = core["group"], core["object"]
        if name in names or key not in polygons:
            raise ValueError(f"{name}: duplicate object or missing display site")
        names.add(name)
        if core["reference_frame"] != sites[key]["source_frame"]:
            raise ValueError(f"{name}: reference does not match site")
        start, duration = core["rise_frame"], core["rise_frames"]
        if not 0 <= start < start + duration < len(frames) or core["illustrative_height_m"] <= 0:
            raise ValueError(f"{name}: invalid height or rise interval")
        pad = layout["sites"][key].get("pad_frame", layout["sites"][key]["start"])
        if not 0 <= pad <= start:
            raise ValueError(f"{name}: rise precedes the pad")
        for field in ("teaser_height_keys", "rise_height_keys"):
            if field not in core:
                continue
            times, heights = zip(*core[field], strict=True)
            teaser = field == "teaser_height_keys"
            if (list(times) != sorted(set(times)) or times[0] < 0
                    or not all(0 <= h <= 1 for h in heights)
                    or list(heights) != sorted(heights, reverse=teaser)
                    or (teaser and times[-1] >= pad)
                    or (not teaser and (times[0] != 0 or times[-1] != duration or heights[-1] != 1))):
                raise ValueError(f"{name}: invalid {field}")
        shape = Polygon(core["footprint_local_m"])
        if not shape.is_valid or not shape.area or not polygons[key].covers(shape):
            raise ValueError(f"{name}: invalid footprint or outside display site")
        shapes.append(shape)
        grouped[key].append(core)
    tree = STRtree(shapes)
    for i, shape in enumerate(shapes):
        for j in tree.query(shape, predicate="intersects"):
            if j > i:
                raise ValueError(f"Intersecting cores: {buildings[i]['object']} and {buildings[j]['object']}")

    for key, site in sites.items():
        models = grouped[key]
        heights = [m["illustrative_height_m"] for m in models]
        lon, lat = site["centroid_lon_lat"] or ("", "")
        display = layout["sites"].get(key, {})
        short, long = site.get("approximate_model_dimensions_m") or ("", "")
        yield dict(key=key, sector=site["sector"], reel_name=site.get("reel_name"),
                   source_plot=site.get("source_plot"), source_status=site.get("source_status"),
                   official_plot=site.get("official_plot"), registration=site.get("registration"),
                   registered=site.get("registered"), promoter=site.get("promoter"),
                   verified_owner=site["verified_owner"], title_source=site.get("title_source"),
                   osm_way=site.get("osm_way"), osm_name=site.get("osm_name"),
                   centroid_lon=lon, centroid_lat=lat, coordinate_source=site.get("coordinate_source"),
                   display_geometry=site.get("display_geometry"), display_area_m2=site.get("display_area_m2"),
                   display_short_m=short, display_long_m=long,
                   main_pad_frame=display.get("pad_frame", display.get("start")),
                   first_rise_frame=min((m["rise_frame"] for m in models), default=None),
                   last_settle_frame=max((m["rise_frame"]+m["rise_frames"] for m in models), default=None),
                   modeled_cores=len(models), styles="; ".join(sorted({m["style"] for m in models})),
                   min_model_m=min(heights, default=None), max_model_m=max(heights, default=None),
                   source_frame=site["source_frame"], reference=site["reference"],
                   evidence=site.get("evidence"), limits=site["verification"],
                   sources=" | ".join(site.get("sources", [])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--csv", type=Path, help="Write the review sheet after all checks pass")
    args = parser.parse_args()
    rows = list(check(args.project))
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
    print(f"{len(rows)} sites; {sum(r['modeled_cores'] for r in rows)} non-intersecting cores; "
          f"{sum(r['verified_owner'] is None for r in rows)} owners unknown. Not a title check.")
