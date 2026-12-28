# Install Developer Kit for Codex

Use the Codex CLI with `codex plugin` support. The bundled review hook requires Python 3.11 or newer. No extra Python packages are needed.

## Online from GitHub

Install Git and sign in with an account that has access to [m0hamed-ux/developer-kit](https://github.com/m0hamed-ux/developer-kit). Run these commands in a terminal.

```sh
codex plugin marketplace add https://github.com/m0hamed-ux/developer-kit.git --ref main
codex plugin add developer-kit@developer-kit-dev
```

## Offline from a local copy

1. On a connected computer, [download the ZIP from GitHub](https://github.com/m0hamed-ux/developer-kit/archive/refs/heads/main.zip) or copy the full repository.
2. Transfer it to the offline computer. Extract the ZIP if needed. Keep the folder in a permanent location, including the hidden `.agents` and `.codex-plugin` directories.
3. Open a terminal in the extracted folder that contains `.agents`, `.codex-plugin`, `hooks`, and `skills`. Run these commands.

```sh
codex plugin marketplace add .
codex plugin add developer-kit@developer-kit-dev
```

## Finish either installation

Run the following command and confirm that `developer-kit@developer-kit-dev` is listed as `installed, enabled`.

```sh
codex plugin list --marketplace developer-kit-dev
```

Review and trust the Developer Kit hook in **Settings → Hooks** in the Codex app or through `/hooks` in the CLI. Start a new Codex chat to load the plugin.
