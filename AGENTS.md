## Local workflow

- Managers work from local files. The repository owner handles all Git and GitHub operations.
- Use `source source_me.sh && python3 ...` and `source source_me.sh && python3 -m pytest tests/`.
- ALL LibreOffice-capable and soffice commands MUST be run `sandbox_permissions="require_escalated"`
  no exceptions
- Run LibreOffice-capable commands via repository scripts with `sandbox_permissions="require_escalated"`.
  Use `soffice --headless --norestore --convert-to`.
- This folder syncs through Synology Drive. Keep temporary files in root `_temp/`.
- Both `output/` and `_temp/` are disposable. Reserve `output/` for pipeline products.
  Never write Djot files there. Keep durable sources, assets and inputs outside both trees.

## Repository guidance

- docs/CLASSROOM_SLIDE_FAIR_USE.md
- docs/HUMAN_GUIDANCE.md
- docs/REPO_STYLE.md
- docs/PYTHON_STYLE.md
- docs/MARKDOWN_STYLE.md
- docs/PYTEST_STYLE.md
- docs/INSTALL.md
- docs/USAGE.md
- docs/CHANGELOG.md
- docs/DESIGN_DECISIONS.md
- docs/slide-specs/README.md
