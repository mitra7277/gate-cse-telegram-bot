# GATE CSE Preparation Bot

Python Telegram bot for topic practice, exam-style scoring, mock tests and revision of missed questions.

The bot turns a wrong answer into a revision queue. A learner can practise a topic, review previous attempts and revisit questions that need more work.

## How it works

- Score single-answer questions with negative marking and require exact selections for multiple-answer questions.
- Sample questions for a mock session and calculate a score from recorded responses.
- Use SQLAlchemy to store attempts and derive topic-level progress.

```mermaid
flowchart TD
    Q[Question bank] --> B[Telegram handlers]
    B --> E[Scoring rules]
    E --> D[(SQLite)]
    D --> P[Progress and revision]
    P --> B
```

## Run locally

Use Python 3.13 in an activated virtual environment. From the repository root install the packages and initialize the local tables.

```sh
python -m pip install -r requirements.txt
python -c "from src.database import init_db; init_db()"
```

For interactive use, supply `TELEGRAM_BOT_TOKEN` through your local process environment and run `python -m src.bot`. The default database is SQLite. Stick to the bundled question bank for offline development.

## Verify the result

```sh
python -m pytest -q
```

The tests run scoring examples, mock selection and in-memory database operations without Telegram polling. Inspect the partial multiple-selection case in [the evaluation suite](tests/test_evaluation.py).

## Code guide

Follow [handlers](src/handlers.py) into [answer evaluation](src/evaluation.py), [mock scoring](src/mock_tests.py) and [progress reports](src/progress.py). The [question bank](data/questions.json) provides the local data.

## Scope

Question generation is optional and depends on a separately configured external service. The offline tests do not verify Telegram delivery or generated question quality.
