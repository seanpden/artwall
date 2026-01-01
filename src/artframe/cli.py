from dataclasses import dataclass
import click
from pathlib import Path
from artframe import lib


@dataclass(frozen=True)
class ScreenSize:
    width: int
    height: int

    @staticmethod
    def from_string(s: str) -> "ScreenSize":
        return ScreenSize(int(s.split("x")[0]), int(s.split("x")[1]))

    @staticmethod
    def default() -> "ScreenSize":
        return ScreenSize(3440, 1440)


@dataclass(frozen=True)
class WallpaperRequest:
    input_path: Path
    output_path: Path
    background_color: int
    screen_size: ScreenSize
    shadow_color: int | None
    verbose: bool

    @staticmethod
    def from_cli_args(
        input_path: Path,
        output: Path | None,
        background: int,
        screen_size: str | None,
        shadow: int | None,
        verbose: bool,
    ) -> "WallpaperRequest":
        parsed_screen_size = (
            ScreenSize.from_string(screen_size) if screen_size else ScreenSize.default()
        )
        output_path = (
            output
            if output
            else input_path.with_stem(f"{input_path.stem}-wallpaper.png")
        )

        return WallpaperRequest(
            input_path,
            output_path=output_path,
            background_color=background,
            screen_size=parsed_screen_size,
            shadow_color=shadow,
            verbose=verbose,
        )


def create_wallpaper_wrapper(req: WallpaperRequest):
    return lib.create_wallpaper(req.input_path, req.output_path)


@click.command()
@click.argument(
    "input_path",
    type=click.Path(exists=True, path_type=Path),
)
@click.option(
    "-o", "--output", type=click.Path(path_type=Path), help="Output file path"
)
@click.option("-bg", "--background", type=click.INT, help="Background color value")
@click.option("-sh", "--shadow", type=click.INT, help="Shadow color value")
@click.option(
    "-ss", "--screen-size", type=click.STRING, help="Screen size (e.g. 1920x1080)"
)
@click.option(
    "-v", "--verbose", default=False, is_flag=True, help="Enable verbose output"
)
def cli(
    input_path: Path,
    output: Path,
    background: int,
    shadow: int,
    screen_size: str,
    verbose: bool,
):
    wp_req = WallpaperRequest.from_cli_args(
        input_path=input_path,
        output=output,
        background=background,
        screen_size=screen_size,
        shadow=shadow,
        verbose=verbose,
    )
    if verbose:
        click.echo("Request object created:")
        click.echo(wp_req)
    output_path = create_wallpaper_wrapper(wp_req)
    click.echo(f"Wallpaper created at: {output_path}")


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
