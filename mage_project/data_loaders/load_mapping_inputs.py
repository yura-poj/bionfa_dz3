import os
from pathlib import Path


if "data_loader" not in globals():
    try:
        from mage_ai.data_preparation.decorators import data_loader
    except ImportError:
        data_loader = lambda func: func


@data_loader
def load_mapping_inputs(*args, **kwargs):
    try:
        default_root = Path(__file__).resolve().parents[2]
    except NameError:
        cwd = Path.cwd().resolve()
        default_root = cwd.parent if cwd.name == "mage_project" else cwd
    root = Path(os.environ.get("BIOINFA_DZ3_ROOT", str(default_root))).resolve()
    sample = os.environ.get("SAMPLE", "SRR001666")
    return {
        "root": str(root),
        "sample": sample,
        "fastq1": os.environ.get("FASTQ1", str(root / "data/raw/SRR001666_1.fastq.gz")),
        "fastq2": os.environ.get("FASTQ2", str(root / "data/raw/SRR001666_2.fastq.gz")),
        "reference": os.environ.get("REFERENCE", str(root / "data/reference/ecoli_k12_mg1655.fna")),
        "threshold": float(os.environ.get("THRESHOLD", "90")),
        "work_dir": str(root / "data/work"),
        "results_dir": str(root / "results"),
        "logs_dir": str(root / "logs"),
        "fixture_flagstat": str(root / "tests/fixtures/flagstat_ok.txt"),
    }
