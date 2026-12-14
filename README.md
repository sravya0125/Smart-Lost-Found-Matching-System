
# Smart Lost & Found Matching System

## Project Overview

The Smart Lost & Found Matching System is a web-based application developed using Python and FastAPI to simplify the process of reporting lost and found belongings.

The application allows users to register lost and found items, view existing records, update item details, delete records and identify potential matches using a weighted attribute matching algorithm.

The system compares item details such as category, brand, colour, location and date to calculate a matching score out of 100.

The project demonstrates Advanced Python concepts, REST API development, frontend and backend integration, data validation, logging, decorators and automated testing.

---

## Problem Statement

People frequently lose personal belongings such as mobile phones, wallets, bags, ID cards and other valuable items.

Traditional lost and found methods involve manual searching and communication, which can be difficult and time-consuming.

This project provides a centralized platform where users can report lost and found items and identify potential matches based on their attributes.

---

## Project Objectives

- Simplify lost and found item reporting.
- Reduce manual searching efforts.
- Identify potential matches using weighted scoring.
- Implement CRUD operations using REST APIs.
- Validate user input using Pydantic.
- Demonstrate Advanced Python programming concepts.
- Integrate a web interface with the backend.
- Verify application functionality through automated testing.

---

## Project Features

### Lost Item Management

- Register lost items.
- View all lost items.
- Retrieve a specific lost item using its ID.
- Update lost item details.
- Delete lost item records.

### Found Item Management

- Register found items.
- View all found items.
- Retrieve a specific found item using its ID.
- Update found item details.
- Delete found item records.

### Matching System

- Compare lost items with available found items.
- Calculate matching scores.
- Classify potential matches.
- Sort matching results in descending order.
- Exclude items with scores below 60.

### Additional Features

- Interactive HTML-based user interface.
- Automatic generation of item IDs.
- Pydantic input validation.
- Decorator-based logging.
- Exception handling.
- Interactive Swagger API documentation.
- Automated testing using Pytest.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend framework and REST APIs |
| Pydantic | Data validation and models |
| Uvicorn | Application server |
| Jinja2 | HTML template rendering |
| HTML | Website structure |
| CSS | Website styling |
| JavaScript | Frontend interactions and API communication |
| Decorators | Reusable function functionality |
| Logging | Application monitoring |
| Pytest | Automated testing |
| HTTPX | API testing support |
| Git | Version control |
| GitHub | Source code hosting |
| VS Code | Development environment |

---

## Advanced Python Concepts Used

- Decorators
- Logging
- Lambda functions
- Generator expressions
- Iterators
- Exception handling
- Dictionaries
- Functions
- Inheritance
- Type hints
- Dictionary unpacking
- Modular programming
- Pytest fixtures
- Parameterized testing

---

## Project Structure

```text
smart_lost_found/
│
├── main.py
├── models.py
├── storage.py
├── lost_items.py
├── found_items.py
├── matching.py
├── utils.py
├── test_app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    └── index.html
```

---

## File Description

| File | Description |
|---|---|
| main.py | Creates the FastAPI application and connects all routers |
| models.py | Defines Pydantic models and validates input |
| storage.py | Maintains shared in-memory dictionaries |
| lost_items.py | Handles lost item CRUD operations |
| found_items.py | Handles found item CRUD operations |
| matching.py | Implements the weighted matching algorithm |
| utils.py | Implements decorators and logging |
| test_app.py | Contains automated test cases |
| requirements.txt | Contains required Python dependencies |
| README.md | Contains project documentation |
| .gitignore | Excludes unnecessary files from Git |
| templates/index.html | Contains HTML, CSS and JavaScript |

---

## System Architecture

```text
                 USER
                   |
                   v
        HTML + CSS + JavaScript
                   |
                   v
          FastAPI Application
               main.py
                   |
        -------------------------
        |           |           |
        v           v           v
    Lost Items  Found Items   Matching
        |           |           |
        -------------------------
                   |
                   v
          Shared In-Memory
               Storage
```

Supporting components:

- Pydantic models validate input and define responses.
- Decorators and logging monitor selected functions.
- Pytest verifies application functionality.

---

## Project Workflow

1. The user opens the website.
2. The user reports a lost or found item.
3. JavaScript sends the request to FastAPI.
4. Pydantic validates the submitted data.
5. The system generates a unique ID within the relevant item collection.
6. The item is stored in an in-memory dictionary.
7. The user selects the Find Matches option.
8. The matching algorithm compares the attributes.
9. Matching scores are calculated.
10. Potential matches are sorted and displayed.

---

## Matching Algorithm

The project uses a rule-based weighted attribute matching algorithm.

The following attributes are compared:

| Attribute | Weight |
|---|---:|
| Category | 25 |
| Brand | 20 |
| Colour | 15 |
| Location | 25 |
| Date | 15 |
| Total | 100 |

The algorithm performs exact comparisons after normalizing values to remove surrounding spaces and ignore case differences.

Dates must match exactly to receive date points.

Item name and description are stored but are not included in the matching score.

### Match Classification

| Matching Score | Classification |
|---|---|
| 80–100 | Strong potential match |
| 60–79 | Possible match |
| Below 60 | Excluded from matching results |

### Example Score Calculation

If all five attributes match:

```text
Category = 25
Brand    = 20
Colour   = 15
Location = 25
Date     = 15

Total    = 100
```

Result: Strong potential match.

If the colour is different:

```text
Category = 25
Brand    = 20
Colour   = 0
Location = 25
Date     = 15

Total    = 85
```

Result: Strong potential match.

The matching score indicates similarity between reports and does not prove ownership of an item.

---

## Installation and Setup

### Prerequisites

- Python 3.11 or newer
- PIP
- Visual Studio Code
- Git
- Web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/sravya0125/Smart-Lost-Found-Matching-System.git
```

### Step 2: Open the Project Folder

```bash
cd Smart-Lost-Found-Matching-System
```

Open the project folder in VS Code.

### Step 3: Create a Virtual Environment

```powershell
py -3.11 -m venv .venv
```

Alternatively:

```powershell
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

If PowerShell activation is unavailable, use:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## Running the Application

Execute the following command from the project folder with the virtual environment activated:

```powershell
python main.py
```

The FastAPI server starts and the website automatically opens in the default browser using the browser-opening functionality in main.py.

Alternatively, start the application using Uvicorn:

```powershell
python -m uvicorn main:app --reload
```

### Website

http://127.0.0.1:8000/

### Swagger API Documentation

http://127.0.0.1:8000/docs

### Stop the Application

Press Ctrl + C in the server terminal.

---

## REST API Endpoints

### Home

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Open the HTML homepage |

### Lost Item Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /lost-items/ | Register a lost item |
| GET | /lost-items/ | Retrieve all lost items |
| GET | /lost-items/{item_id} | Retrieve a particular lost item |
| PUT | /lost-items/{item_id} | Update a lost item |
| DELETE | /lost-items/{item_id} | Delete a lost item |

### Found Item Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /found-items/ | Register a found item |
| GET | /found-items/ | Retrieve all found items |
| GET | /found-items/{item_id} | Retrieve a particular found item |
| PUT | /found-items/{item_id} | Update a found item |
| DELETE | /found-items/{item_id} | Delete a found item |

### Matching

| Method | Endpoint | Description |
|---|---|---|
| GET | /matches/{lost_item_id} | Retrieve potential matching items |

---

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Item created successfully |
| 404 | Requested item not found |
| 422 | Input validation error |

---

## Example API Demonstration

### Register a Lost Item

Endpoint:

```text
POST /lost-items/
```

Request body:

```json
{
  "item_name": "Mobile Phone",
  "category": "Electronics",
  "brand": "Samsung",
  "color": "Black",
  "location": "College",
  "date": "2026-12-11",
  "description": "Lost my Samsung mobile"
}
```

Expected response status: 201 Created.

The response contains the registered item details and a generated ID.

### Register a Found Item

Endpoint:

```text
POST /found-items/
```

Request body:

```json
{
  "item_name": "Mobile Phone",
  "category": "Electronics",
  "brand": "Samsung",
  "color": "Black",
  "location": "College",
  "date": "2026-12-11",
  "description": "Found a Samsung mobile"
}
```

Expected response status: 201 Created.

### Find Matching Items

Endpoint:

```text
GET /matches/{lost_item_id}
```

Enter the generated lost item ID.

Example response:

```json
[
  {
    "found_item": {
      "item_name": "Mobile Phone",
      "category": "Electronics",
      "brand": "Samsung",
      "color": "Black",
      "location": "College",
      "date": "2026-12-11",
      "description": "Found a Samsung mobile",
      "id": 1
    },
    "score": 100,
    "status": "Strong potential match"
  }
]
```

The generated item IDs may vary depending on previously registered items.

---

## Frontend Implementation

The frontend is implemented using HTML, CSS and JavaScript within the templates/index.html file.

- HTML creates the report form and display sections.
- CSS controls the design and layout.
- JavaScript communicates with FastAPI using HTTP requests.
- Jinja2 serves the HTML page through the backend.

The website contains:

- Lost item counter
- Found item counter
- Item registration form
- Lost items section
- Found items section
- Edit and delete buttons
- Find Matches button
- Potential matching results

---

## Data Validation

Pydantic is used to define common data models and validate user input.

The item model contains the following fields:

- item_name
- category
- brand
- color
- location
- date
- description

The description field is optional.

Invalid input is rejected with an appropriate validation response.

---

## Database and Storage

The project uses in-memory Python dictionaries instead of an external database.

Separate dictionaries are maintained for lost items and found items.

Item IDs are generated using Python iterators.

No SQL, SQLite, MySQL or PostgreSQL database is required.

All stored records are cleared when the application server restarts.

---

## Environment Variables

No environment variables, API keys, authentication credentials or external database configuration are required to execute the current project.

---

## Decorators and Logging

The project uses a reusable logging decorator implemented in utils.py.

The decorator records selected function calls and logs exceptions without changing the original function logic.

Logging helps monitor:

- Item registration
- Item updates
- Item deletion
- Matching operations
- Application errors

Log messages are displayed in the application terminal.

---

## Automated Testing

Pytest is used to verify the functionality of the application.

Run the tests using:

```powershell
python -m pytest -v
```

Alternatively:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

### Test Cases

| Test Case | Result |
|---|---|
| Home page test | PASSED |
| Lost item CRUD operations | PASSED |
| Found item CRUD operations | PASSED |
| Lost item validation | PASSED |
| Found item validation | PASSED |
| Matching and integration | PASSED |
| Unknown lost item handling | PASSED |

### Test Results

```text
Total Test Cases : 7
Passed           : 7
Failed           : 0
Warnings         : 1
```

Recorded execution result:

```text
7 passed, 1 warning in 6.84s
```

The warning is a dependency deprecation warning related to Starlette and AnyIO. It does not indicate a failed test.

---

## Team Members and Contributions

Team: DS_21_Team_14

Batch: DS-HYD-021

Module: Advanced Python

Institute: Codegnan

| Team Member | Responsibility | Files |
|---|---|---|
| Gowini Sravya | Main application, common models, storage, logging and frontend integration | main.py, models.py, storage.py, utils.py, index.html |
| Nimmala Sai Rishitha | Lost item management and testing | lost_items.py |
| Nikshiptha | Found item management and testing | found_items.py |
| Erroju Varshitha | Matching algorithm and testing | matching.py |

Shared responsibilities include integration testing, documentation, project demonstration and presentation.

---

## Project Limitations

- Data is stored temporarily in memory.
- Records disappear when the server restarts.
- Matching is based on predefined rules.
- No user authentication is implemented.
- No image-based matching is available.
- A matching score does not confirm item ownership.
- The application is intended for local demonstration, not production use.

---

## Future Enhancements

- Permanent database integration.
- User registration and authentication.
- Image recognition for item matching.
- Machine learning-based similarity matching.
- Email and mobile notifications.
- Improved location and date comparison.
- Cloud deployment.
- Admin dashboard.
- Mobile application development.

---

## Conclusion

The Smart Lost & Found Matching System provides a simple and functional solution for reporting lost and found belongings and identifying potential matches using a weighted scoring algorithm.

The project demonstrates practical implementation of Advanced Python concepts, FastAPI, REST APIs, Pydantic validation, decorators, logging, frontend integration and automated testing.

The application successfully passed all seven automated test cases during the recorded test execution.

---

## Project Developed By

Codegnan - Advanced Python

Team DS_21_Team_14

- Gowini Sravya
- Erroju Varshitha
- Nimmala Sai Rishitha
- Nikshiptha

Thank you for visiting our project repository.
