# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This is a shared GitLab CI template repository (`ci-templates`). It provides a pre-built Docker image and reusable CI job definitions for Python code quality checks, so consuming repositories don't need a `before_script` install step.

## Repository structure

- `python/Dockerfile` — builds the `python-quality` image with `ruff`, `mypy`, `bandit`, `pylint`, `pytest`, and `pytest-cov` pre-installed
- `python/quality.yml` — GitLab CI template defining six quality jobs: `ruff-lint`, `ruff-format`, `mypy-check`, `bandit-scan`, `pylint-check`, `pytest-coverage`
- `.gitlab-ci.yml` — builds and pushes the Docker image to the GitLab Container Registry using Kaniko; only triggers when `python/Dockerfile` changes

## Registry and namespace

The image is published to `registry.gitlab.com/88hours/ci-templates/python-quality`. **If the GitLab group/namespace is not `88hours`, update the `image:` line in `python/quality.yml` accordingly.**

The `.gitlab-ci.yml` uses `${CI_REGISTRY_IMAGE}` (a built-in GitLab variable), so the pipeline itself does not need the group hardcoded.

## How consuming repos use this template

```yaml
stages:
  - quality

include:
  - project: '88hours/ci-templates'
    ref: v1
    file: '/python/quality.yml'
```

Consuming repos can override targets via CI variables:
- `RUFF_TARGET` — default `.`
- `MYPY_TARGET` — default `.`
- `BANDIT_TARGET` — default `.`
- `PYLINT_TARGET` — default `.` (score must be ≥ 8.0/10)
- `PYTEST_TARGET` — default `.` (coverage must be ≥ 80%)

## Releasing a new version

After committing and confirming the pipeline builds successfully, create a Git tag to give consumers a stable ref to pin to:

```bash
git tag v1
git push origin v1
```

Increment the tag (`v2`, etc.) for breaking changes to the image or job definitions.

## Adding more language stacks

Follow the same pattern: create a `<language>/Dockerfile` and `<language>/quality.yml`, then add a corresponding build job to `.gitlab-ci.yml` triggered by changes to that Dockerfile.
