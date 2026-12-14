# Smart Lost & Found Matching System

A minimal FastAPI application to report lost and found items and identify potential matches. It uses Python, Pydantic, decorators, logging, and Pytest. Includes a single HTML page rendered with Jinja2, with CSS and JavaScript that call the FastAPI endpoints. No database is required. Data is held in memory and disappears when the server restarts. This is a local demonstration, not a production service.

## Run in VS Code (Windows)

Use Python 3.11 or newer. Extract the ZIP, open the `smart_lost_found` folder in VS Code, and open its terminal. Run the following commands one at a time:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

If you have a different Python version (3.11 or newer), use `python -m venv .venv` instead of the first command. These commands do not require PowerShell activation. If using an already activated Python environment, use `python -m pip install -r requirements.txt` and `python -m uvicorn main:app --reload` directly.

Open http://127.0.0.1:8000/ in your browser to report, view, edit, delete and match items using the website. Swagger UI is still available at http://127.0.0.1:8000/docs for API testing. Stop the server with Ctrl+C. To run tests:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## API endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | / | HTML homepage |
| POST | /lost-items/ | Register lost item |
| GET | /lost-items/ | List lost items |
| GET | /lost-items/{item_id} | View lost item |
| PUT | /lost-items/{item_id} | Replace lost item details |
| DELETE | /lost-items/{item_id} | Delete lost item |
| POST | /found-items/ | Register found item |
| GET | /found-items/ | List found items |
| GET | /found-items/{item_id} | View found item |
| PUT | /found-items/{item_id} | Replace found item details |
| DELETE | /found-items/{item_id} | Delete found item |
| GET | /matches/{lost_item_id} | List potential matches |

## Example demonstration

Submit the following JSON to POST /lost-items/ and POST /found-items/:

```json
{
  "item_name": "Backpack",
  "category": "Bag",
  "brand": "Skybags",
  "color": "Black",
  "location": "Library",
  "date": "2026-12-10",
  "description": "Black backpack with two zippers"
}
```

Each POST returns an item with its generated ID. Open GET /matches/{lost_item_id} and enter the returned lost item ID. The result contains the found item, score 100 and status Strong potential match.

Matching uses exact comparisons after case normalization: category 25, brand 20, color 15, location 25 and date 15. Dates must match exactly to earn date points. Scores 80–100 are strong potential matches; 60–79 are possible matches; lower scores are excluded. Results are sorted highest first. A matching score does not prove ownership.

## Team responsibilities

- Member 1: `lost_items.py` and lost item tests.
- Member 2: `found_items.py` and found item tests.
- Member 3: `matching.py` and matching tests.
- Member 4: `main.py`, `models.py`, `storage.py`, `utils.py` and integration (including the HTML template in `templates/index.html`).
- All members: `test_app.py`, `README.md` and integration support.

## Execution flow

The HTML page or Swagger UI sends a request to FastAPI. The router validates input using the shared Pydantic models, then accesses the shared dictionaries. The matching router reads both dictionaries and calculates scores. The logging decorator records selected function calls. Pytest checks validation, CRUD, error responses, matching and integration (including the HTML template in `templates/index.html`).
