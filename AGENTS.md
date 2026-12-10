# AGENTS.md

Guidance for AI agents working in `jupyter-ai` and its subpackages.

## What Jupyter AI is

As of v3, Jupyter AI is a set of subpackages, each living in its own repo under
the [`jupyter-ai-contrib`](https://github.com/jupyter-ai-contrib) org. This repo
holds the two metapackages that distribute a working set of them, under
`python/`:

- `jupyter-ai-core` (`python/jupyter-ai-core/`): JupyterLab with the extensions
  that terminal coding agents need (`jupyter-server-mcp`,
  `jupyterlab-commands-toolkit`, `jupyter-live-content`).
- `jupyter-ai` (`python/jupyter-ai/`): the agent chat. It depends on
  `jupyter-ai-core` and adds the chat subpackages.

Both are mostly empty; the composition is recorded in their `pyproject.toml`
files, in `submodules/manifest.json` (a `"pypi_name": "org/repo"` map), and in
the [Contributor Guide](https://jupyter-ai.readthedocs.io/en/latest/contributors/index.html).

### Packages and versions

- Add a dependency to the package that needs it: `jupyter-ai-core` for what a
  terminal agent uses, `jupyter-ai` for the chat. A dependency of
  `jupyter-ai-core` reaches `jupyter-ai` users too.
- Both packages share one version and are released together: Jupyter Releaser
  builds every package listed in `python_packages` in the root `pyproject.toml`.
  `jupyter-ai` pins `jupyter-ai-core` to that exact version.
- Do not edit the versions by hand. `scripts/bump_version.py <spec>` sets the
  version of both packages and the pin; Jupyter Releaser runs it during a
  release. `python scripts/bump_version.py --check` verifies that they agree,
  and runs in CI.

## Documentation lives with the code

Documentation is split by audience:

- **User docs** live solely in this repo, under `docs/source/users/`.
- **Contributor and developer docs live in each subpackage's own repo.** The
  main Jupyter AI docs site aggregates them into versioned subpages, so
  everything is readable in one place.

### If you are working in a subpackage repo

When you add or change functionality in a subpackage under `jupyter-ai-contrib/`,
put its contributor/developer documentation **in that subpackage's own repo**,
not here. Create either or both of:

```
docs/source/contributors/index.md   # → surfaces under Contributors on the main site
docs/source/developers/index.md     # → surfaces under Developers on the main site
```

- The `index.md` **H1 becomes the subpage title** — use the repo name by
  convention (e.g. `# jupyter-ai-tools`).
- The two sections are independent; define one, both, or neither.
- You may ship a **full subtree** (nested pages + images); your `index.md`'s
  `{toctree}` structures it.
- These pages flow up to https://jupyter-ai.readthedocs.io automatically once a
  maintainer bumps the doc submodule pins (see below). You do not edit the
  `jupyter-ai` repo to publish subpackage docs.

This is a **gradual rollout** — most subpackages do not have these docs yet, so
adding them is a genuine improvement, not a requirement to match existing repos.

### If you are working in this (`jupyter-ai`) repo

The submodule-docs aggregation infrastructure lives here:

- `submodules/manifest.json` — registry of doc submodules.
- `submodules/<repo>/` — git submodules, sparse-checked-out to `docs/` only.
- `scripts/update-doc-submodules.sh` — re-pins each submodule to the latest tag
  matching its version range in `python/*/pyproject.toml` (PEP 440 via
  `packaging`). Run by the **Update submodule documentation** workflow
  (`workflow_dispatch`), which opens a PR with the new pins.
- `scripts/rtd-post-checkout.sh` — Read the Docs `post_checkout` hook that
  sparse-initialises the submodules.
- `docs/source/_ext/subpackage_docs.py` — Sphinx extension that copies each
  submodule's `docs/source/{contributors,developers}/` into git-ignored staging
  dirs and injects them into the aggregation toctrees. Missing docs are silently
  skipped; the build stays green.
- `docs/tests/` — integration tests (real `sphinx-build` against synthesized
  fixtures). The **Docs build system** CI workflow runs them on any change to
  the docs build system. Run them locally with `pytest docs/tests`.

When you add a new subpackage dependency that should contribute docs, add it to
`submodules/manifest.json` and run `scripts/update-doc-submodules.sh`.

## Writing release notes

Each release has a page under `docs/source/releases/<version>.md`. The title,
date, and per-subpackage changelog are auto-generated (wrapped in
`AUTO-GENERATED` markers — don't edit those). Your job as a contributor is the
**summary** in the `SUMMARY` markers: a human-readable overview that a reader
sees before the raw changelog. Edit only between the SUMMARY markers; a re-run of
the release-notes workflow regenerates everything else and preserves your
summary.

The changelog covers every repo in `submodules/manifest.json` plus
`EXTRA_CHANGELOG_REPOS` in `scripts/generate_release_notes.py`. The manifest is
the doc-submodule registry, so a dependency whose docs we don't aggregate
(`jupyterlab_chat`, whose developer docs live on its own site) goes in
`EXTRA_CHANGELOG_REPOS` instead — its PRs then reach the release notes without
pulling its docs into this site. A dependency whose changelog is missing from a
generated page is registered in neither.

### The user-facing changelog

Each minor release also gets a `## vX.Y` section at the top of `CHANGELOG.md`,
above the `<!-- <START NEW CHANGELOG ENTRY> -->` marker, in the style of the
JupyterLab and Jupyter Notebook changelogs. It describes the main changes of
the release for users: one `###` section with a screenshot for each highlight,
then short lists of other improvements, bug fixes, requirements, and changes
for administrators and extension developers. The docs include `CHANGELOG.md`
as the **Changelog** page (`docs/source/changelog.md`).

- Write the section by hand. Jupyter Releaser adds its entries below the
  marker and does not change the section.
- Link to docs pages and images with paths from the repository root, such as
  `docs/source/users/chat/index.md`, so that the links work both on GitHub and
  in the docs.
- Put the screenshots in `docs/source/_static/changelog_assets/`, named
  `<minor>-<topic>.webp`, for example `3.3-pi-chat.webp`. Take them with real
  agents at a device scale factor of 2, and give each Markdown image an alt
  text that describes it.
- The style rules for the summary below also apply.

### Generating the page (Step 0 workflow)

The page is produced by the **"Step 0: Prep release documentation"** workflow
(`.github/workflows/prep-release-docs.yml`), a manual `workflow_dispatch`. Run it
with the GitHub CLI:

```
gh workflow run "Step 0: Prep release documentation" \
  --ref main \
  -f version=v3.1.0 \
  -f target-branch=main
```

- `version` — the release being prepped (e.g. `v3.1.0`).
- `target-branch` — the branch the release is cut from; patch releases of an
  older minor use that minor's maintenance branch (e.g. `3.0.x`) instead of `main`.

The workflow generates the page from the version floors in
`python/*/pyproject.toml`, commits it to a `release-docs/<version>` branch, and
opens a draft PR against the target branch. It is **safe to re-run**: it reuses
the same branch and open PR, merges the target branch in to pick up the latest
floors and docs, regenerates the auto sections, and preserves your hand-edited
summary. Watch a run with:

```
gh run watch "$(gh run list --workflow 'Step 0: Prep release documentation' \
  -L1 --json databaseId --jq '.[0].databaseId')" --exit-status
```

Write the summary for **users first**, developers second. Use these sections, in
order (drop any that don't apply):

- `## Highlights` — the handful of changes users will care about most.
- `## Major bugs fixed` — notable fixes, in plain "what was broken, now works"
  terms.
- `## API changes` — for extension developers: what they can now build, and the
  methods they'd implement.
- Optional `:::{note}` admonitions for caveats or forward-looking context.
- The auto-generated per-subpackage changelog follows as the full changelog.

### Style, learned from real edits

**Lead with what a change *does*, not how it's built.** Implementation details
(transport, internal wiring) are noise in a summary.

> Before: "Persona session state now flows over a Yjs awareness channel instead
> of REST, and message routing is driven by per-message metadata rather than
> `@`-mentions. The old active-persona REST endpoints are removed."
>
> After: "The APIs powering the new in-chat controls are all built into the
> Persona API, so any persona can advertise its models, settings, and session
> usage and reuse the built-in chat UI — no custom REST API required."

**Be precise about what's actually new vs. moved.** Don't call something
"upstreamed" if it never existed before; reserve that for APIs genuinely moved
out of a specific package. (E.g. the `report_*`/`update_*` methods are new this
release; only `cancel_response()` was moved out of the ACP client into the base
Persona API.)

**In `## API changes`, list the methods a developer implements** — real method
name, empty-argument-shape signature, one sentence each. Skip methods that are
only *called* for you (plumbing/implementation details).

> Before: "`BasePersona` gains `get_*` accessors, `report_*` publishers, and
> `apply_model_spec` / `apply_settings_spec` appliers."
>
> After:
> - `report_model_configuration(model)` — advertise the current model and its
>   options, populating the model picker.
> - `report_usage(usage)` — publish context-window, token, and cost usage for
>   the live gauge.
> - `update_model(model_id)` — switch the persona to the selected model.
>
> (Dropped `get_*` readers and `apply_*_spec` — those are read by/called for the
> persona, not implemented by it.)

**Drop parentheticals in Highlights.** They read as hedging; fold the detail
into the sentence or cut it.

> Before: "works with JupyterLab 4.6+ (Jupyter YDoc v4)" ·
> "switch its model, mode, and options (reasoning effort, permissions, and more)"
>
> After: "works with JupyterLab 4.6+" ·
> "switch the active agent's model, permission mode, effort, and other settings"

**Use user-facing product language.** Name things as a user sees them, not as
the code does.

> Before: "A new control row lets you pick which persona replies"
>
> After: "A new input toolbar lets you pick which persona replies"

**Admonitions use colon-fences, not backtick-fences**, so Sphinx renders a note
while plain-Markdown previews (GitHub, etc.) show prose instead of a code block:

````
:::{note}
The permission-requests API remains the only API specific to ACP agents.
:::
````

## Building and testing docs locally

```
pip install ./python/jupyter-ai-core "./python/jupyter-ai[docs]"
sphinx-build -b html docs/source docs/_build/html
pytest docs/tests          # aggregation integration tests
```

See the [Contributor Guide](https://jupyter-ai.readthedocs.io/en/latest/contributors/index.html)
for the full development setup, the devrepo workflow, and design principles.
