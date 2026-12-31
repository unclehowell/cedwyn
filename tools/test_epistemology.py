#!/usr/bin/env python3
import importlib.util
import json
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("epistemology", ROOT / "tools" / "epistemology.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

with tempfile.TemporaryDirectory() as tmp:
    out = pathlib.Path(tmp)
    registry = module.run(out)
    folder = out / "epistemology"
    for name in (
        "bp-v-buckler-problem.json",
        "UNIFIED-INFERENCE.md",
        "BP-V-BUCKLER-MU-CASE-PACK.md",
        "applications.json",
    ):
        assert (folder / name).is_file(), f"missing published resource: {name}"
    problem = json.loads((folder / "bp-v-buckler-problem.json").read_text(encoding="utf-8"))
    apps = json.loads((folder / "applications.json").read_text(encoding="utf-8"))
    assert problem["case_id"] == "BP-V-BUCKLER-1987"
    assert "HYP-001" in [h["id"] for h in problem["hypotheses"]]
    assert apps["counts"]["app_repository_entries"] == len(json.loads((ROOT / "split-repos.json").read_text())["apps"])
    assert apps["counts"]["scoped_repositories_including_central"] == apps["counts"]["app_repository_entries"] + 1
    assert any(row["repo"] == "unclehowell/cedwyn-story" for row in apps["applications"])
    assert apps["counts"]["app_repository_entries"] == 70
    assert apps["counts"]["scoped_repositories_including_central"] == 71
    assert sum(1 for row in apps["applications"] if row["integration_status"] == "tracked_issue_open") == 70
    assert all(row["github_issue"] for row in apps["applications"])

    # The human entry point must be reachable from the shared menu used across the app pages.
    basecamp = (ROOT / "web" / "_cedwyn" / "ghf" / "basecamp.js").read_text(encoding="utf-8")
    assert 'mu.href = "/epistemology/"' in basecamp
    boot = (ROOT / "web" / "_cedwyn" / "ghf" / "ghf-boot.js").read_text(encoding="utf-8")
    assert 'var V = "?v=2.1.26"' in boot
    selfcontain = (ROOT / "tools" / "selfcontain.py").read_text(encoding="utf-8")
    assert "ghf-boot.js?v=2.1.31" in selfcontain
print("Epistemology publication test passed: 70 app issue links, 71 scoped repositories and common human navigation.")
