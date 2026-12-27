# eso-addon-template

A template for Elder Scrolls Online add-on repositories: a placeholder add-on with offline tests,
CI, release workflows and the contributor docs.

## Start a new add-on

```sh
gh repo create <owner>/CoolAddon --public --template <owner>/eso-addon-template --clone
cd CoolAddon
python3 tools/init.py CoolAddon      # renames MyAddon everywhere
task check
git add -A
git commit -m "chore: initialise from the template"
git push
tools/setup-github.sh                # merge settings, ruleset, security, CodeQL
tools/set-release-token.sh           # then again with --scan
```

Name the repository after the add-on: the scripts and workflows expect that. The release workflow
fails on pushes to `main` until the tokens are set
([CI and releases](docs/CI_AND_RELEASES.md)).

GitHub copies files only, so a later change to this template does not reach add-ons made from it.

## License

[MIT](LICENSE)
