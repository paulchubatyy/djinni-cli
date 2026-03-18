from __future__ import annotations

import typer

from djinni.output import format_job, format_job_list

app = typer.Typer(name="jobs", help="Manage job postings")


@app.command("list")
def list_jobs(
    ctx: typer.Context,
    offset: int = typer.Option(0, help="Number of items to skip"),
    limit: int = typer.Option(100, help="Max items to return (max 100)"),
    is_online: bool | None = typer.Option(
        None, "--is-online/--not-online", help="Filter by active/inactive"
    ),
    recruiter: str | None = typer.Option(None, help="Filter by recruiter email"),
    position: str | None = typer.Option(
        None, help="Filter by position (case-insensitive partial match)"
    ),
    order_by: str = typer.Option("id", help="Field to order by"),
    all_pages: bool = typer.Option(False, "--all", help="Auto-paginate to fetch all results"),
) -> None:
    """List all job postings."""
    client = ctx.obj
    params = dict(is_online=is_online, recruiter=recruiter, position=position, order_by=order_by)
    if all_pages:
        items = client.paginate_all("jobs/", **params)
        typer.echo(format_job_list(items, total=len(items)))
    else:
        data = client.get("jobs/", offset=offset, limit=limit, **params)
        typer.echo(format_job_list(data.get("items", []), total=data.get("total")))


@app.command("get")
def get_job(
    ctx: typer.Context,
    job_id: int = typer.Argument(help="Job ID"),
) -> None:
    """Get details of a specific job posting."""
    client = ctx.obj
    data = client.get(f"jobs/{job_id}")
    typer.echo(format_job(data))


@app.command("create")
def create_job(
    ctx: typer.Context,
    recruiter: str = typer.Option(..., help="Recruiter email address"),
    position: str = typer.Option(..., help="Job position title"),
    long_description: str = typer.Option(..., help="Full job description"),
    domain: str = typer.Option(..., help="Job domain/category"),
    status: str = typer.Option("active", help="Job status: active or inactive"),
    salary_min: int | None = typer.Option(None, help="Minimum salary (USD/month)"),
    salary_max: int | None = typer.Option(None, help="Maximum salary (USD/month)"),
    public_salary_min: int | None = typer.Option(None, help="Public minimum salary"),
    public_salary_max: int | None = typer.Option(None, help="Public maximum salary"),
    experience_years: float | None = typer.Option(None, help="Required experience in years"),
    english_level: str | None = typer.Option(None, help="Required English level"),
    company_name: str | None = typer.Option(None, help="Company name"),
    company_type: str | None = typer.Option(None, help="Company type"),
    remote_type: str | None = typer.Option(None, help="Remote work type"),
    relocate_type: str | None = typer.Option(None, help="Relocation type"),
    accept_region: str | None = typer.Option(None, help="Accepted region"),
    location: str | None = typer.Option(None, help="Job location"),
    country: str | None = typer.Option(None, help="Country"),
    primary_keyword: str | None = typer.Option(None, help="Primary keyword"),
    secondary_keyword: str | None = typer.Option(None, help="Secondary keyword"),
    signon_bonus: int | None = typer.Option(None, help="Sign-on bonus amount"),
    is_parttime: bool = typer.Option(False, help="Part-time position"),
    has_test: bool = typer.Option(False, help="Has test task"),
    requires_cover_letter: bool = typer.Option(False, help="Requires cover letter"),
    is_ukraine_only: bool = typer.Option(False, help="Ukraine only"),
    is_salary_public: bool = typer.Option(False, help="Show salary publicly"),
    is_eng_level_strict: bool = typer.Option(True, help="Strict English level requirement"),
) -> None:
    """Create a new job posting."""
    client = ctx.obj
    body: dict = {
        "recruiter": recruiter,
        "position": position,
        "long_description": long_description,
        "domain": domain,
        "is_parttime": is_parttime,
        "has_test": has_test,
        "requires_cover_letter": requires_cover_letter,
        "is_ukraine_only": is_ukraine_only,
        "is_salary_public": is_salary_public,
        "is_eng_level_strict": is_eng_level_strict,
    }
    for key, val in [
        ("salary_min", salary_min),
        ("salary_max", salary_max),
        ("public_salary_min", public_salary_min),
        ("public_salary_max", public_salary_max),
        ("experience_years", experience_years),
        ("english_level", english_level),
        ("company_name", company_name),
        ("company_type", company_type),
        ("remote_type", remote_type),
        ("relocate_type", relocate_type),
        ("accept_region", accept_region),
        ("location", location),
        ("country", country),
        ("primary_keyword", primary_keyword),
        ("secondary_keyword", secondary_keyword),
        ("signon_bonus", signon_bonus),
    ]:
        if val is not None:
            body[key] = val
    data = client.post("jobs/", json=body, status=status)
    typer.echo(format_job(data))


@app.command("update")
def update_job(
    ctx: typer.Context,
    job_id: int = typer.Argument(help="Job ID to update"),
    status: str | None = typer.Option(None, help="Job status: active or inactive"),
    position: str | None = typer.Option(None, help="Job position title"),
    long_description: str | None = typer.Option(None, help="Full job description"),
    domain: str | None = typer.Option(None, help="Job domain/category"),
    salary_min: int | None = typer.Option(None, help="Minimum salary (USD/month)"),
    salary_max: int | None = typer.Option(None, help="Maximum salary (USD/month)"),
    public_salary_min: int | None = typer.Option(None, help="Public minimum salary"),
    public_salary_max: int | None = typer.Option(None, help="Public maximum salary"),
    experience_years: float | None = typer.Option(None, help="Required experience in years"),
    english_level: str | None = typer.Option(None, help="Required English level"),
    company_name: str | None = typer.Option(None, help="Company name"),
    company_type: str | None = typer.Option(None, help="Company type"),
    remote_type: str | None = typer.Option(None, help="Remote work type"),
    relocate_type: str | None = typer.Option(None, help="Relocation type"),
    accept_region: str | None = typer.Option(None, help="Accepted region"),
    location: str | None = typer.Option(None, help="Job location"),
    country: str | None = typer.Option(None, help="Country"),
    primary_keyword: str | None = typer.Option(None, help="Primary keyword"),
    secondary_keyword: str | None = typer.Option(None, help="Secondary keyword"),
    signon_bonus: int | None = typer.Option(None, help="Sign-on bonus amount"),
    is_parttime: bool | None = typer.Option(None, help="Part-time position"),
    has_test: bool | None = typer.Option(None, help="Has test task"),
    requires_cover_letter: bool | None = typer.Option(None, help="Requires cover letter"),
    is_ukraine_only: bool | None = typer.Option(None, help="Ukraine only"),
    is_salary_public: bool | None = typer.Option(None, help="Show salary publicly"),
    is_eng_level_strict: bool | None = typer.Option(None, help="Strict English level requirement"),
) -> None:
    """Update an existing job posting."""
    client = ctx.obj
    body: dict = {}
    for key, val in [
        ("position", position),
        ("long_description", long_description),
        ("domain", domain),
        ("salary_min", salary_min),
        ("salary_max", salary_max),
        ("public_salary_min", public_salary_min),
        ("public_salary_max", public_salary_max),
        ("experience_years", experience_years),
        ("english_level", english_level),
        ("company_name", company_name),
        ("company_type", company_type),
        ("remote_type", remote_type),
        ("relocate_type", relocate_type),
        ("accept_region", accept_region),
        ("location", location),
        ("country", country),
        ("primary_keyword", primary_keyword),
        ("secondary_keyword", secondary_keyword),
        ("signon_bonus", signon_bonus),
        ("is_parttime", is_parttime),
        ("has_test", has_test),
        ("requires_cover_letter", requires_cover_letter),
        ("is_ukraine_only", is_ukraine_only),
        ("is_salary_public", is_salary_public),
        ("is_eng_level_strict", is_eng_level_strict),
    ]:
        if val is not None:
            body[key] = val
    if not body and status is None:
        typer.echo("Error: No fields to update. Provide at least one option.", err=True)
        raise typer.Exit(5)
    data = client.put(f"jobs/{job_id}", json=body, status=status)
    typer.echo(format_job(data))


@app.command("delete")
def delete_job(
    ctx: typer.Context,
    job_id: int = typer.Argument(help="Job ID to delete (soft-delete/archive)"),
) -> None:
    """Delete (archive) a job posting."""
    client = ctx.obj
    client.delete(f"jobs/{job_id}")
    typer.echo(f"Job {job_id} deleted.")
