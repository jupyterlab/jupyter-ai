# Agent chat

The `jupyter-ai` package adds a chat panel to JupyterLab, where you work with
AI agents such as Claude, Codex, GitHub Copilot, Gemini, Goose, Kiro, Mistral
Vibe, OpenCode, and Pi. Jupyter AI connects to these agents through the
[Agent Client Protocol (ACP)](https://agentclientprotocol.com), and detects
them automatically when they are installed.

Agents in the chat can read and write files, run terminal commands, and work
with notebooks through the Jupyter MCP server. They ask for your permission
before they write files or run commands. You can have several chats at once,
attach files and notebook cells as context, and share a chat with other
people connected to the same server.

This page walks through:

- Installing Jupyter AI
- Installing agents
- Creating a chat in JupyterLab
- Collaborating with agents in JupyterLab

## Install Jupyter AI

Install Jupyter AI in your Python environment using `pip` or your favorite
environment manager. Jupyter AI is distributed on PyPI and Conda Forge.

````{tabs}

```{tab} pip

    pip install jupyter-ai

```

```{tab} uv

    uv pip install jupyter-ai

```

```{tab} conda

    conda install -c conda-forge jupyter-ai

```

```{tab} mamba

    mamba install -c conda-forge jupyter-ai

```

```{tab} micromamba

    micromamba install -c conda-forge jupyter-ai

```

```{tab} pixi

    pixi add jupyter-ai

```

````

(chat-install-agents)=
## Install agents

To allow users to freely choose which agents they want inside of JupyterLab,
Jupyter AI does not ship with any agent by default. You will need to install at
least one agent to get started:

To install agents, follow the official documentation for the agents you wish to
use:

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/quickstart)
- [Codex CLI](https://developers.openai.com/codex/cli)
- [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)
- [Goose](https://block.github.io/goose/docs/getting-started/installation)
- [Kilo CLI](https://kilo.ai/cli)
- [Kiro CLI](https://kiro.dev/docs/cli/installation/)
- [Mistral Vibe](https://docs.mistral.ai/mistral-vibe/introduction/install)
- [OpenCode](https://opencode.ai/docs/#install)
- [Pi](https://pi.dev/docs/latest/quickstart)

Some agents also require an additional ACP adapter or package to become
available in Jupyter AI. If your agent is listed below, you will also need to
install the corresponding package:

````{tabs}

```{tab} Claude Code

    npm install -g @agentclientprotocol/claude-agent-acp

```

```{tab} Codex

    npm install -g @agentclientprotocol/codex-acp

```

```{tab} Mistral Vibe

    uv tool install mistral-vibe
    # or
    pip install mistral-vibe

```

```{tab} Pi

    npm install -g pi-acp

```

````

:::{note}
Pi connects through [`pi-acp`](https://github.com/svkozak/pi-acp), a community
adapter, and it does not work like the other agents in two ways:

- Pi does not get the Jupyter MCP server from Jupyter AI. To let Pi work with
  notebooks, register the server in Pi one time, as described in
  {doc}`/users/terminal-agents/connect`.
- Pi does not ask for your permission before it writes files or runs commands.
:::

:::{tip}
If you use a Conda environment manager, we recommend installing the ACP agent
adapter inside your environment. Use the package manager required by the
adapter:

````{tabs}

```{tab} conda

    conda activate <env-name>
    conda install nodejs  # for npm-based adapters such as Claude Code or Codex
    npm install -g <npm-package-name>

    # or, for Python-based adapters such as Mistral Vibe
    pip install <python-package-name>

```

```{tab} mamba

    mamba activate <env-name>
    mamba install nodejs  # for npm-based adapters such as Claude Code or Codex
    npm install -g <npm-package-name>

    # or, for Python-based adapters such as Mistral Vibe
    pip install <python-package-name>

```

```{tab} micromamba

    micromamba activate <env-name>
    micromamba install nodejs  # for npm-based adapters such as Claude Code or Codex
    npm install -g <npm-package-name>

    # or, for Python-based adapters available on Conda Forge
    micromamba install -c conda-forge <conda-package-name>

```

```{tab} pixi

    pixi shell
    pixi add nodejs  # for npm-based adapters such as Claude Code or Codex
    npm install -g <npm-package-name>

    # or, for Python-based adapters available on Conda Forge, such as Mistral Vibe
    pixi add <conda-package-name>

```

````
:::

## Create a chat

Jupyter AI will automatically detect which agents are available from the
environment. You can now use Jupyter AI just by starting JupyterLab:

```
jupyter lab
```

Next, create a chat by clicking the **Chat** card in the launcher page, or the
**+** button in the chat sidebar panel:

<img src="../../_static/open-chat.png"
    alt="Screenshot showing how to open a new chat in Jupyter AI"
    width="100%"
    class="screenshot" />

:::{tip}
In Jupyter AI, chats are simply files that live in your workspace. You can
resume a chat by re-opening it as you would for any other document. You can also
create and use multiple chats simultaneously to manage different threads of
work.
:::

## Collaborate with an agent

You should now see a chat open in JupyterLab. Agents appear as **AI personas**
in every chat. You can pick an AI persona to chat with by clicking the menu in
the input toolbar and selecting an AI persona.

<img src="../../_static/persona-menu.png"
    alt="Screenshot showing the persona picker menu with available AI personas"
    width="50%"
    class="screenshot" />

:::{tip}
If you're not logged in with an agent already, the agent will not respond to
your request and instead prompt you to login.

The agent installation and authentication process will be simplified and
improved in future versions. For now, you may need to log in via the agent's
dedicated CLI in a separate terminal (opened automatically when possible), or
pass additional environment variables and restart the server.
:::

Whichever persona is selected is the one that will respond to your message.
Simply type a prompt and send a message.

<img src="../../_static/persona-reply.png"
    alt="Screenshot showing an AI persona replying to a message in Jupyter AI"
    width="75%"
    class="screenshot" />

After a brief delay, additional menus will appear after the AI persona has fully
initialized and reported its available settings. Each agent provides different
available settings, but generally these will allow you to control the model,
permission mode, effort level, and various other settings.

<img src="../../_static/model-menu.png"
    alt="Screenshot showing the model selection menu provided by an AI persona"
    width="75%"
    class="screenshot" />

Of course, agents can read files, write files, run shell commands, and even
interact with notebooks through the Jupyter MCP server. Agents will also request
permission when invoking tools, unless explicitly allowed by the controls in the
input toolbar.

<img src="../../_static/tool-call-permission-request.png"
    alt="Screenshot showing a tool call permission request from an agent"
    width="100%"
    class="screenshot" />

## Next steps

- {doc}`guide` covers the chat in detail: personas, attachments, and how
  messages reach agents.
- {doc}`tools` shows the notebook tools that agents get, and how to add your
  own MCP servers.
- {doc}`/users/jupyternaut/index` describes Jupyternaut, an optional persona
  that works with many model providers.
- To use your coding agent in a terminal next to the chat, see
  {doc}`/users/terminal-agents/index`.

```{toctree}
:hidden:

guide
tools
/users/jupyternaut/index
```
