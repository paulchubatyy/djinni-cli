from __future__ import annotations

from typing import Any


def _val(v: Any) -> str:
    if v is None or v == "":
        return "-"
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, list):
        return ", ".join(str(x) for x in v) if v else "-"
    return str(v)


def _salary_range(data: dict, min_key: str = "salary_min", max_key: str = "salary_max") -> str:
    lo = data.get(min_key)
    hi = data.get(max_key)
    if lo and hi:
        return f"${lo}-${hi}"
    if lo:
        return f"from ${lo}"
    if hi:
        return f"up to ${hi}"
    return "-"


# --- Jobs ---


def format_job_list(items: list[dict], total: int | None = None) -> str:
    lines = []
    if total is not None:
        lines.append(f"**{total} jobs total**\n")
    lines.append("| ID | Position | Status | Recruiter | Salary | Remote |")
    lines.append("|---:|----------|--------|-----------|--------|--------|")
    for j in items:
        lines.append(
            f"| {j.get('id', '-')} "
            f"| {_val(j.get('position'))} "
            f"| {_val(j.get('status'))} "
            f"| {_val(j.get('recruiter'))} "
            f"| {_salary_range(j)} "
            f"| {_val(j.get('remote_type'))} |"
        )
    return "\n".join(lines)


def format_job(j: dict) -> str:
    lines = [
        f"# {_val(j.get('position'))} (ID: {j.get('id')})",
        "",
        f"- **Status:** {_val(j.get('status'))}",
        f"- **Recruiter:** {_val(j.get('recruiter'))}",
        f"- **Domain:** {_val(j.get('domain'))}",
        f"- **Salary:** {_salary_range(j)}",
        f"- **Public salary:** {_salary_range(j, 'public_salary_min', 'public_salary_max')}",
        f"- **Experience:** {_val(j.get('experience_years'))} years",
        f"- **English level:** {_val(j.get('english_level'))}",
        f"- **Location:** {_val(j.get('location'))}",
        f"- **Country:** {_val(j.get('country'))}",
        f"- **Remote:** {_val(j.get('remote_type'))}",
        f"- **Relocate:** {_val(j.get('relocate_type'))}",
        f"- **Accept region:** {_val(j.get('accept_region'))}",
        f"- **Company:** {_val(j.get('company_name'))} ({_val(j.get('company_type'))})",
        f"- **Part-time:** {_val(j.get('is_parttime'))}",
        f"- **Has test:** {_val(j.get('has_test'))}",
        f"- **Requires cover letter:** {_val(j.get('requires_cover_letter'))}",
        f"- **Ukraine only:** {_val(j.get('is_ukraine_only'))}",
        f"- **Primary keyword:** {_val(j.get('primary_keyword'))}",
        f"- **Secondary keyword:** {_val(j.get('secondary_keyword'))}",
        f"- **Sign-on bonus:** {_val(j.get('signon_bonus'))}",
        f"- **Public URL:** {_val(j.get('public_url'))}",
    ]
    desc = j.get("long_description", "")
    if desc:
        lines.extend(["", "## Description", "", desc])
    return "\n".join(lines)


# --- Candidates ---


def format_candidate_list(items: list[dict], total: int | None = None) -> str:
    lines = []
    if total is not None:
        lines.append(f"**{total} candidates total**\n")
    lines.append(
        "| App ID | Name | Position | Category | Salary | Exp | English | Action | Applied |"
    )
    lines.append(
        "|-------:|------|----------|----------|--------|-----|---------|--------|---------|"
    )
    for c in items:
        lines.append(
            f"| {c.get('application_id', '-')} "
            f"| {_val(c.get('name'))} "
            f"| {_val(c.get('position'))} "
            f"| {_val(c.get('auto_category'))} "
            f"| {_salary_range(c)} "
            f"| {_val(c.get('experience_years'))} "
            f"| {_val(c.get('english_level'))} "
            f"| {_val(c.get('action_type'))} "
            f"| {_val(c.get('applied_at'))} |"
        )
    return "\n".join(lines)


def format_candidate(c: dict) -> str:
    lines = [
        f"# {_val(c.get('name'))} (App ID: {c.get('application_id')})",
        "",
        "## Profile",
        f"- **Position:** {_val(c.get('position'))}",
        f"- **Category:** {_val(c.get('auto_category'))}",
        f"- **Experience:** {_val(c.get('experience_years'))} years "
        f"({_val(c.get('experience_level'))})",
        f"- **English:** {_val(c.get('english_level'))}",
        f"- **Skills:** {_val(c.get('skills'))}",
        f"- **Salary:** {_salary_range(c)}",
        f"- **Hourly rate:** {_val(c.get('salary_hour'))}",
        f"- **Employment:** {_val(c.get('employment'))}",
        f"- **Location:** {_val(c.get('city'))}, {_val(c.get('country_code'))}",
        "",
        "## Contact",
        f"- **Email:** {_val(c.get('email'))}",
        f"- **Phone:** {_val(c.get('phone'))}",
        f"- **Telegram:** {_val(c.get('telegram'))}",
        f"- **WhatsApp:** {_val(c.get('whatsapp'))}",
        f"- **Preferred:** {_val(c.get('preferred_comm'))}",
        f"- **Shared contacts:** {_val(c.get('shared_contacts'))}",
        "",
        "## Links",
        f"- **CV:** {_val(c.get('cv_url'))}",
        f"- **Profile:** {_val(c.get('public_profile_url'))}",
        f"- **GitHub:** {_val(c.get('github'))}",
        f"- **LinkedIn:** {_val(c.get('linkedin'))}",
        f"- **Portfolio:** {_val(c.get('portfolio'))}",
        "",
        "## Application",
        f"- **Job ID:** {_val(c.get('job_id'))}",
        f"- **Action:** {_val(c.get('action_type'))}",
        f"- **Applied at:** {_val(c.get('applied_at'))}",
        f"- **Viewed:** {_val(c.get('is_viewed'))}",
        f"- **Rejected:** {_val(c.get('rejected'))}",
        f"- **Rejected by candidate:** {_val(c.get('rejected_by_candidate'))}",
        f"- **Recruiter:** {_val(c.get('recruiter'))}",
        f"- **Salary applied:** {_val(c.get('salary_applied'))}",
    ]
    for section_key, section_title in [
        ("looking_for", "Looking For"),
        ("highlights", "Highlights"),
        ("moreinfo", "More Info"),
        ("cover_letter", "Cover Letter"),
    ]:
        text = c.get(section_key)
        if text:
            lines.extend(["", f"## {section_title}", "", text])
    return "\n".join(lines)


# --- Enums ---


def format_enum_list(items: list[dict]) -> str:
    lines = []
    for e in items:
        lines.append(f"- **{_val(e.get('value'))}** — {_val(e.get('title'))}")
    return "\n".join(lines) if lines else "No values found."


def format_enum_types(types: list[str]) -> str:
    lines = ["Available enum types:", ""]
    for t in types:
        lines.append(f"- `{t}`")
    return "\n".join(lines)
