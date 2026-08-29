# Normalize SCP-style GitHub repository URLs

`normalize_repo_slug` correctly handles HTTPS and `ssh://` repository URLs, but it leaves the `.git` suffix on the common SCP-style form.

## Reproduction

From the repository root:

```bash
python3 -c "from src.repo_slug import normalize_repo_slug; assert normalize_repo_slug('git@github.com:octo-org/hello-world.git') == 'octo-org/hello-world'"
```

The assertion currently fails because the function returns `octo-org/hello-world.git`.

## Expected behavior

All of these inputs should normalize to `octo-org/hello-world`:

```text
https://github.com/octo-org/hello-world.git
ssh://git@github.com/octo-org/hello-world.git
git@github.com:octo-org/hello-world.git
octo-org/hello-world
```

Please add a focused regression test and preserve the existing rejection of non-GitHub hosts and malformed slugs. Do not add dependencies or modify repository workflows.
