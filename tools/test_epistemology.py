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
    assert problem["version"] == "0.2.0"
    assert "HYP-001" in [h["id"] for h in problem["hypotheses"]]
    assert "not certified exhaustive" in problem["problem"]["candidate_domain_status"]
    assert "assessment_event_schema" in problem["alignment_protocol"]
    assert problem["convergence_conditions"]["status"] == "conditional_not_assumed"
    assert problem["reference_policy"]["status"] == "no_probability_model_for_overall_case"
    assert len((folder / "bp-v-buckler-problem.json").read_text(encoding="utf-8")) < 50000
    assert apps["counts"]["app_repository_entries"] == len(json.loads((ROOT / "split-repos.json").read_text())["apps"])
    assert apps["counts"]["scoped_repositories_including_central"] == apps["counts"]["app_repository_entries"] + 1
    assert any(row["repo"] == "unclehowell/cedwyn-story" for row in apps["applications"])
    assert apps["counts"]["app_repository_entries"] == 70
    assert apps["counts"]["scoped_repositories_including_central"] == 71
    assert sum(1 for row in apps["applications"] if row["integration_status"] == "tracked_issue_open") == 70
    assert all(row["github_issue"] for row in apps["applications"])
    assert apps["counts"]["case_supporting_repositories"] == 9
    assert apps["counts"]["all_case_repositories_monitored"] == 80
    assert apps["counts"]["supporting_repositories_with_own_issues"] == 7
    assert apps["counts"]["supporting_repositories_centrally_tracked_issue_disabled"] == 2
    assert len(apps["supporting_repositories"]) == 9
    assert {x["repo"] for x in apps["supporting_repositories"]} >= {
        "unclehowell/BucklerFamilyFarm",
        "unclehowell/cedwyn-movie",
        "unclehowell/cedwyn-studios",
        "unclehowell/cedwyn-navigator",
        "unclehowell/ghf-contradiction-flywheel",
        "unclehowell/sitrep",
        "unclehowell/cclerk",
        "unclehowell/dartboard",
        "unclehowell/unclehowell.github.io"
    }

    # The human entry point must be reachable from the shared menu used across the app pages.
    basecamp = (ROOT / "web" / "_cedwyn" / "ghf" / "basecamp.js").read_text(encoding="utf-8")
    assert 'mu.href = "/epistemology/"' in basecamp
    boot = (ROOT / "web" / "_cedwyn" / "ghf" / "ghf-boot.js").read_text(encoding="utf-8")
    assert 'var V = "?v=2.1.26"' in boot
    selfcontain = (ROOT / "tools" / "selfcontain.py").read_text(encoding="utf-8")
    assert "ghf-boot.js?v=2.1.31" in selfcontain
print("Epistemology publication test passed: 70 app issue links, 71 app/core repositories, 9 supporting repositories and common human navigation.")
