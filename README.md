# MyFinBud

AI-powered financial transaction analyzer starter backend using FastAPI.

## Project structure

```text
MyFinBudAI/
├── app/
│   ├── main.py
│   ├── models/
│   │   └── transaction.py
│   ├── routes/
│   │   └── analyze.py
│   ├── services/
│   │   └── transaction_service.py
│   └── utils/
│       └── csv_utils.py
├── tests/
│   └── test_analyze.py
├── main.py
├── requirements.txt
└── README.md
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

API docs: `http://127.0.0.1:8000/docs`

## Endpoint

`POST /analyze`

Supports either:
- `file_path` form field (path to a CSV file on server)
- `file` form field (CSV upload)

Returns:
- categorized transactions
- summary of total spend per category

## Future-ready extension points

- Replace placeholder categorization with DistilBERT (Hugging Face)
- Add MongoDB persistence layer
- Add LLM insights (Gemini/Ollama)
