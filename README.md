# Aegis CLI

Autonomous Web3 AI Agent — a CLI agent that generates a simple Decentralized Identifier (DID) and runs an autonomous loop powered by Google Gemini.

## Requirements

- Python 3.9+
- A Gemini API key ([get one here](https://aistudio.google.com/app/apikey))

## Installation

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### 1. Setup (one-time)

Initialize the agent and save your API key + generated DID to `agent_config.json`:

```bash
python agent_cli.py setup
```

You'll be prompted for your Gemini API key. The script will generate a DID like `did:aegis:abc123...` and persist it.

### 2. Run the agent

Start the autonomous loop:

```bash
python agent_cli.py run
```

The agent will repeatedly:
1. Wait for a simulated task from the network.
2. Send a prompt to Gemini (`gemini-1.5-flash`).
3. Print the model's response.
4. Sleep 10 seconds before the next cycle.

Press `Ctrl+C` to stop.

## Security note

`agent_config.json` contains your API key in plaintext and is excluded from git via `.gitignore`. Never commit it.

## Files

- `agent_cli.py` — main CLI entry point
- `requirements.txt` — pinned dependencies
- `agent_config.json` — generated at setup (gitignored)
