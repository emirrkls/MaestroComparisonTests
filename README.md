# MaestroComparisonTests

Self-contained Python benchmark for comparing **GitMaestro** (multi-agent) and **GitMaestroSingleAgent** on the same GitHub issues.

## Layout

| Path | Role |
|------|------|
| `retailflow/` | Application modules (catalog, inventory, orders, billing, shipping, loyalty) |
| `tests/` | Unittest oracle — expected behavior |
| `issues/` | GitHub issue bodies (symptom-only, no module/API hints); one file per scenario |
| `comparison_manifest.yaml` | Issue ↔ test mapping for batch runs |
| `scripts/run_all_tests.py` | Local sanity check (pass/fail counts) |

## Setup

```bash
cd MaestroComparisonTests
python -m venv .venv
.\.venv\Scripts\activate   # Windows
pip install -e .
python -m unittest discover -s tests -p "test_*.py" -v
```

Expect **failing tests** until agents fix the codebase.

## GitHub workflow

1. Create a repository and push this project.
2. Open GitHub issues using the title + body from `issues/*.md` (keep issue numbers aligned with `comparison_manifest.yaml`).
3. Run both agents on the **same** `owner/repo` and issue number:

```bash
# Multi-agent
python -m maestro run --repo YOUR_USER/MaestroComparisonTests --issue 1

# Single-agent
python -m solo run --repo YOUR_USER/MaestroComparisonTests --issue 1
```

4. Record `task_id` paths and fill `GitMaestro/part3-evaluation/REPORT.md`.

## Scenario coverage

| ID | Category | Module focus |
|----|----------|----------------|
| 1 | Business logic | Billing — coupon percent |
| 2 | Business logic | Billing — tax base |
| 3 | Business logic | Shipping — free-shipping threshold |
| 4 | Business logic | Inventory — reservation release |
| 5 | Business logic | Loyalty — points on repeat checkout |
| 6 | Business logic | Catalog — bundle totals |
| 7 | Runtime / defect | Inventory — reservation API |
| 8 | Business logic | Orders — line allocation rounding |

Do not treat passing `unittest` as optional; each issue has a dedicated test class.
