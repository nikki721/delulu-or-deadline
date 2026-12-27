# Delulu or Deadline

Turn a messy note into a numbered list of tasks and deadlines. The `delulu` CLI asks a language model to pick out concrete commitments and skip vague wishes.

**Privacy** — The CLI sends your note to Groq for processing. Leave out anything you don’t want to share with that service.

## Setup

Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/). From the project root, run

```sh
uv sync
cp -n .env.example .env
source .venv/bin/activate
```

Add your [Groq API key](https://console.groq.com/keys) to `.env` and keep the model from `.env.example`.

```dotenv
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

Run the CLI from the project root so it can find `.env`. Variables already set in your shell take precedence. Keep your API key private.

## Usage

Pass a note as a single quoted argument.

```sh
delulu "Submit my assignment tomorrow, buy groceries and maybe become a millionaire someday."
```

Example output

```text
1. Submit assignment
    Deadline: tomorrow
2. Buy groceries
    Deadline: None
```

The prompt asks the model to preserve relative deadlines like “tomorrow” and “next Monday” as written. The CLI prints `None` when a task has no deadline. If the model finds no actionable tasks, the CLI prints a short message instead of a list.

For multiline notes, use `-` to read from standard input.

```sh
printf 'Call the vet next Monday\nPick up groceries\n' | delulu -
delulu - < notes.txt
```

Run `delulu --help` to see the available arguments.

## How it works

[cli.py](src/delulu_or_deadline/cli.py) rejects blank input and passes the note to [extraction.py](src/delulu_or_deadline/extraction.py). The extractor uses the OpenAI Python SDK to call Groq’s OpenAI-compatible API. Pydantic validates the response against the [TaskExtraction schema](src/delulu_or_deadline/models.py), which contains a list of tasks, each with a required title and an optional deadline.
