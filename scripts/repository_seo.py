"""Verify live repository search metadata and publication settings."""

import json
import os
import subprocess

REPO = "brajesh31-dev/FailureLens-AI"
TOPICS = {
    "brajesh", "brajesh-kumar", "brajesh31", "brajesh31-dev", "failurelens-ai",
    "artificial-intelligence", "ai-agents", "financial-analysis", "business-intelligence",
    "business-failure", "langgraph", "python", "fastapi", "nextjs", "typescript",
    "sec-edgar", "evidence-based", "docker", "github-pages", "jsdelivr",
}

if os.environ.get("GITHUB_REPOSITORY", REPO) != REPO:
    raise SystemExit("Repository metadata assertions apply to the official project.")

data = json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}"]))
assert data["homepage"] == "https://brajesh31-dev.github.io/FailureLens-AI/"
assert data["default_branch"] == "main"
assert data["license"]["spdx_id"] == "MIT"
assert set(data["topics"]) == TOPICS
for term in ("FailureLens AI", "financial analysis", "Brajesh Kumar", "brajesh31", "brajesh31-dev"):
    assert term in data["description"], term
print("Repository homepage, identity, topics, branch and MIT license passed")
