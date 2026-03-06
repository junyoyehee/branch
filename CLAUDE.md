# CLAUDE.md

This file provides context for AI assistants (e.g., Claude Code) working in this repository.

## Repository Overview

This is a **minimal git demonstration repository** with no production code, dependencies, or build system. It was created to explore and test git branching and merging workflows.

### Contents

| File | Content |
|------|---------|
| `readme.md` | Stub readme ("readme") |
| `2.txt` | `2` |
| `3.txt` | `3` and `301` |
| `5.txt` | `5` |
| `44.txt` | `44` |
| `55.txt` | `55` |
| `66.txt` | `66` |

There are no source files, tests, build scripts, CI configuration, or dependency manifests.

## Git History & Branch Structure

The repository has 12 commits spanning feature branches (`feature2`, `feature3`, `feature5`) that were merged into `main`/`master`. All current branches point to the same HEAD commit.

```
*   9486909 (HEAD) Merge branch 'main' of https://github.com/junyoyehee/branch
|\
| *   fde51ec Merge branch 'feature3'
| |\
| | * dd0fbf6 5
| | * ffb9830 66.txt
| | * b99d58e 44
| | * f05eb4f 301
| | * 7e1cfeb 3
* |   1c14f72 Merge branch 'feature2' into feature5
|\ \
| * | 19e1274 2
* / defd9d8 5
|/
* 6a14b26 first md
```

**Active branches:**
- `claude/add-claude-documentation-4aEt3` — current working branch
- `master` — local default branch
- `origin/main` — remote default branch

## Development Conventions

Since this repository has no code, there are no language, linting, or formatting conventions to enforce. If code is added in the future, establish and document conventions here.

### Git Workflow

- Work on feature branches, merge into `main`/`master` via pull requests
- Use descriptive commit messages
- No CI/CD or pre-commit hooks are configured

## No Build / Test Commands

There are no build, test, lint, or run commands. If any are added, document them here:

```bash
# Example placeholders — update when applicable
# npm install   # install dependencies
# npm test      # run tests
# npm run build # build project
```

## Notes for AI Assistants

- **Do not invent structure** that does not exist. This repo intentionally contains only numeric text files.
- If asked to add code or a new feature, create appropriate files and update this CLAUDE.md accordingly.
- The remote is hosted at `https://github.com/junyoyehee/branch`.
- Current development branch: `claude/add-claude-documentation-4aEt3`
