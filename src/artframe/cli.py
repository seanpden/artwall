import click
from pathlib import Path
from artframe import lib


@click.command()
@click.argument(
    "input_path",
    type=click.Path(exists=True, path_type=Path),
)
@click.option(
    "-o", "--output", type=click.Path(path_type=Path), help="Output file path"
)
@click.option("--verbose", default=False, is_flag=True, help="Enable verbose output")
def cli(input_path: Path, output: Path, verbose: bool):
    _ = lib.create_wallpaper(input_path, output)


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
