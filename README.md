# ReactAgent

A minimal **ReAct-style agent** built with [LangChain](https://python.langchain.com/) and [Anthropic Claude](https://www.anthropic.com/) that answers product price and discount queries by calling dedicated tools instead of guessing.

The agent is grounded in a strict system prompt that forbids the LLM from assuming prices or discounts — every calculation must go through a tool call.

## Features

- ReAct tool-calling loop with configurable max iterations
- Anthropic Claude via `init_chat_model` (provider-agnostic)
- Dedicated tools for product lookup and discount application
- [LangSmith](https://smith.langchain.com/) tracing enabled via `@traceable`
- Environment-based configuration through `.env`
- `pytest` coverage with HTML reports

## Project Structure

```
ReactAgent/
├── data/
│   ├── products_data.py     # Product prices & discount codes
│   └── prompt_data.py       # System + human prompts
├── lib/
│   ├── agent/
│   │   └── langchain_setup.py   # LangchainSetup + agent loop
│   └── tools_lib/
│       └── tools_component.py   # @tool definitions
├── test/
│   └── test_run_agent.py    # pytest fixture + agent test
├── .env                     # API keys & config (not committed)
├── pyproject.toml
└── README.md
```

## Prerequisites

- Python `>=3.11`
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`
- An Anthropic API key
- (Optional) A LangSmith API key for tracing

## Setup

```powershell
# Clone
git clone https://github.com/ASK201802/ReactAgent.git
cd ReactAgent

# Create venv & install dependencies
uv sync

# Activate venv (PowerShell)
.\.venv\Scripts\activate.ps1
```

## Configuration

Create a `.env` file at the repo root:

```env
ANTHROPIC_API_KEY=sk-ant-...
LLM_MODE=cloud
LANG_CHAIN_LLM_MODEL=claude-haiku-4-5-20251001
LANG_CHAIN_LLM_TYPE=anthropic
TEMPERATURE=0

# Optional LangSmith tracing
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
LANGSMITH_API_KEY=lsv2_pt_...
LANGSMITH_PROJECT=ReactAgent
```

## Usage

```python
from lib.agent.langchain_setup import LangchainSetup
from data.prompt_data import SYSTEM_PROMPT, HUMAN_PROMPT

agent = LangchainSetup()
result = agent.run_agent([SYSTEM_PROMPT, HUMAN_PROMPT])
print(result)
```

## Tools

- **`get_products_price(product: str) -> float`** — returns the price of a product from the catalog.
- **`get_products_price_with_discount(product: str, discount_code: str) -> float`** — returns the price after applying a discount code.

Products and discount codes are defined in `data/products_data.py`.

## Running Tests

```powershell
pytest .\test\test_run_agent.py --html=report.html --self-contained-html -s
```

The `-s` flag will show the agent's debug output (iterations, tool calls, results).

## How It Works

1. `run_agent(messages)` initializes the chat LLM and binds the tools.
2. It invokes the LLM with the current message history.
3. If the LLM responds with tool calls, each is executed and the result is appended as a `ToolMessage`.
4. The loop continues until the LLM returns a final answer (no tool calls) or `MAX_ITERATIONS` is reached.

## License

MIT
