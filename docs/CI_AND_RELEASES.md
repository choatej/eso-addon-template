# CI and releases

## CI

`ci.yml` runs on pull requests and on `main`. Its job names are the required status checks of the
"main checks" ruleset: `pr-title`, `dependency-review`, `lua`, `python (ubuntu-latest, 3.11)`,
`python (ubuntu-latest, 3.13)`, `package`, `markdown`, `repo-hygiene`. `api-version.yml` runs
daily and opens an issue when the game's API version moves past the manifest.

## Releases

release-please keeps a release pull request from the Conventional Commit titles on `main`.
Merging it tags the version, and `release.yml` attaches the zip and publishes a GitHub
pre-release, after checking that CI and CodeQL passed on the commit and no security alert is open.

## Tokens

Two fine-grained personal access tokens, limited to this repository, stored as secrets. The
permissions are the same as ESOExporter's (its `docs/CI_AND_RELEASES.md`, "Release PR token" and
"Release scan token"). Each script run prompts for the token:

```sh
tools/set-release-token.sh          # RELEASE_PLEASE_TOKEN
tools/set-release-token.sh --scan   # RELEASE_SCAN_TOKEN
```
