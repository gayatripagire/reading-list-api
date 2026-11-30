# Reading List API

A full-stack Reading List application built using Python and Flask. It allows users to manage their books through a REST API and a simple, responsive web interface.

## Features

- Add books with a title and author
- View all books in the reading list
- Retrieve individual books by ID
- Update book details and reading status
- Delete books
- Filter books by reading status
- Validate user input and return appropriate HTTP error responses
- Store book data in a JSON file
- Responsive frontend for desktop and mobile screens

## Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **API:** REST, HTTP methods, JSON
- **Storage:** JSON file
- **Testing:** unittest, Flask test client

## Project Structure

```text
reading-list-api/
├── app.py
├── test_app.py
├── books.json
├── requirements.txt
├── templates/
│   └── index.html
└── .gitignore
```

## Setup and Installation

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd reading-list-api
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate it on Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python app.py
   ```

7. Open `http://127.0.0.1:5000/` in your browser.

The application creates or uses `books.json` for local book storage.

## API Endpoints

| Method | Endpoint | Description | Success Code |
|---|---|---|---|
| GET | `/books` | Retrieve all books | 200 |
| GET | `/books/<id>` | Retrieve a specific book | 200 |
| POST | `/books` | Add a new book | 201 |
| PUT | `/books/<id>` | Update book details or status | 200 |
| DELETE | `/books/<id>` | Delete a book | 204 |

### Filtering Books

Filter the reading list using the status query parameter:

- `/books?status=to-read`
- `/books?status=reading`
- `/books?status=finished`

Valid reading statuses are `to-read`, `reading`, and `finished`.

## Example API Requests

### 1. Add a book

```bash
curl -X POST http://127.0.0.1:5000/books \
-H "Content-Type: application/json" \
-d "{\"title\":\"Atomic Habits\",\"author\":\"James Clear\"}"
```

### 2. Retrieve all books

```bash
curl http://127.0.0.1:5000/books
```

### 3. Update a book's status

```bash
curl -X PUT http://127.0.0.1:5000/books/1 \
-H "Content-Type: application/json" \
-d "{\"status\":\"reading\"}"
```

## Running Tests

Run the automated tests using:

```bash
python -m unittest -v
```

The tests cover book retrieval, book creation, invalid input, unknown book IDs, and deletion.

## What I Learned

- Building REST APIs using Flask
- Understanding HTTP methods and status codes
- Handling JSON requests and responses
- Implementing CRUD operations
- Validating user input and handling errors
- Connecting a frontend to a backend using JavaScript Fetch API
- Persisting data using JSON files
- Writing automated tests using Flask's test client
- Organizing a Python project using a virtual environment

## Future Improvements

- Replace JSON storage with SQLite
- Add search functionality
- Add user authentication
- Improve the interface with additional reading statistics
