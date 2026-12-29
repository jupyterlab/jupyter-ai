# Contributor Guide

This page is intended for people interested in building new or modified functionality for Jupyter AI.

If you would like to build applications that enhance Jupyter AI, please see the {doc}`developer's guide </developers/index>`.

```{toctree}
:hidden:
:maxdepth: 1

release-process
```

## Development Setup

### Overview

In v3, Jupyter AI is no longer a monorepo. The various components of Jupyter AI
now live as separate repos under the
[`jupyter-ai-contrib`](https://github.com/jupyter-ai-contrib) GitHub org.
`jupyter-ai` is now a metapackage that distributes a stable working set of these
components with some default configuration, and is mostly empty on its own. It
builds on `jupyter-ai-core`, a smaller metapackage with JupyterLab and the
components that terminal coding agents need. Both packages live in the
`jupyter-ai` repository, under `python/`, and are released together.

The following repositories are stable, i.e., this means the repos are, or are quickly becoming, stable and ready for production use.

- [jupyter-ai-chat-commands](https://github.com/jupyter-ai-contrib/jupyter-ai-chat-commands) - Default set of chat commands in Jupyter AI
- [jupyter-ai-jupyternaut](https://github.com/jupyter-ai-contrib/jupyter-ai-jupyternaut) - Package which provides the Jupyternaut, the default AI persona, in Jupyter AI
- [jupyter-ai-litellm](https://github.com/jupyter-ai-contrib/jupyter-ai-litellm) - LiteLLM based model abstraction for Jupyter AI
- [jupyter-ai-persona-manager](https://github.com/jupyter-ai-contrib/jupyter-ai-persona-manager) - The core manager & registry for AI personas in Jupyter AI
- [jupyter-ai-router](https://github.com/jupyter-ai-contrib/jupyter-ai-router) - The core routing layer used in Jupyter AI to process chat messages
- [jupyter-ai-tools](https://github.com/jupyter-ai-contrib/jupyter-ai-tools) - Jupyter Server extension that exposes a collection of powerful, agent-friendly tools for interacting with notebooks and Git repositories
- [jupyter-server-documents](https://github.com/jupyter-ai-contrib/jupyter-server-documents) - Server side document handling with improved output handling and kernel management/status.
- [jupyter-server-mcp](https://github.com/jupyter-ai-contrib/jupyter-server-mcp) - An MCP interface/extension for Jupyter Server
- [jupyterlab-diff](https://github.com/jupyter-ai-contrib/jupyterlab-diff) - JupyterLab commands to show cell and file diffs
- [jupyter-ai-magic-commands](https://github.com/jupyter-ai-contrib/jupyter-ai-magic-commands) - The code for handling the `%ai` and `%%ai` magic commands in Jupyter notebooks.
- [jupyter-ai-acp-client](https://github.com/jupyter-ai-contrib/jupyter-ai-acp-client) - A client implementation of the Agent Client Protocol (ACP) as well as helper classes for other developers to use when custom AI personas wrapping ACP agents.
- [jupyterlab-commands-toolkit](https://github.com/jupyter-ai-contrib/jupyterlab-commands-toolkit) - JupyterLab commands as an AI Toolkit


These repositories are experimental and under active development:

- [jupyter-ai-personas](https://github.com/jupyter-ai-contrib/jupyter-ai-personas) - AI Personas for Jupyter AI
- [jupyter-ai-demos](https://github.com/jupyter-ai-contrib/jupyter-ai-demos) - A set of demos for new features of Jupyter AI
- [jupyter-floating-chat](https://github.com/jupyter-ai-contrib/jupyter-floating-chat) - A jupyterlab extension to add a floating chat input
- [jupyter-server-ai-tools](https://github.com/jupyter-ai-contrib/jupyter-server-ai-tools) - A Jupyter Server extension for discovering tools across extensions.
- [jupyterlab-cell-input-footer](https://github.com/jupyter-ai-contrib/jupyterlab-cell-input-footer) - JupyterLab Plugin that provides a cell input footer
- [jupyterlab-document-collaborators](https://github.com/jupyter-ai-contrib/jupyterlab-document-collaborators) - A JupyterLab extension for showing collaborators at the top of a document
- [jupyterlab-magic-wand](https://github.com/jupyter-ai-contrib/jupyterlab-magic-wand) - An in-cell AI assistant for JupyterLab notebooks
- [jupyterlab-notebook-awareness](https://github.com/jupyter-ai-contrib/jupyterlab-notebook-awareness) - Track current notebook and active cell in JupyterLab's awareness
- [jupyterlab-ai-commands](https://github.com/jupyter-ai-contrib/jupyterlab-ai-commands) - A set of JupyterLab commands for use with AI agents

New experimental submodules are added frequently (the list above is not exhaustive), and the current set may be accessed at: https://github.com/orgs/jupyter-ai-contrib/repositories.


### Using the devrepo

[jupyter-ai-devrepo](https://github.com/jupyter-ai-contrib/jupyter-ai-devrepo)
is a "developer repo" intended for Jupyter AI contributors. This facilitates
installing Jupyter AI along with all its submodules with a small number of
steps. By cloning the repo and following the steps below, you can have an
editable developer installation of all Jupyter AI subpackages.

#### 0. Clone the repo

```
git clone --recurse-submodules https://github.com/jupyter-ai-contrib/jupyter-ai-devrepo.git

cd jupyter-ai-devrepo/
```

#### 1. Install root dependencies

This monorepo requires `git`, `uv`, and `just`. Use `homebrew` to install these if you do not have them installed.

No dedicated Python environment is required because `uv` automatically manages a local venv.

If you use `conda`/`mamba`/`micromamba`, you can run the following commands to
install these dependencies into the `base` environment:

```sh
{conda,mamba,micromamba} activate base
{conda,mamba,micromamba} install uv just
# make sure to activate the `base` environment before working in this repo
```

Otherwise, you can use your OS's package manager. For example, on macOS:

```sh
brew install uv just
```

#### 2. Pull in latest changes

This command switches to the `main` branch on every submodule and pulls from it.

```
just pull-all
```

If you do not have your RSA key set up to access GitHub from the CLI, you will be prompted to authenticate yourself on GitHub for each of the subpackages as they get cloned into the `jupyter-ai-devrepo` folder.

While this is not usually necessary, you can also run here:

```
just sync --refresh
```

Depending on your environment, sometimes it will clear errors and
- Refresh UV's cache to check for updated package versions
- Synchronize your local Python environment with the updated lock file(s)
- Ensure all dependencies from the newly pulled submodules are installed
- Resolve any dependency conflicts.

#### 3. Install all packages

This command automatically installs each of the packages in editable mode.

```
just install-all
```

#### 4. Start JupyterLab

Start JupyterLab by running:

```
just start
```

This command will always run `uv run jupyter lab` from the root of this devrepo,
even if your current directory is inside of a submodule.

This is analogous to running

```
uv run jupyter lab --config={{justfile_directory()}}/jupyter_server_config.py
```

If you want the root directory to be different from the justfile directory, you can also run an extended command:

```
uv run jupyter lab --config=jupyter_server_config.py --notebook-dir=<start_directory>
```

### Devrepo commands

**Global commands** (can be run from anywhere in the devrepo):

- `just start`: start JupyterLab
  - `Ctrl + Z` + `kill -9 %1` stops JupyterLab in case `Ctrl + C` does not work

- `just sync`: synchronize the Python environment with `uv.lock`

- `just pull-all`: switch to `main` in all submodules and pull in all upstream changes

- `just build-all`: build all frontend assets in every submodule

- `just enable-extensions`: enable all server and lab extensions

- `just install-all`: perform an editable, developer installation of all packages (includes `build-all` and `enable-extensions`)

- `just uninstall-all`: uninstall everything (removes `.venv` and `uv.lock`)

- `just reinstall-all`: re-install everything (useful for fixing a broken venv)

- `just clean`: remove generated files (`*.chat`, `*.qasm`, `*.ipynb`)

**Submodule-only commands** (must be run from within a submodule directory):

- `just jlpm`: install JavaScript dependencies for the current submodule

- `just build`: build frontend assets for the current submodule

- `just lint`: run linting for the current submodule

- `just pytest`: run pytest for the current submodule

- `just reinstall`: reinstall the current submodule package

## Git conventions

When working in a Jupyter AI repository, including the packages under
`jupyter-ai-contrib`, keep the official repository as `origin` and your fork as
`self` (or your GitHub username). This makes it clear which remote receives
official updates and which one receives your working branches.

- Keep `main` tracking `origin/main`.
- Create feature branches from `main` and push them to your fork.
- Open pull requests against the official repository.
- Update feature branches by rebasing on `main` rather than merging `main`
  into them.

For example, after cloning the official repository:

```bash
git clone git@github.com:jupyterlab/jupyter-ai.git
cd jupyter-ai
git remote add self git@github.com:<your-username>/jupyter-ai.git
git switch -c my-feature
git push -u self
```

If `main` is not already tracking `origin/main`, set it with:

```bash
git branch --set-upstream-to=origin/main main
```

To update your feature branch with the latest `main`:

```bash
git fetch origin
git switch main
git merge --ff-only origin/main
git switch my-feature
git rebase main
git push --force-with-lease
```

## Building documentation

The `just install` script should automatically install the documentation
dependencies. You will need to install [pandoc](https://pandoc.org/) as well. You can install [pandoc from the conda-forge channel](https://anaconda.org/conda-forge/pandoc):

```
conda install -c conda-forge pandoc
```

Otherwise have a look at pandoc's [installation instructions](https://pandoc.org/installing.html).

To build the documentation locally, run

```
cd jupyter-ai/docs/
make html
```

and open `file://<JUPYTER-AI-ABSOLUTE-PATH>/docs/build/html/index.html`, where
`<JUPYTER-AI-ABSOLUTE-PATH>` is the absolute path of the Jupyter AI monorepo on
your local filesystem. It is helpful to bookmark this path in your browser of
choice to easily view your local documentation build.

After making any changes, make sure to rebuild the documentation locally via
`make html`, and then refresh your browser to verify the changes visually.

### Subpackage documentation

Jupyter AI is composed of many subpackages under the
[`jupyter-ai-contrib`](https://github.com/jupyter-ai-contrib) org. **Each
subpackage can ship its own contributor and developer docs inside its own repo**,
and this site pulls them in as versioned subpages so everything is readable in
one place. User-facing docs stay solely in `jupyter-ai`.

```{note}
This is rolling out gradually — **not every subpackage has contributor or
developer docs yet.** Subpages appear here automatically as subpackages add
them. A subpackage with no docs simply contributes no pages.
```

#### What a subpackage should define

Inside a subpackage repo, add either or both of:

```
docs/source/contributors/index.md   # → appears under Contributors on this site
docs/source/developers/index.md     # → appears under Developers on this site
```

Notes:

- The `index.md` **H1 heading becomes the subpage's title** in the navigation.
  By convention, use the repo name (e.g. `# jupyter-ai-tools`).
- Each section is **independent** — a subpackage may define one, both, or
  neither.
- You may ship a **full subtree**: nested pages and images under
  `docs/source/{contributors,developers}/` are copied verbatim, and your
  `index.md`'s own `{toctree}` structures them.
- Only these two directories are aggregated. Everything else in the subpackage's
  `docs/` is ignored by the main site.

#### Auto-generating an API reference

Subpackage docs can pull a Python API reference **straight from source** instead
of hand-writing it, using Sphinx autodoc directives inside an `{eval-rst}` block:

````markdown
```{eval-rst}
.. autoclass:: my_package.MyClass
   :members:

.. autopydantic_model:: my_package.MyModel
```
````

The docs build bundles `sphinx.ext.autodoc`, `napoleon`, `linkcode`, and
`autodoc_pydantic` (see `docs/source/_ext/autodoc_subpackages.py`), so signatures,
type hints, docstrings, and Pydantic model fields are generated automatically —
and every documented object gets a **`[source]` link to the exact lines on
GitHub**, with no per-object URL maintained by hand. (For this to work the
subpackage must be importable in the docs build; `jupyter-ai` already installs
its subpackages.)

**Marking an API contract.** To classify a class's members — what a subclass
*must* implement vs. what the base class provides — mark each public member with
a **documentation marker** and render the grouped reference with the
`contract-api` directive:

````markdown
```{eval-rst}
.. contract-api:: my_package.MyClass
```
````

The markers live in a small, dependency-free `doc_markers.py` module
(`jupyter_ai_persona_manager` has the reference copy). They are
**documentation-only** — each `mark_*` decorator (`mark_required`,
`mark_recommended`, `mark_optional`, `mark_subclass_api`, `mark_consumer_api`)
just stamps metadata and returns the function unchanged. The `contract-api`
directive reads those markers to group members into Required / Recommended /
Optional / Available-to-subclasses / Available-to-consumers sections, each with a
badge and source link. Pair it with a CI test that fails if any public member is
unmarked, so the classification can't drift from the code. **To use this in
another package, copy `doc_markers.py` over** — there is no shared home for it
yet. See `jupyter-ai-persona-manager` for a complete example.

#### How it works (infrastructure in `jupyter-ai`)

- Each subpackage repo is vendored into `jupyter-ai` as a **git submodule** under
  `submodules/<repo>/`, [sparse-checked-out](https://git-scm.com/docs/git-sparse-checkout)
  to `docs/` only. The registry of submodules lives in
  `submodules/manifest.json` (a `"pypi_name": "org/repo"` map), which also serves
  as a visible map of what Jupyter AI is composed of.
- How submodules are pinned depends on which version of the site is building,
  so the docs move the way you'd expect:
  - On **`main`** (the `latest` docs), each submodule tracks its subpackage's
    **`main`** branch. The **Update submodule documentation** workflow refreshes
    these pins daily (and on demand) and commits straight to `main`, so a
    subpackage's newest docs appear on `latest` without waiting for a release.
  - On a **release tag** (the `stable` docs), each submodule is frozen to the
    **released tag matching that package's version range** in
    `python/*/pyproject.toml` (pip / PEP 440 semantics), so a release captures a
    coherent snapshot. This freeze runs automatically during
    `jupyter-releaser`'s prep step, via the `after-bump-version` hook
    (`scripts/freeze-doc-submodules.sh`), and lands in the release commit.

  Both paths share one script, `scripts/update-doc-submodules.sh` (`--mode main`
  vs `--mode release`). Read the Docs is configured to serve **`stable`** — the
  highest non-prerelease tag — by default, so users see the latest released docs
  and pre-releases never become the default.
- On Read the Docs, `scripts/rtd-post-checkout.sh` (wired via
  `build.jobs.post_checkout` in `.readthedocs.yaml`) initialises each submodule
  sparsely to `docs/`. RTD's native `submodules:` support is intentionally not
  used because it cannot do a sparse checkout.
- A Sphinx extension, `docs/source/_ext/subpackage_docs.py`, runs on
  `builder-inited`: it copies each submodule's
  `docs/source/{contributors,developers}/` subtree into a **git-ignored** staging
  dir under `docs/source/{contributors,developers}/<repo>/` and injects the
  subpage into the matching aggregation page's `{toctree}`. Missing docs are
  silently skipped.
- Integration tests in `docs/tests/` run a real `sphinx-build` against
  synthesized fixtures to verify the aggregation, and the **Docs build system**
  CI workflow runs them on any change to the docs build system.


## Testing

### Unit and integration tests

Jupyter AI packages all use `pytest` for unit and integration tests. Within a
submodule, you can run

```
just pytest
```

to run the unit tests for a submodule.

### E2E tests

Jupyter AI packages use Playwright for E2E tests (user-level tests).
[Galata](https://github.com/jupyterlab/jupyterlab/tree/master/galata) is used to
test JupyterLab extensions.

Install test dependencies (needed only once):

```sh
source .venv/bin/activate
cd <submodule>/ui-tests/
jlpm install
jlpm playwright install
```

Tests involve snapshot comparisons against reference snapshots generated by the Github CI. If you are using an OS other than Linux, you will need to generate local snapshots before running the tests locally for the first time. To do this, execute the command:

```sh
source .venv/bin/activate
cd <submodule>/ui-tests/
jlpm test:update
```

To execute tests, run:

```sh
source .venv/bin/activate
cd <submodule>/ui-tests/
jlpm test
```

## Design principles

Maintainers of Jupyter AI have adopted principles that contributors should also follow. These principles, which build on top of [the Zen of Python](https://peps.python.org/pep-0020/), are intended to earn users' trust by keeping their data under their control. The following list is non-exhaustive; maintainers have discretion to interpret and revise these principles.

1. Jupyter AI is **vendor-agnostic**. Jupyter AI does not discriminate between agent or model providers. A feature in Jupyter AI may be specific to one agent or model provider if it cannot be used with other models or providers.
2. Jupyter AI **only responds to an explicit prompt**; it does not watch files and it does not send prompts automatically. Any change that watches user files must be opt-in only. One form of opt-in is users building agentic personas that undertake non-deterministic actions, including sending prompts to other personas or agents, managing the file system, etc.
3. Jupyter AI is **transparent** with its chat prompts. The chat interface and magic commands use system messages and prompt templates that are open source, so that users know what gets sent to language models.
4. Jupyter AI is **traceable**; users know when it has been used to generate content. When Jupyter AI generates a notebook, the notebook says that it was generated by Jupyter AI. When a user runs a Jupyter AI magic command in a notebook, output cells say, in their metadata, that they were generated by Jupyter AI.
5. Jupyter AI uses a **human-centered design**. The chat interface should look and feel like chat applications that are generally available. The magic commands should look and work like other IPython magic commands. Settings screens should be used minimally, and wherever they are used, they should be readable and understandable, even for users not fluent in the user interface language.

Issues and pull requests that violate the above principles may be declined. If you are unsure about whether your idea is a good fit for Jupyter AI, please [open an issue](https://github.com/jupyterlab/jupyter-ai/issues/new/choose) so that our maintainers can discuss it with you.
