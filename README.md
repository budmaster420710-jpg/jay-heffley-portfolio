# Jay Heffley · Software Portfolio

An interview portfolio built around real projects and their current status. The existing dark palette and green/purple accents carry through the redesign. The links go to products or the actual demos, not private source repos.

## See it locally

From the portfolio root, run `python3 -m http.server 8080` and open `http://127.0.0.1:8080/` on the same computer. Hosted users should use the public Render link.

- Home: [Production portfolio](https://jay-heffley-portfolio.onrender.com/)
- Project pages: `projects/*.html`
- Downloadable project READMEs: `projects/*.md`
- Prerecorded, locally hosted media: `media/`
- Public monitor scope: `health-manifest.json`

The site uses static HTML and CSS. No build tools, runtime account, third-party player or frontend framework is required. Keep future photos and videos optimized, use captions and a written transcript or visual description, and do not include personal data or private source material.

## Start here

The [Start Here route](index.html#start-here) gives a short video and a test or build log for each featured project. [Recorded demos](evidence.html) collects the independent videos and a few documented checks. Every project has a plain-language reason, a real use or test, and what changed.

- [GC Field Estimator](projects/gc-field-estimator.html): started on a jobsite and built up through field use.
- [Joker Security Center](projects/joker-command-center.html#security-center): one-button Mac diagnostics and what the private preview actually passed.
- [Site health monitor](projects/usage-dashboard.html): checking sites and videos independently, with free-tier usage tracked separately.

## Project READMEs

- [GC Field Estimator](projects/gc-field-estimator.md) — Live app
- [Hollowmouth House](projects/hollowmouth-house.md) — Live website
- [Code Auditor](projects/code-auditor.md) — Published interface
- [PsychBot](projects/psychbot.md) — Working local app
- [GC Room Evaluator](projects/gc-room-evaluator.md) — iOS source prototype
- [Suno Producer](projects/suno-producer.md) — Prototype · old link retired
- [Flooring Helper](projects/flooring-helper.md) — Earlier prototype
- [Joker Command Center](projects/joker-command-center.md) — Private Mac preview
- [Hollowmouth Studios](projects/hollowmouth-studios.md) — Production in progress
- [Country Info Card](projects/country-info-card.md) — Coursework
- [Usage & Site Health Dashboard](projects/usage-dashboard.md) — Local operator tool
- [Local File Organizer](projects/file-organizer.md) — Local utility
- [BookDetective](projects/bookdetective.md) — Live app; import fix in progress
- [This Portfolio](projects/portfolio.md) — Live site

## Operating the projects

- [Reliability and security](projects/reliability.md)
- [Public response-header smoke test](tools/check_public_headers.py)

## Check a revision

Run `python3 tools/check_portfolio.py` before publishing to check internal links and anchors, the project index, evidence files, and public monitor markers. This does not replace a live browser and media check.
