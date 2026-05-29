from pathlib import Path

import pytest

from scripts.parse_flagstat import parse_flagstat_text, quality_status


FIXTURES = Path(__file__).parent / "fixtures"


def test_parse_mapped_percent_from_samtools_flagstat() -> None:
    text = (FIXTURES / "flagstat_ok.txt").read_text()

    assert parse_flagstat_text(text) == pytest.approx(99.83)


def test_quality_status_uses_strict_more_than_90_threshold() -> None:
    assert quality_status(99.83) == "OK"
    assert quality_status(90.00) == "not OK"
    assert quality_status(87.00) == "not OK"


def test_parse_rejects_flagstat_without_mapped_percent() -> None:
    with pytest.raises(ValueError, match="mapped"):
        parse_flagstat_text("100 + 0 in total\n")
