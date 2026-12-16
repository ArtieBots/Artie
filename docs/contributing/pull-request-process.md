# Pull Requests

[Back to Release Process](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/release-process.md) | [Forward to Versioning](./versioning.md)

This document describes the process for contributing to the Artie repository via pull requests (PRs).

TODO: Probably talk about branches, reviews, and coding standards here.
TODO: Talk about issues and linking issues to PRs.

## What a PR needs to merge

In ArDK, ArtieTool, ArtieCLI, ArtieWorkbench, ArtieDaemons and Artie00, `main` is protected:

* Every change goes through a PR.
* The repository's CircleCI checks must pass. These are the checks that run on every branch and
  need no credentials, such as `ci/circleci: check-package`. Image builds and the integration
  tests run only on `main`, after merging.
* History stays linear, so merge with **Squash and merge** or **Rebase and merge**, not a merge
  commit.

If a CI job is renamed, update the repository's required checks in its branch protection
settings too. Otherwise every PR waits for a check that will never report.

## PRs from forks

CircleCI does not run for PRs from forks: under its GitHub App integration, which the ArtieBots
organization uses, a fork PR never starts a pipeline. That also means a fork can never reach
the credentials the `main` pipelines use. The PR shows its required checks as
"Expected - Waiting for status to be reported".

### If you are contributing from a fork

Open the PR as usual. A maintainer will run CI for it once they have reviewed the change. If you
push more commits, CI needs to be run again, so mention it in a comment.

### If you are a maintainer

Review the diff first: these steps run the contributor's code in CI. Then copy the PR's commits to
a branch in the ArtieBots repository, replacing `N` with the PR number:

```bash
git fetch origin pull/N/head:pr-N
git push origin pr-N
```

The branch pipeline runs only the credential-free checks. It reports its results on the same
commit, so they show up on the fork's PR and satisfy its required checks.

* If the contributor pushes more commits, review them, then run `git fetch` and `git push` again
  If they force-pushed, add `-f` to both commands.
* Once the PR is merged or closed, delete the branch: `git push origin --delete pr-N`.

[Back to Release Process](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/release-process.md) | [Forward to Versioning](./versioning.md)