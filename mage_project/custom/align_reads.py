import shutil
import subprocess
from pathlib import Path


if "custom" not in globals():
    try:
        from mage_ai.data_preparation.decorators import custom
    except ImportError:
        custom = lambda func: func


def _has_real_inputs(config):
    return all(
        [
            shutil.which("bwa"),
            shutil.which("samtools"),
            Path(config["fastq1"]).exists(),
            Path(config["fastq2"]).exists(),
            Path(config["reference"]).exists(),
        ]
    )


@custom
def align_reads(config, *args, **kwargs):
    sample = config["sample"]
    work_dir = Path(config["work_dir"])
    results_dir = Path(config["results_dir"])
    logs_dir = Path(config["logs_dir"])
    work_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)
    flagstat = results_dir / "samtools_flagstat.txt"
    log_file = logs_dir / "mage_alignment.log"

    if _has_real_inputs(config):
        reference = Path(config["reference"])
        sam = work_dir / f"{sample}.sam"
        bam = work_dir / f"{sample}.bam"
        with log_file.open("w") as log:
            if not Path(f"{reference}.bwt").exists():
                subprocess.run(["bwa", "index", str(reference)], check=True, stdout=log, stderr=subprocess.STDOUT)
            with sam.open("w") as sam_out:
                subprocess.run(
                    ["bwa", "mem", str(reference), config["fastq1"], config["fastq2"]],
                    check=True,
                    stdout=sam_out,
                    stderr=log,
                )
            subprocess.run(["samtools", "view", "-bS", str(sam), "-o", str(bam)], check=True, stdout=log, stderr=subprocess.STDOUT)
            subprocess.run(["samtools", "index", str(bam)], check=True, stdout=log, stderr=subprocess.STDOUT)
            with flagstat.open("w") as out:
                subprocess.run(["samtools", "flagstat", str(bam)], check=True, stdout=out, stderr=log)
        config["bam"] = str(bam)
        config["alignment_status"] = "real_run"
    else:
        shutil.copyfile(config["fixture_flagstat"], flagstat)
        log_file.write_text(
            "Alignment skipped in demo mode: copied tests/fixtures/flagstat_ok.txt to results/samtools_flagstat.txt.\n"
        )
        config["bam"] = ""
        config["alignment_status"] = "demo_fixture"

    config["flagstat"] = str(flagstat)
    return config
