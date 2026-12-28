# Install Developer Kit

Choose **Codex CLI** or **Claude Code** and follow one installation method below. The review hook requires Python 3.11 or newer. No Python packages are needed. On Windows, install Git for Windows with Git Bash for the Claude Code hook.

## Online from GitHub

Install Git and authenticate with an account that can read [m0hamed-ux/developer-kit](https://github.com/m0hamed-ux/developer-kit). Run the commands for your CLI in a terminal.

### Codex

```sh
codex plugin marketplace add https://github.com/m0hamed-ux/developer-kit.git --ref main
codex plugin add developer-kit@developer-kit-dev
```

### Claude Code

```sh
claude plugin marketplace add https://github.com/m0hamed-ux/developer-kit.git
claude plugin install developer-kit@developer-kit-dev
```

## Offline from a local copy

1. On a connected computer, [download the ZIP](https://github.com/m0hamed-ux/developer-kit/archive/refs/heads/main.zip) or copy the entire repository.
2. Transfer it to the offline computer and extract it to a permanent folder. Include the hidden `.agents`, `.codex-plugin`, and `.claude-plugin` directories.
3. Open a terminal in the folder containing `hooks` and `skills`. Run the commands for your CLI.

### Codex

```sh
codex plugin marketplace add .
codex plugin add developer-kit@developer-kit-dev
```

### Claude Code

```sh
claude plugin marketplace add ./
claude plugin install developer-kit@developer-kit-dev
```

## Verify the installation

**Codex** — Run `codex plugin list --marketplace developer-kit-dev` and confirm that Developer Kit is installed and enabled. Review and trust the hook in **Settings → Hooks** or through `/hooks` in the CLI. Start a new chat.

**Claude Code** — Run `claude plugin list` and confirm that `developer-kit@developer-kit-dev` is enabled. Start a new session or run `/reload-plugins` in an existing session. Check that `/developer-kit:plan-change` appears in the slash-command menu.
