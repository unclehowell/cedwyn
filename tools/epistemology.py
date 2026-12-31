#!/usr/bin/env python3
"""Publish the canonical MU / BP v Buckler case pack and current app inventory."""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent

def run(dist):
    dist = pathlib.Path(dist)
    out = dist / "epistemology"
    out.mkdir(parents=True, exist_ok=True)

    required = {
        "data/bp-v-buckler-problem.json": "bp-v-buckler-problem.json",
        "docs/UNIFIED-INFERENCE.md": "UNIFIED-INFERENCE.md",
        "docs/BP-V-BUCKLER-MU-CASE-PACK.md": "BP-V-BUCKLER-MU-CASE-PACK.md",
    }
    for source, target in required.items():
        src = ROOT / source
        if not src.is_file():
            raise FileNotFoundError(f"Required MU source missing: {source}")
        shutil.copyfile(src, out / target)

    problem = json.loads((out / "bp-v-buckler-problem.json").read_text(encoding="utf-8"))
    split = json.loads((ROOT / "split-repos.json").read_text(encoding="utf-8"))
    themes = json.loads((ROOT / "themes.json").read_text(encoding="utf-8"))
    areas_path = ROOT / "data" / "site-areas.json"
    areas = json.loads(areas_path.read_text(encoding="utf-8")) if areas_path.is_file() else {}

    apps = split.get("apps", [])
    modes = {}
    for app in apps:
        mode = app.get("mode", "unspecified")
        modes[mode] = modes.get(mode, 0) + 1

    issue_index_path = ROOT / "data" / "mu-app-issues.json"
    issue_doc = {}
    if issue_index_path.is_file():
        issue_doc = json.loads(issue_index_path.read_text(encoding="utf-8"))
    issue_index = issue_doc.get("issues", {})
    support_index = issue_doc.get("supporting_repositories", {})
    app_rows = []
    for app in apps:
        repo = app.get("repo", "")
        issue = issue_index.get(repo, {})
        app_rows.append({
            "app": app.get("app"),
            "repo": repo,
            "page": app.get("page"),
            "mode": app.get("mode"),
            "deployment_source": app.get("deploy", app.get("mode")),
            "integration_status": issue.get("status", "not_started"),
            "github_issue": issue.get("url"),
            "notes": issue.get("notes")
        })

    supporting_rows = []
    for repo, item in sorted(support_index.items()):
        supporting_rows.append({
            "repo": repo,
            "role": item.get("role"),
            "page": item.get("page"),
            "integration_status": item.get("status", "not_started"),
            "github_issue": item.get("url"),
            "notes": item.get("note")
        })

    registry = {
        "schema": "cedwyn_mu_application_registry/v1",
        "case_id": problem.get("case_id"),
        "case_version": problem.get("version"),
        "generated_from": {
            "split_repos": "split-repos.json",
            "themes": "themes.json",
            "visitor_areas": "data/site-areas.json",
            "integration_issues": "data/mu-app-issues.json"
        },
        "counts": {
            "app_repository_entries": len(apps),
            "app_repositories_by_mode": modes,
            "central_repository_included_in_project_total": True,
            "scoped_repositories_including_central": len(apps) + 1,
            "case_supporting_repositories": len(supporting_rows),
            "all_case_repositories_monitored": len(apps) + 1 + len(supporting_rows),
            "supporting_repositories_with_own_issues": sum(1 for x in supporting_rows if x.get("github_issue")),
            "supporting_repositories_centrally_tracked_issue_disabled": sum(1 for x in supporting_rows if not x.get("github_issue")),
            "source_themes": len(themes.get("themes", [])),
            "visitor_areas_as_recorded": areas.get("area_count"),
            "source_themes_as_recorded_by_visitor_areas": areas.get("source_theme_count")
        },
        "inventory_warning": "The split manifest, theme registry and visitor-area manifest currently report different counts. These values are shown separately and must be reconciled before estate-wide coverage is declared.",
        "principle": "One central historical case model; role-specific app views; no independent app verdict stores.",
        "applications": app_rows,
        "supporting_repositories": supporting_rows
    }
    (out / "applications.json").write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("epistemology: published case pack,", len(app_rows), "app rows and", len(supporting_rows), "support repositories")
    return registry

if __name__ == "__main__":
    import sys
    run(sys.argv[1] if len(sys.argv) > 1 else "dist")
