from pathlib import Path


SCRIPT = Path("scripts/run_mapping_quality.sh")
MAGE_ALIGN_BLOCK = Path("mage_project/custom/align_reads.py")


def test_unsorted_bam_is_not_indexed_before_flagstat() -> None:
    lines = SCRIPT.read_text().splitlines()
    view_line = next(i for i, line in enumerate(lines) if "samtools view" in line and "-o" in line)
    flagstat_line = next(i for i, line in enumerate(lines) if "samtools flagstat" in line)

    between_view_and_flagstat = lines[view_line + 1 : flagstat_line]

    assert not any("samtools index" in line for line in between_view_and_flagstat)


def test_mage_align_block_does_not_index_unsorted_bam_before_flagstat() -> None:
    lines = MAGE_ALIGN_BLOCK.read_text().splitlines()
    view_line = next(i for i, line in enumerate(lines) if '"view"' in line and '"-bS"' in line)
    flagstat_line = next(i for i, line in enumerate(lines) if '"flagstat"' in line)

    between_view_and_flagstat = lines[view_line + 1 : flagstat_line]

    assert not any('"index"' in line for line in between_view_and_flagstat)


def test_fastqc_reports_are_not_reprefixed_on_rerun() -> None:
    text = SCRIPT.read_text()

    assert '[[ "$base" == "${SAMPLE}_"* ]] && continue' in text
