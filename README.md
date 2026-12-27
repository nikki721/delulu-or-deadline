# Delulu or Deadline

A practice project for turning free-form notes into structured tasks with Pydantic and an LLM.

## Setup

Use Python 3.11+ and uv. From the project root, run

```sh
uv sync
cp -n .env.example .env
source .venv/bin/activate
```

The CLI currently reports the character count. It does not save your input or send it to an API.

```sh
delulu --help
delulu "Email Sam tomorrow and maybe buy milk"
printf 'Call the vet\nPick up groceries' | delulu -
```

Set `GROQ_API_KEY` in the local `.env` file and keep `GROQ_MODEL=openai/gpt-oss-120b`. Existing shell values take precedence.

## First exercise

Start in `src/delulu_or_deadline/models.py`. Compare “Email Sam tomorrow” with “Email Sam”. Sketch both expected outputs on paper. What information is always present? What should happen when timing is missing?

Write just the single-task Pydantic model and try constructing both examples locally. Leave the response model, prompt, API, validation rules and error handling for later.
