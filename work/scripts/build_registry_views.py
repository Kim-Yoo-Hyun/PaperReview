#!/usr/bin/env python3
"""Build compact registry views without introducing extra paper sources.

The manifest remains canonical.  This script only derives one combined
resource view from the manifest and existing cue catalogs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "work" / "sources" / "papers.json"
BENCHMARK_CATALOG = ROOT / "work" / "sources" / "benchmark_catalog.json"
METRIC_CATALOG = ROOT / "work" / "sources" / "metric_catalog.json"
RESOURCES = ROOT / "work" / "sources" / "resources.json"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def compact_hash(value: str) -> str:
    return hashlib.sha1(value.encode("utf-8")).hexdigest()[:12]


def build_resources(papers: list[dict]) -> dict:
    entries: list[dict] = []

    for path, resource_type, source_catalog in (
        (BENCHMARK_CATALOG, "benchmark_or_dataset", "benchmark_catalog.json"),
        (METRIC_CATALOG, "metric", "metric_catalog.json"),
    ):
        if not path.exists():
            continue
        catalog = load_json(path)
        for item in catalog.get("entries", []):
            if resource_type == "benchmark_or_dataset":
                resource_id = item.get("benchmark_id")
            else:
                resource_id = item.get("metric_id")
            if not resource_id:
                continue
            entry = {
                "resource_id": resource_id,
                "resource_type": resource_type,
                "name": item.get("name", resource_id),
                "aliases": item.get("aliases", []),
                "family": item.get("family"),
                "paper_references": item.get("paper_references", []),
                "evidence": "cue_only",
                "source_catalog": source_catalog,
            }
            if resource_type == "metric":
                entry["default_direction"] = item.get("default_direction")
            entries.append(entry)

    code_by_url: dict[str, dict] = {}
    for paper in papers:
        sources = paper.get("sources") or {}
        artifact = paper.get("artifacts") or {}
        source = sources.get("code") or sources.get("project")
        if not isinstance(source, dict) or not source.get("url"):
            continue
        url = source["url"].strip()
        key = url.casefold()
        current = code_by_url.setdefault(
            key,
            {
                "resource_id": f"code:{compact_hash(url)}",
                "resource_type": "code_or_project",
                "name": url.rstrip("/").rsplit("/", 1)[-1] or url,
                "url": url,
                "paper_ids": [],
                "availability": set(),
                "verified_on": [],
                "evidence": "manifest_link",
            },
        )
        if paper["paper_id"] not in current["paper_ids"]:
            current["paper_ids"].append(paper["paper_id"])
        current["availability"].add(artifact.get("code_status", "not_identified"))
        link_dates = (source.get("verified_on"), (paper.get("provenance") or {}).get("metadata_checked_on"))
        current["verified_on"].extend(date_checked for date_checked in link_dates if date_checked)

    for entry in code_by_url.values():
        availability = entry.pop("availability")
        entry["availability"] = (
            "released"
            if "released" in availability
            else "project_only"
            if "project_only" in availability
            else "not_released"
            if "not_released" in availability
            else "not_identified"
        )
        dates = sorted(set(entry.pop("verified_on")))
        entry["verified_on"] = dates[-1] if dates else None
        entries.append(entry)

    entries.sort(key=lambda item: item["resource_id"])
    return {
        "schema_version": "1.0",
        "generated_on": str(date.today()),
        "source_of_truth": "work/sources/papers.json plus benchmark_catalog.json and metric_catalog.json",
        "evidence_policy": "benchmark/metric references remain cue_only; code_or_project entries record linked manifest URLs and do not prove reproducibility.",
        "entries": entries,
    }


def build(apply: bool) -> dict:
    papers = load_json(MANIFEST)
    resources = build_resources(papers)
    result = {
        "mode": "apply" if apply else "dry-run",
        "papers": len(papers),
        "resources": len(resources["entries"]),
        "relations": sum(len(paper.get("relations", [])) for paper in papers),
    }
    if not apply:
        return result
    RESOURCES.write_text(json.dumps(resources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="write the combined resource catalog")
    args = parser.parse_args()
    print(json.dumps(build(args.apply), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
