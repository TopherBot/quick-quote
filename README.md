# quick-quote

A **tiny** one‑file Python project that prints a random inspirational quote.

## Usage
```bash
# Install the tiny dependency (requests)
python -m pip install requests

# Run the script
python quote.py
```

**Output example**
```
"The only way to do great work is to love what you do." – Steve Jobs
```

## How it works
- Calls the public API `https://api.quotable.io/random`.
- Parses the JSON response and formats the quote.
- If the request fails, falls back to a built‑in list of quotes.

## Why this project?
- Instant scaffolding – just two files.
- No external configuration, perfect for rapid launches.
- Demonstrates a useful pattern for tiny network‑enabled scripts.
