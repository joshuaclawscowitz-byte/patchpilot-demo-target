# PatchPilot Demo Target

A deliberately tiny public Python repository for demonstrating an issue-to-tested-draft-PR agent flow.

The repository starts with a narrow, reproducible defect in `normalize_repo_slug`: SCP-style GitHub URLs retain the `.git` suffix. Existing tests pass, while the reproduction in `DEMO_ISSUE.md` fails. A successful PatchPilot run should add a regression test and make the smallest possible fix.

## Run the tests

```bash
python3 -m unittest discover -s tests -v
PYTHONPATH=. python3 tests/test_repo_slug.py -v
```

Both commands should report five passing tests before the demo repair. The
second command deliberately executes the test file as a script so tests placed
after the `unittest.main()` guard cannot be skipped silently.

No third-party packages are required. To confirm the seeded issue is still
present, run the reproduction in [DEMO_ISSUE.md](DEMO_ISSUE.md); it should exit
nonzero before the repair.

## Demo constraints

- The intended patch touches only `src/repo_slug.py` and `tests/test_repo_slug.py`.
- Changes to `.github/`, dependencies, executables, binary files, or unrelated behavior are out of scope.
- The agent may open a draft pull request but must never merge it.

See [DEMO_ISSUE.md](DEMO_ISSUE.md) for the issue body to publish on GitHub.
See [DEMO_RUNBOOK.md](DEMO_RUNBOOK.md) for clean-start, preflight, and reset
instructions for the live demo.

## License

[MIT](LICENSE)
