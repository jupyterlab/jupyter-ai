# Jupyternaut (optional)

Jupyternaut is a custom agent built for Jupyter AI. It runs on the Jupyter
server, as a persona in the {doc}`agent chat </users/chat/index>`.

It should be considered *experimental*. See
[jupyter-ai#1618](https://github.com/jupyterlab/jupyter-ai/issues/1618) for its
status and to share feedback. It can be installed optionally via:

```sh
pip install 'jupyter-ai[jupyternaut]'
```

or:

```sh
pip install jupyter-ai-jupyternaut
```

:::{note}
This page covers the Jupyternaut persona of the agent chat, from the
`jupyter-ai-jupyternaut` package. For the Jupyternaut that runs in the
browser, see {doc}`/users/browser/index`.
:::

## Optional features

Without extras, the `jupyter-ai-jupyternaut` package enables Jupyternaut's
chat and notebook tools, and keeps conversation memory in memory. Persistent
conversation memory is available as an optional extra:

:::{note}
These optional extras are new in `jupyter-ai-jupyternaut` 0.1.0. This is a
behavior change from previous versions, where persistent conversation memory was
enabled by default. It is now opt-in: enable it explicitly via the `persistence`
extra described below.
:::

| Extra | Enables | Without it |
| --- | --- | --- |
| `persistence` | Conversation memory persisted to a local SQLite database so it survives server restarts (via `langgraph-checkpoint-sqlite`) | Conversation memory is kept only for the lifetime of the server process |
| `all` | All optional runtime features. Currently this is the same as `persistence` | — |

For example, to install Jupyternaut with persistent conversation memory:

```sh
pip install 'jupyter-ai-jupyternaut[persistence]'
```

## Model selection

Jupyternaut supports a wide range of model providers and models through
[LiteLLM](https://docs.litellm.ai/). Choose the model for each chat with the
model picker in the input toolbar. The picker starts with a **Default** entry,
followed by your custom models and the chat models that LiteLLM knows about.

<img src="../../_static/jupyternaut-model-picker.png"
    alt="Chat model picker with custom models at the top"
    class="screenshot" />

### Custom models

Define a custom model to give a model a short name, set its parameters, or use
a model that is not in the picker. Open **Settings → Jupyternaut settings**,
click **Add a custom model**, and enter a name and a LiteLLM model ID. The model
ID field suggests known models, but accepts any ID from the
[LiteLLM providers documentation](https://docs.litellm.ai/docs/providers).

<img src="../../_static/jupyternaut-settings.png"
    alt="Custom models in the Jupyternaut settings"
    class="screenshot" />

Click **Add parameter** to set model parameters, such as `temperature`:

<img src="../../_static/jupyternaut-settings-model-parameters.png"
    alt="Model parameters in the Jupyternaut settings"
    class="screenshot" />

Then click **Save custom models**. You can switch between custom models in the
same chat.

### API keys

Most providers require an API key. In the **Secrets and API keys** section of the
Jupyternaut settings, click **Add secret** and enter the name and value of the
key. The name is the environment variable that LiteLLM expects for the provider,
such as `OPENAI_API_KEY`. See the
[LiteLLM providers documentation](https://docs.litellm.ai/docs/providers) for
the name to use.

<img src="../../_static/jupyternaut-settings-api-keys.png"
    alt="Adding an API key in the Jupyternaut settings"
    class="screenshot" />

The keys are saved to the `.env` file at the workspace root, which you can also
edit directly. Jupyternaut also uses the environment variables that are set when
the server starts:

```bash
OPENAI_API_KEY=<your-api-key> jupyter lab
```

(jupyternaut-bedrock)=
### Amazon Bedrock Usage

Jupyternaut enables use of language models hosted on [Amazon Bedrock](https://aws.amazon.com/bedrock/) on AWS. Ensure that you have authentication to use AWS using the `boto3` SDK with credentials stored in the `default` profile. Guidance on how to do this can be found in the [`boto3` documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/credentials.html).

For details on enabling model access in your AWS account, please see our dedicated documentation page on [using Amazon Bedrock in Jupyter AI](bedrock.md).

### OpenRouter usage

Jupyternaut enables use of language models accessible through [OpenRouter](https://openrouter.ai)'s unified interface. Add your key as `OPENROUTER_API_KEY`, then define a custom model with the ID `openrouter/<model>`, where `<model>` is the model name on OpenRouter.

When using another OpenAI-compatible hosted endpoint, follow the provider's documentation for the
base URL. If its Chat Completions API is mounted under `/v1`, enter the `/v1` root, for example
`https://HOST/v1`, rather than appending `/chat/completions`. The exact path depends on the host.

Do not select an embedding model on a host that only supports Chat Completions. Either leave the
embedding model unset or configure an embedding model from a provider that supports its embeddings
API. This is particularly important when using `/learn` or retrieval-augmented generation.

(jupyternaut-ollama)=
### Ollama usage

To get started, follow the instructions on the [Ollama website](https://ollama.com/) to set up `ollama` and download the models locally. To use a model, define a custom model with the ID `ollama_chat/<model>`, for example `ollama_chat/llama3.2`. You can see all locally available models with `ollama list` in any terminal.

For the Ollama models to be available to Jupyternaut, your Ollama server _must_ be running. You can check that this is the case by calling `ollama serve` at the terminal, and should see something like:

```
$ ollama serve
Error: listen tcp 127.0.0.1:11434: bind: address already in use
```

This indicates that Ollama is running on its default port number, 11434.

In some platforms (e.g. macOS or Windows), there may also be a graphical user interface or application that lets you start/stop the Ollama server from a menu.

By default, Ollama is served on `127.0.0.1:11434` (locally on port `11434`), so Jupyternaut expects this by default. If you wish to use a remote Ollama server with a different IP address or a local Ollama server on a different port number, you have to configure this in advance.

To configure this in the Jupyternaut settings, add the `api_base` parameter to the custom model, with your Ollama server's custom IP address and port number:

<img src="../../_static/ollama-settings.png"
    width="95%"
    alt='Screenshot of the settings panel with Ollama on non-default port.'
    class="screenshot" />

To use the same server with the {doc}`magic commands </users/magic_commands/index>`, create an alias with the `--api-base` option:

```
%load_ext jupyter_ai_magic_commands
%ai alias my-llama ollama_chat/llama3.2 --api-base http://localhost:10000
```

The alias can then be used like so:

```
%%ai my-llama
What is a transformer?
```

(jupyternaut-vllm)=
### vLLM usage

`vLLM` is a fast and easy-to-use library for LLM inference and serving. The [vLLM website](https://docs.vllm.ai/en/latest/) explains installation and usage. To use `vLLM` in Jupyter AI, please see the dedicated documentation page on using [vLLM in Jupyter AI](vllm.md).

## Configuration

The server options below set defaults for all users of a server. They belong to
the `JupyternautExtension` class, and can be set on the command line or in a
configuration file.

### Default model

Set the model that the **Default** entry of the model picker uses:

```bash
jupyter lab --JupyternautExtension.initial_language_model=bedrock/anthropic.claude-3-5-haiku-20241022-v1:0
```

### Model parameters

Set parameters for specific models, such as `max_tokens`, `temperature` or
`api_base`:

```bash
jupyter lab --JupyternautExtension.model_parameters bedrock/anthropic.claude-3-5-haiku-20241022-v1:0='{"max_tokens":1024,"temperature":0.9}'
```

Each key is a model ID, exactly as it appears in the model picker or in
`initial_language_model`. Custom models use their own parameters instead.

Repeat the option to configure more than one model:

```bash
jupyter lab \
--JupyternautExtension.model_parameters bedrock/anthropic.claude-3-5-haiku-20241022-v1:0='{"max_tokens":1024,"temperature":0.9}' \
--JupyternautExtension.model_parameters ollama_chat/llama3.2='{"api_base":"http://localhost:10000"}'
```

:::{note}
Jupyternaut saves the default model and the model parameters to
`jupyter_ai/config.json` in the Jupyter data directory, so they still apply after
you remove the options.
:::

### Configuration file

The same options can be set in a JSON file:

```json
{
  "JupyternautExtension": {
    "initial_language_model": "bedrock/anthropic.claude-3-5-haiku-20241022-v1:0",
    "model_parameters": {
      "bedrock/anthropic.claude-3-5-haiku-20241022-v1:0": {
        "max_tokens": 1024,
        "temperature": 0.9
      }
    }
  }
}
```

Pass the file when you start JupyterLab:

```bash
jupyter lab --config <config-file-path>
```

Or name it `jupyter_jupyter_ai_jupyternaut_config.json` and put it in one of the
`config` directories listed by `jupyter --paths`. The options can also go in an
existing `jupyter_server_config.json` file.

```{toctree}
:hidden:

bedrock
vllm
```
