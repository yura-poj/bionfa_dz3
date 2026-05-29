#!/usr/bin/env python3
"""Render a simple SVG DAG from Mage pipeline metadata.yaml."""

from __future__ import annotations

import html
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "mage_project" / "pipelines" / "mapping_quality" / "metadata.yaml"
OUTPUT = ROOT / "visualizations" / "mapping_quality_pipeline.svg"


def parse_blocks(metadata: str) -> list[dict[str, object]]:
    blocks: list[dict[str, object]] = []
    current: dict[str, object] | None = None
    for line in metadata.splitlines():
        stripped = line.strip()
        if stripped.startswith("- uuid:"):
            current = {"uuid": stripped.split(":", 1)[1].strip(), "upstream": []}
            blocks.append(current)
        elif current is not None and stripped.startswith("upstream_blocks:"):
            current["upstream"] = re.findall(r"[A-Za-z0-9_]+", stripped.split(":", 1)[1])
    return blocks


def render_svg(blocks: list[dict[str, object]]) -> str:
    width = 1280
    height = 150 + 120 * len(blocks)
    box_w = 330
    box_h = 54
    x = 475
    y0 = 60
    gap = 120
    positions = {str(block["uuid"]): (x, y0 + i * gap) for i, block in enumerate(blocks)}

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        "<defs>",
        '<marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto" markerUnits="strokeWidth">',
        '<path d="M0,0 L0,6 L9,3 z" fill="#334155" />',
        "</marker>",
        "</defs>",
        '<rect width="100%" height="100%" fill="#f8fafc"/>',
        '<text x="640" y="32" text-anchor="middle" font-family="Arial" font-size="22" font-weight="700" fill="#0f172a">Mage DAG: mapping_quality</text>',
    ]
    for block in blocks:
        target = str(block["uuid"])
        tx, ty = positions[target]
        for source in block["upstream"]:
            if source not in positions:
                continue
            sx, sy = positions[source]
            parts.append(
                f'<line x1="{sx + box_w / 2}" y1="{sy + box_h}" x2="{tx + box_w / 2}" y2="{ty - 8}" '
                'stroke="#334155" stroke-width="2.2" marker-end="url(#arrow)"/>'
            )
    for block in blocks:
        uuid = str(block["uuid"])
        bx, by = positions[uuid]
        label = html.escape(uuid.replace("_", " "))
        parts.extend(
            [
                f'<rect x="{bx}" y="{by}" width="{box_w}" height="{box_h}" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>',
                f'<text x="{bx + box_w / 2}" y="{by + 34}" text-anchor="middle" font-family="Arial" font-size="16" fill="#0f172a">{label}</text>',
            ]
        )
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    blocks = parse_blocks(METADATA.read_text())
    OUTPUT.write_text(render_svg(blocks))
    print(OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
