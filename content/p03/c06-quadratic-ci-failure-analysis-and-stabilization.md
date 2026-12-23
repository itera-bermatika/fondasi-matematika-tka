# P03-C06 — CI Verification & Functional Stabilization

**Status: ROOT_CAUSE_IDENTIFIED / CI_RETEST_RUNNING / BROWSER_RESULT_PENDING / DO_NOT_FREEZE / NO_GO**

## Evidence from GitHub Actions
- C05 original workflow on SHA `638d07474b99138b75ab423106d47ceb74a95b19`: push run **51289946973** FAILED; PR run **51289960825** FAILED.
- Original push run log: **6/6 static tests PASS**, but browser setup failed before functional tests ran.
- Exact failure: GitHub `ubuntu-latest` resolved to **Ubuntu 26.04**, unsupported by pinned Playwright 1.58.0; `python -m playwright install --with-deps chromium` exited 1 with `Playwright does not support chromium on ubuntu26.04-x64`.
- Therefore **0/6 functional browser tests executed** in original run. Do not count them as failures of mathematical behavior.

## Corrective action
Pinned `.github/workflows/p03-c05-quadratic-functional-validation.yml` from `runs-on: ubuntu-latest` to `runs-on: ubuntu-24.04`. Fix commit `a5c7ab1cf86dd45696bd4c08b866f64d6a7dea90`.

## Retest snapshot
- Push workflow run **51290729572** on fix SHA: **IN_PROGRESS** at time checked.
- Static checks step: **SUCCESS**; browser installation: **IN_PROGRESS**; functional tests: **PENDING**.
- No final PASS is claimed. Inspect final run and logs; repair any new failures before stabilization signoff.

## Remaining gates
- Confirm Chromium browser suite and CI complete successfully on exact tested SHA.
- Review keyboard, mobile, zoom and assistive technology manually; browser automation does not constitute screen-reader certification.
- Independently review mathematical content and alignment for SMA before any student pilot.
- Do not alter SD/SMP pilots, reviewer/evidence registers, frozen SVG assets, `main`, or PR draft status.

**DO_NOT_FREEZE / NO_GO**.
