from __future__ import annotations

import typer

from djinni.output import format_enum_list, format_enum_types

app = typer.Typer(name="enums", help="List reference enum values")

JOBS_ENUMS = [
    "recruiters",
    "categories",
    "remote-types",
    "domains",
    "countries",
    "cities",
    "relocations",
    "accept-regions",
    "experiences",
    "english-levels",
    "company-types",
    "acceptable-salary-deviations",
    "acceptable-exp-years-deviations",
    "acceptable-eng-level-deviations",
    "answer-types",
]

ALL_ENUMS = JOBS_ENUMS


@app.command("types")
def list_types(ctx: typer.Context) -> None:
    """List available enum types."""
    typer.echo(format_enum_types(ALL_ENUMS))


@app.command("list")
def list_enum(
    ctx: typer.Context,
    enum_type: str = typer.Argument(help="Enum type (use 'enums types' to see available)"),
) -> None:
    """List values for a given enum type."""
    client = ctx.obj
    if enum_type not in ALL_ENUMS:
        typer.echo(
            f"Error: Unknown enum type '{enum_type}'. Use 'djinni enums types' to see available.",
            err=True,
        )
        raise typer.Exit(5)
    path = f"jobs/enums/{enum_type}"
    data = client.get(path)
    typer.echo(format_enum_list(data))
