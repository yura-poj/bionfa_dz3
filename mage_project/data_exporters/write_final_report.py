from pathlib import Path


if "data_exporter" not in globals():
    try:
        from mage_ai.data_preparation.decorators import data_exporter
    except ImportError:
        data_exporter = lambda func: func


@data_exporter
def write_final_report(config, *args, **kwargs):
    report = Path(config["results_dir"]) / "mage_pipeline_result.txt"
    report.write_text(
        "\n".join(
            [
                "Mage pipeline: mapping_quality",
                f"Sample: {config['sample']}",
                f"Mapped reads: {config['mapped_percent']:.2f}%",
                f"Status: {config['status']}",
                f"Variant calling: {config.get('variant_status', 'unknown')}",
                f"Flagstat: {config['flagstat']}",
                f"Mapping quality file: {config['mapping_quality_result']}",
                "",
            ]
        )
    )
    print(report.read_text())
    return str(report)
