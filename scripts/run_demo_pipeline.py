#!/usr/bin/env python3
"""Run Mage blocks locally for a lightweight demonstration."""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mage_project.custom.align_reads import align_reads
from mage_project.custom.run_fastqc import run_fastqc
from mage_project.custom.sort_and_call_variants import sort_and_call_variants
from mage_project.data_exporters.write_final_report import write_final_report
from mage_project.data_loaders.load_mapping_inputs import load_mapping_inputs
from mage_project.transformers.parse_mapping_quality import parse_mapping_quality


def main() -> int:
    inputs = load_mapping_inputs()
    fastqc_state = run_fastqc(inputs)
    mapping_state = align_reads(fastqc_state)
    quality_state = parse_mapping_quality(mapping_state)
    variant_state = sort_and_call_variants(quality_state)
    report_path = write_final_report(variant_state)
    print(f"Demo pipeline finished: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
