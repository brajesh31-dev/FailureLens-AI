"""Refresh the bounded README status section from repository evidence."""

import json
import os
import re
import subprocess
from pathlib import Path

repo = os.environ["GITHUB_REPOSITORY"]
base = f"https://github.com/{repo}"


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{repo}{path}"]))


def latest_completed(workflow):
    runs = api(f"/actions/workflows/{workflow}/runs?branch=main&status=completed&per_page=1")["workflow_runs"]
    return runs[0] if runs else None


def run_link(run):
    if not run:
        return "No completed run"
    return f'[{run["conclusion"]} ({run["head_sha"][:8]})]({run["html_url"]})'


ci = latest_completed("ci.yml")
if ci:
    jobs = api(f'/actions/runs/{ci["id"]}/jobs?per_page=100')["jobs"]
    results = {
        job["name"]: f'[{job["conclusion"]} ({ci["head_sha"][:8]})]({job["html_url"]})'
        for job in jobs
    }
else:
    results = {}

metadata = api("")
releases = api("/releases?per_page=1")
release = f'[{releases[0]["tag_name"]}]({releases[0]["html_url"]})' if releases else "Unpublished"
documents = subprocess.check_output(["git", "ls-files", "*.md"], text=True).splitlines()
status = [
    "## Repository status",
    "",
    f'- {len(documents)} tracked Markdown files · {metadata["stargazers_count"]} stars · {metadata["forks_count"]} forks',
    f'- Backend: {results.get("backend", "No completed run")}',
    f'- Frontend: {results.get("frontend", "No completed run")}',
    f'- Docker: {results.get("docker", "No completed run")}',
    f'- Pages: {run_link(latest_completed("deploy-pages.yml"))}',
    f'- Release: {release}',
    f'- CDN: {run_link(latest_completed("cdn-check.yml"))}',
    "",
]
readme = Path("README.md")
content = readme.read_text(encoding="utf-8")
updated, count = re.subn(
    r"(?s)(<!-- status:start -->).*?(<!-- status:end -->)",
    lambda match: f"{match[1]}\n\n" + "\n".join(status) + f"\n{match[2]}",
    content,
)
assert count == 1, "Expected one bounded README status section"
if updated != content:
    readme.write_text(updated, encoding="utf-8")
