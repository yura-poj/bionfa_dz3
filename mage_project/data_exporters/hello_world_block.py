from pathlib import Path


if "data_exporter" not in globals():
    try:
        from mage_ai.data_preparation.decorators import data_exporter
    except ImportError:
        data_exporter = lambda func: func


@data_exporter
def hello_world_block(*args, **kwargs):
    output = Path("results/hello_world.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("Hello world from Mage pipeline!\n")
    print(output.read_text().strip())
    return str(output)
