import sys
from pathlib import Path

try:
    ROOT = Path(__file__).resolve().parents[2]
except NameError:
    cwd = Path.cwd().resolve()
    ROOT = cwd.parent if cwd.name == "mage_project" else cwd
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.parse_flagstat import parse_flagstat_text, quality_status


if "transformer" not in globals():
    try:
        from mage_ai.data_preparation.decorators import transformer
    except ImportError:
        transformer = lambda func: func


@transformer
def parse_mapping_quality(config, *args, **kwargs):
    flagstat = Path(config["flagstat"])
    mapped_percent = parse_flagstat_text(flagstat.read_text())
    status = quality_status(mapped_percent, config["threshold"])
    result = Path(config["results_dir"]) / "mapping_quality_result.txt"
    result.write_text(
        "\n".join(
            [
                f"Sample: {config['sample']}",
                f"Mapped reads: {mapped_percent:.2f}%",
                f"Threshold: > {config['threshold']:.2f}%",
                f"Status: {status}",
                f"Alignment source: {config['alignment_status']}",
                "",
            ]
        )
    )
    config["mapped_percent"] = mapped_percent
    config["status"] = status
    config["mapping_quality_result"] = str(result)
    return config
