import shutil
import subprocess
from pathlib import Path


if "custom" not in globals():
    try:
        from mage_ai.data_preparation.decorators import custom
    except ImportError:
        custom = lambda func: func


@custom
def run_fastqc(config, *args, **kwargs):
    results_dir = Path(config["results_dir"])
    logs_dir = Path(config["logs_dir"])
    results_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / "mage_fastqc.log"
    fastq1 = Path(config["fastq1"])
    fastq2 = Path(config["fastq2"])

    if shutil.which("fastqc") and fastq1.exists() and fastq2.exists():
        with log_file.open("w") as log:
            subprocess.run(
                ["fastqc", str(fastq1), str(fastq2), "--outdir", str(results_dir)],
                check=True,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
        config["fastqc_status"] = "finished"
    else:
        log_file.write_text(
            "FastQC skipped in demo mode: install fastqc and download FASTQ files for a real run.\n"
        )
        config["fastqc_status"] = "skipped_demo_mode"
    return config
