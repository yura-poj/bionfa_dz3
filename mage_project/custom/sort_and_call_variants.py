import shutil
import subprocess
from pathlib import Path


if "custom" not in globals():
    try:
        from mage_ai.data_preparation.decorators import custom
    except ImportError:
        custom = lambda func: func


@custom
def sort_and_call_variants(config, *args, **kwargs):
    logs_dir = Path(config["logs_dir"])
    results_dir = Path(config["results_dir"])
    work_dir = Path(config["work_dir"])
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / "mage_variant_calling.log"

    if config["status"] != "OK":
        log_file.write_text("Variant calling skipped: mapping quality is not OK.\n")
        config["variant_status"] = "skipped_not_ok"
        return config

    bam = Path(config.get("bam") or "")
    reference = Path(config["reference"])
    if not (bam.exists() and reference.exists() and shutil.which("samtools")):
        log_file.write_text(
            "Variant calling skipped in demo mode: real BAM/reference/samtools are not available.\n"
        )
        config["variant_status"] = "skipped_demo_mode"
        return config

    sorted_bam = work_dir / f"{config['sample']}.sorted.bam"
    with log_file.open("w") as log:
        subprocess.run(["samtools", "sort", str(bam), "-o", str(sorted_bam)], check=True, stdout=log, stderr=subprocess.STDOUT)
        subprocess.run(["samtools", "index", str(sorted_bam)], check=True, stdout=log, stderr=subprocess.STDOUT)
        config["sorted_bam"] = str(sorted_bam)
        if shutil.which("freebayes"):
            vcf = results_dir / f"{config['sample']}.vcf"
            with vcf.open("w") as out:
                subprocess.run(["freebayes", "-f", str(reference), str(sorted_bam)], check=True, stdout=out, stderr=log)
            config["vcf"] = str(vcf)
            config["variant_status"] = "finished"
        else:
            config["variant_status"] = "sorted_bam_created_freebayes_missing"
    return config
