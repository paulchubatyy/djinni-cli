from __future__ import annotations

import typer

from djinni.client import DjinniAPIError, DjinniClient, _exit_code_for
from djinni.commands.candidates import app as candidates_app
from djinni.commands.enums import app as enums_app
from djinni.commands.jobs import app as jobs_app
from djinni.config import DjinniConfig

app = typer.Typer(
    name="djinni",
    help="CLI for the Djinni.co recruitment API v2",
    no_args_is_help=True,
)
app.add_typer(jobs_app, name="jobs")
app.add_typer(candidates_app, name="candidates")
app.add_typer(enums_app, name="enums")


@app.callback()
def main_callback(
    ctx: typer.Context,
    api_key: str | None = typer.Option(
        None, "--api-key", "-k", envvar="DJINNI_API_KEY", help="API key"
    ),
    base_url: str | None = typer.Option(None, "--base-url", help="API base URL"),
) -> None:
    config = DjinniConfig.load(api_key=api_key, base_url=base_url)
    ctx.obj = DjinniClient(config)


def main() -> None:
    try:
        app()
    except DjinniAPIError as e:
        typer.echo(f"Error: {e.message}", err=True)
        raise SystemExit(_exit_code_for(e.status_code)) from None


if __name__ == "__main__":
    main()
