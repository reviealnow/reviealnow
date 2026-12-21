# GitHub Profile — Maintenance Guide

Profile: https://github.com/reviealnow  
Repository: https://github.com/reviealnow/reviealnow  
Theme: Edge Intelligence — Data Science × IoT × Software Reliability

## 1. Start an update

From the local profile repository on your MacBook:

```bash
cd ~/Documents/reviealnow  # Adjust if you cloned it elsewhere.
git status
git pull --rebase origin main
code .
```

Start from a clean working tree before pulling. If `code` is unavailable, open the repository in VS Code manually. GitHub Actions may have committed an updated telemetry SVG since your last visit.

## 2. Update personal information

Edit the relevant section in `README.md`:

| Information | File / section |
| --- | --- |
| Name, title, professional introduction | `README.md` — 01 / About me |
| Engineering interests and competencies | `README.md` — 02 / Engineering domains |
| New projects and repository links | `README.md` — 03 / Selected projects |
| New languages, platforms and skills | `README.md` — 04 / Technical toolbox |
| Education, certifications and learning goals | `README.md` — 05 / Learning & development |
| Social links | `README.md` — top of file |
| Banner name, title or tagline | `assets/hero.svg` and corresponding README alt text |
| Architecture illustration | `assets/pipeline.svg` and corresponding README alt text |

Use accurate status labels for ongoing projects and qualifications. Update a certification to completed only after earning it. Avoid publishing private personal information, employer-confidential details or private repository links.

## 3. Showcase a new repository

Keep project source code in its own repository. The profile repository only contains portfolio descriptions, links and supporting visuals.

- [ ] Create or update the individual project repository.
- [ ] Confirm it is intended for public access before linking it.
- [ ] Write a short description of the problem solved, implementation and technologies.
- [ ] Add a row to the existing table under **03 / Selected projects** in `README.md`.
- [ ] Optionally add a sanitized screenshot or architecture diagram.
- [ ] Check the link and verify that all claims match the project's current status.

Example table row (replace the example values with real project details):

```markdown
| [IoT Anomaly Detection](https://github.com/reviealnow/iot-anomaly-detection) | Edge-based anomaly detection for sensor data. | Python, MQTT, scikit-learn, Docker |
```

Optional project image:

```bash
mkdir -p assets/projects
# Copy your approved screenshot to assets/projects/iot-anomaly-detection.png
```

```markdown
![IoT anomaly detection dashboard](assets/projects/iot-anomaly-detection.png)
```

Use repository-relative image paths. Remove credentials, device identifiers, internal IP addresses, customer data and other confidential content from screenshots and logs before committing them.

## 4. Add or modify profile files

The profile is maintained independently of the projects it showcases.

```text
reviealnow/
├── .github/workflows/update-telemetry.yml
├── .gitignore
├── assets/
│   ├── hero.svg
│   ├── pipeline.svg
│   ├── repo-telemetry.svg       # Generated; do not edit manually
│   └── projects/              # Optional portfolio images
├── scripts/update_telemetry.py
├── README.md
├── SETUP.md
└── toUpdate.md
```

For new images, scripts or documentation, put them in the appropriate directory and stage their explicit paths. Keep `.github/`, SVG assets and Python source files tracked.

## 5. Preview and publish

Preview `README.md` in VS Code using `Cmd + Shift + V`. Then:

```bash
git status
git diff
# Stage only the files you actually changed:
git add README.md
# If applicable: git add assets/projects/your-image.png
# If applicable: git add assets/hero.svg

git diff --cached --stat
git diff --cached
git commit -m "docs: update profile and selected projects"
git pull --rebase origin main
git push origin main
```

For a rebase conflict, resolve the conflicting files, stage them and run `git rebase --continue`. Use `git rebase --abort` if you need to cancel. Do not force-push over automated commits.

- [ ] Verify the rendered profile at https://github.com/reviealnow.
- [ ] Check project links, images and layout on desktop and mobile.
- [ ] Verify that no confidential files were published.

Suggested commit messages:

- `docs: update professional experience`
- `docs: add featured IoT project`
- `docs: update education and certifications`
- `style: redesign profile banner`
- `feat: add project architecture card`
- `fix: correct telemetry generation`
- `ci: update telemetry schedule`

## 6. Automated telemetry

The current workflow is **Update public repository telemetry**, defined in `.github/workflows/update-telemetry.yml`. It is scheduled for 01:15 UTC (09:15 Taipei) daily, subject to GitHub scheduling delays. It runs `scripts/update_telemetry.py` and commits `assets/repo-telemetry.svg` when changed.

- Public, owned, non-fork repository statistics are collected automatically when the workflow runs successfully.
- New public repositories are included in eligible statistics on the next successful refresh, but **Selected projects** remains manually curated.
- Do not manually edit the generated SVG.
- To refresh now: open https://github.com/reviealnow/reviealnow/actions, select the workflow, choose **Run workflow**, and select `main`.
- If a run fails, inspect the job log before changing permissions or scripts. The workflow requires permission to write repository contents; do not weaken branch protection merely to fix a bot push.

## 7. Optional V2 backlog

These are proposed enhancements, not existing features:

- [ ] Add `config/profile.json`, `config/projects.json`, `config/skills.json` and `config/education.json`.
- [ ] Create `templates/README.md.j2` and `scripts/generate_readme.py`.
- [ ] Validate config structure, public repository links and local asset paths.
- [ ] Add a README-generation workflow and tests; keep telemetry generation separate.
- [ ] Add language distribution and 30-day public pull request activity charts.
- [ ] Add project architecture cards and CI status badges where appropriate.
- [ ] Consider a separate GitHub Pages portfolio if a standalone website is needed.

Until V2 is implemented, edit `README.md` directly. Creating a new project repository alone does not add its portfolio entry.
