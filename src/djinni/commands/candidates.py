from __future__ import annotations

import typer

from djinni.output import format_candidate, format_candidate_list

app = typer.Typer(name="candidates", help="View candidates and applications")


@app.command("list")
def list_candidates(
    ctx: typer.Context,
    job_id: int | None = typer.Option(None, help="Filter by job ID (uses job-specific endpoint)"),
    offset: int = typer.Option(0, help="Number of items to skip"),
    limit: int = typer.Option(100, help="Max items to return (max 100)"),
    category: str | None = typer.Option(
        None, help="Filter by category (e.g. 'Python', 'Frontend')"
    ),
    salary_from: int | None = typer.Option(None, help="Min salary expectation (USD/month)"),
    salary_to: int | None = typer.Option(None, help="Max salary expectation (USD/month)"),
    start_date: str | None = typer.Option(None, help="Filter from date (ISO format)"),
    end_date: str | None = typer.Option(None, help="Filter to date (ISO format)"),
    shared_contacts: bool | None = typer.Option(None, help="Filter by shared contacts"),
    action: str | None = typer.Option(None, help="Filter by action: apply or poke"),
    bucket: str | None = typer.Option(None, help="Filter by bucket: inbox or archive"),
    all_pages: bool = typer.Option(False, "--all", help="Auto-paginate to fetch all results"),
) -> None:
    """List candidates across all jobs or for a specific job."""
    client = ctx.obj
    path = f"jobs/{job_id}/candidates" if job_id else "jobs/candidates"
    params = dict(
        category=category,
        salary_from=salary_from,
        salary_to=salary_to,
        start_date=start_date,
        end_date=end_date,
        shared_contacts=shared_contacts,
        action=action,
        bucket=bucket,
    )
    if all_pages:
        items = client.paginate_all(path, **params)
        typer.echo(format_candidate_list(items, total=len(items)))
    else:
        data = client.get(path, offset=offset, limit=limit, **params)
        typer.echo(format_candidate_list(data.get("items", []), total=data.get("total")))


@app.command("get")
def get_candidate(
    ctx: typer.Context,
    application_id: int = typer.Argument(help="Application ID"),
    job_id: int | None = typer.Option(None, help="Job ID (uses job-specific endpoint)"),
) -> None:
    """Get detailed candidate information."""
    client = ctx.obj
    if job_id:
        path = f"jobs/{job_id}/candidates/{application_id}/"
    else:
        path = f"jobs/candidates/{application_id}"
    data = client.get(path)
    typer.echo(format_candidate(data))


@app.command("view")
def view_candidate(
    ctx: typer.Context,
    job_id: int = typer.Argument(help="Job ID"),
    candidate_id: int = typer.Argument(help="Candidate ID"),
) -> None:
    """Mark a candidate application as viewed."""
    client = ctx.obj
    client.post(f"jobs/{job_id}/candidates/{candidate_id}")
    typer.echo(f"Candidate {candidate_id} marked as viewed for job {job_id}.")
