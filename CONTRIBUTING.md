# Contributing to MyAddon

## Development environment

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md), then run `task check`.

## Workflow

`main` is protected: nothing is committed to it directly.

1. Branch from an up-to-date `main` (`feat/…`, `fix/…`, `docs/…`, `chore/…`, `refactor/…`,
   `test/…`, `ci/…`).
2. Write commit messages and the PR title as
   [Conventional Commits](https://www.conventionalcommits.org/).
3. Open a pull request against `main` and fill in the template.
4. Merge with **squash** only, after the required checks pass. The branch is then deleted.

For behaviour that cannot be tested offline, say how you checked it in game and on which version.

## Licensing

By contributing you agree your contribution is licensed under the [MIT License](LICENSE).
