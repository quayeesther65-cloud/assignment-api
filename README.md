# Assignment API

A simple backend API built with FastAPI that lets students create,view and delete assignment. Assignments are stored in memory while the app is running. No database is required for this project.

##  The Requirements

* Python 3.13 or later
* FastAPI
* Uvicorn

## Installation

1. Download the project.

2. Open the project folder in your terminal.

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment.

On Windows:

```powershell
.\.venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install fastapi uvicorn
```

## Running the API

Start the FastAPI server with:

```bash
uvicorn main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

You can access the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint            | Description          |
| ------ | ------------------- | -------------------- |
| GET    | `/assignments`      | Get all assignments  |
| GET    | `/assignments/{id}` | Get one assignment   |
| POST   | `/assignments`      | Create an assignment |
| DELETE | `/assignments/{id}` | Delete an assignment |

## Example Request

### Create an Assignment

**POST `/assignments`**

Request body:

```json
{
  "title": "Complete FastAPI exercise",
  "due_date": "2026-08-30",
  "done": false
}
```

The API creates the assignment, gives it an ID, stores it in memory, and returns the created assignment.

## Validation

The API validates assignment data using Pydantic `Field()` rules.

For example, the assignment title must contain at least 3 characters and cannot be longer than 100 characters.

Invalid data returns a `422 Unprocessable Entity` response.

## Error Handling

If an assignment with the requested ID does not exist, the API returns a `404 Not Found` response.

## Project Structure

```text
assignment-api/
│
├── .venv/
├── main.py
├── assignment.py
└── README.md
```
