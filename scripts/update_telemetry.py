"""Render public, owned, non-fork GitHub repository metrics into a local SVG."""
import datetime as dt
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]


def fetch_repos(owner):
    repos = []
    page = 1
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-telemetry", "X-GitHub-Api-Version": "2022-11-28"}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    while True:
        url = f"https://api.github.com/users/{owner}/repos?type=owner&per_page=100&page={page}"
        with urlopen(Request(url, headers=headers), timeout=30) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("Expected a list of repositories")
        repos.extend(batch)
        if len(batch) < 100:
            return [r for r in repos if not r["private"] and not r["fork"] and r["owner"]["login"].lower() == owner.lower()]
        page += 1


def render(repos=None, date=None):
    values = ['—'] * 3 if repos is None else [len(repos), sum(r['stargazers_count'] for r in repos), sum(r['forks_count'] for r in repos)]
    footer = 'Awaiting first successful workflow run' if date is None else f'Updated {date} UTC · Public owned non-fork repositories'
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 192" role="img" aria-label="Public repository metrics">', '<rect x="1" y="1" width="998" height="190" rx="14" fill="#0b1927" stroke="#315163" stroke-width="2"/>', '<text x="25" y="32" fill="#87b2c3" font-family="monospace" font-size="13" letter-spacing="1.5">GITHUB / PUBLIC REPOSITORY TELEMETRY</text>']
    for i, (label, value) in enumerate(zip(['REPOSITORIES', 'TOTAL STARS', 'TOTAL FORKS'], values)):
        x = 25 + i * 320
        parts.append(f'<rect x="{x}" y="47" width="310" height="98" rx="10" fill="#112738" stroke="#31596a"/><text x="{x+18}" y="72" font-family="monospace" font-size="13" fill="#a7c0d0">{label}</text><text x="{x+18}" y="120" font-family="Arial, sans-serif" font-size="38" font-weight="bold" fill="#61e4cf">{value}</text>')
    parts.append(f'<text x="25" y="171" font-family="monospace" font-size="12" fill="#a7c0d0">{footer}</text></svg>')
    return '\n'.join(parts) + '\n'


if __name__ == '__main__':
    owner = os.environ.get('GITHUB_REPOSITORY_OWNER', 'reviealnow')
    repos = fetch_repos(owner)
    date = dt.datetime.now(dt.timezone.utc).date().isoformat()
    output = ROOT / 'assets' / 'repo-telemetry.svg'
    output.write_text(render(repos, date), encoding='utf-8')
