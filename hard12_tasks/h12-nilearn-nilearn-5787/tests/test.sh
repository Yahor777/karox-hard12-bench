#!/bin/bash
# HARD12 grader for nilearn/nilearn#5787: F2P (37) must pass (they failed at base),
# P2P (0) must still pass. Hidden test patch is applied only here.
set -u
cd /testbed
git config --global --add safe.directory /testbed
# Keep the agent's final change for analysis (grading does not read it).
mkdir -p /logs/verifier; (git add -A -N . && git diff HEAD) > /logs/verifier/agent.diff 2>/dev/null; git reset -q 2>/dev/null
TEST_FILES=$(grep -E '^diff --git a/' /tests/test_patch.diff | sed -E 's#^diff --git a/(.+) b/.*$#\1#')
for f in $TEST_FILES; do git checkout 62af447a54f85f333a2ea77d56c4cd3b64d45837 -- "$f" >/dev/null 2>&1; done  # one by one: a new file must not abort the rest
for f in $TEST_FILES; do git cat-file -e 62af447a54f85f333a2ea77d56c4cd3b64d45837:"$f" 2>/dev/null || rm -f "$f"; done
git apply -v /tests/test_patch.diff >/tmp/test_patch.log 2>&1 || patch --batch -f -p1 -i /tests/test_patch.diff >>/tmp/test_patch.log 2>&1 || true
source /opt/conda/bin/activate testbed 2>/dev/null || true
timeout 900 python -m pytest --no-header -rA --tb=no --color=no -p no:cacheprovider nilearn/connectome/tests/test_connectivity_matrices.py nilearn/connectome/tests/test_group_sparse_cov.py nilearn/datasets/tests/test_atlas.py nilearn/decoding/tests/test_decoder.py nilearn/decoding/tests/test_space_net.py nilearn/decomposition/tests/test_base.py nilearn/decomposition/tests/test_canica.py nilearn/decomposition/tests/test_decomposition_estimators.py nilearn/decomposition/tests/test_dict_learning.py nilearn/decomposition/tests/test_multi_pca.py nilearn/glm/tests/test_first_level.py nilearn/glm/tests/test_second_level.py nilearn/glm/tests/test_thresholding.py nilearn/image/tests/test_image.py nilearn/interfaces/fmriprep/tests/test_load_confounds.py nilearn/interfaces/tests/test_bids.py nilearn/maskers/tests/test_multi_nifti_labels_masker.py nilearn/maskers/tests/test_multi_nifti_maps_masker.py nilearn/maskers/tests/test_multi_nifti_masker.py nilearn/maskers/tests/test_multi_surface_labels_masker.py nilearn/maskers/tests/test_multi_surface_maps_masker.py nilearn/maskers/tests/test_multi_surface_masker.py nilearn/maskers/tests/test_nifti_labels_masker.py nilearn/maskers/tests/test_nifti_maps_masker.py nilearn/maskers/tests/test_nifti_masker.py nilearn/maskers/tests/test_nifti_spheres_masker.py nilearn/maskers/tests/test_surface_labels_masker.py nilearn/maskers/tests/test_surface_maps_masker.py nilearn/maskers/tests/test_surface_masker.py nilearn/mass_univariate/tests/test_permuted_least_squares.py nilearn/plotting/surface/tests/test_surf_plotting.py nilearn/plotting/tests/test_baseline_comparisons.py nilearn/plotting/tests/test_displays.py nilearn/plotting/tests/test_img_comparisons.py nilearn/regions/tests/test_hierarchical_kmeans_clustering.py nilearn/regions/tests/test_parcellations.py nilearn/regions/tests/test_region_extractor.py nilearn/regions/tests/test_rena_clustering.py nilearn/reporting/tests/test_baseline_comparisons.py nilearn/reporting/tests/test_glm_reporter.py nilearn/reporting/tests/test_html_report.py > /tmp/eval_tests.log 2>&1 || true
FAIL=$(python3 - <<'PYEOF'
# Fixed-string match; pytest -rA truncates parametrised ids at the first space,
# so an id with "[" but no closing "]" is matched as a line prefix.
lines = open("/tmp/eval_tests.log", errors="replace").read().splitlines()
missing = []
for i in (x for x in open("/tests/expected_passed.txt").read().splitlines() if "::" in x):
    p = "PASSED " + i
    trunc = "[" in i and not i.endswith("]")
    if not any(l.startswith(p) and (trunc or l[len(p):] in ("",) or l[len(p):].startswith(" ")) for l in lines):
        missing.append(i)
open("/tmp/eval_missing.log", "w").write("".join("NOT PASSED: " + m + chr(10) for m in missing))
print(1 if missing else 0)
PYEOF
)
mkdir -p /logs/verifier
echo $([ "$FAIL" -eq 0 ] && echo 1 || echo 0) > /logs/verifier/reward.txt
cp -f /tmp/eval_tests.log /tmp/test_patch.log /tmp/eval_missing.log /logs/verifier/ 2>/dev/null || true
exit 0
