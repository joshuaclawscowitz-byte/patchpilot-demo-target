# PatchPilot Demo Runbook

This fixture intentionally starts with one defect: SCP-style GitHub references
retain their `.git` suffix. Keep the broken baseline immutable and run every
demo repair in a fresh disposable clone.

## One-time publication setup

Before the first live demo:

1. Put the reviewed fixture on the public repository's `main` branch.
2. Record the exact broken-base commit SHA and public issue URL in the presenter
   notes. PatchPilot must use that SHA as the repair base.
3. Publish the contents of [DEMO_ISSUE.md](DEMO_ISSUE.md) as the demo issue.
4. Confirm the demo credential is limited to this repository and cannot merge.
5. Complete the clean-start checks below from a fresh clone.

Do not begin a live run until the repository URL, issue URL, and broken-base SHA
have been recorded.

## Clean-start checks

Run these commands from the root of a fresh disposable clone:

```bash
git status --porcelain
git rev-parse HEAD
python3 -m unittest discover -s tests -v
PYTHONPATH=. python3 tests/test_repo_slug.py -v
```

The status output must be empty, `HEAD` must equal the recorded broken-base SHA,
and each test command must report exactly five passing tests.

Then run the issue reproduction separately:

```bash
python3 -c "from src.repo_slug import normalize_repo_slug; assert normalize_repo_slug('git@github.com:octo-org/hello-world.git') == 'octo-org/hello-world'"
```

This command must exit nonzero before the repair. The current function result is
`octo-org/hello-world.git`. If it succeeds, returns a different value, or the
five baseline tests fail, stop and replace the clone from the recorded base.

## Per-run isolation

- Use a fresh clone and a unique patch branch for every PatchPilot session.
- Do not reuse a checkout containing an earlier attempted repair.
- Do not change `main` between rehearsal and the live run.
- Keep the issue body, model settings, and verification commands unchanged
  across the three golden-path rehearsals.
- Preserve the completed-session replay and final patch as offline fallbacks.

## Reset after a run

1. Preserve any session receipt, test evidence, and draft-PR link needed for the
   demo record.
2. Close the exact prior draft PR and remove only its exact demo branch if reuse
   would cause a conflict. Never merge it.
3. Discard the disposable clone and make a new clone from the recorded broken
   base. Do not destructively reset a shared working copy.
4. Repeat every clean-start check above before starting PatchPilot again.

The source defect itself is the reset point; do not "prepare" the fixture by
applying or committing the repair.
