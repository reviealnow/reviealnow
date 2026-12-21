# Setup and review

1. Create a public GitHub repository named `reviealnow` under `reviealnow`, or clone the existing profile repository if you already have one. Do not overwrite existing files without reviewing their diff.
2. Copy `README.md`, `assets/`, `scripts/`, and `.github/` into the repository root (including hidden folders). The profile repository must have a non-empty root README on the default branch.
3. Review the public copy: name, LinkedIn, education, current project description, and skill claims. Remove anything you do not want public. The TWSE project is deliberately not linked because its public availability was not verified.
4. Commit and push to the default branch. Check the rendered profile at `https://github.com/reviealnow` on desktop and mobile and in light/dark themes.
5. Optional: enable Actions, allow this workflow to write contents if repository policy permits, then manually run **Update public repository telemetry** on the default branch. It schedules at 01:15 UTC (09:15 Taipei) daily. GitHub schedules are best-effort and can be delayed. No personal access token is required for this workflow. A protected branch may prevent the bot push; in that case use a reviewed PR workflow or disable automatic updates instead of weakening branch protections.
6. If you do not want automatic commits, delete `.github/workflows/update-telemetry.yml` and remove the telemetry section from README. The other assets remain static and local.

The SVGs use original schematic artwork and are not live device dashboards. The placeholder metrics are not fabricated data. The workflow has not been executed against your GitHub account; local tests only validate generation and XML syntax. GitHub rendering should be checked after upload.
