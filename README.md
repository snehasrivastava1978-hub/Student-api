# Student Management REST API

A simple, beginner-friendly RESTful API built with **FastAPI** to perform basic CRUD (Create, Read, Update, Delete) operations on a list of students.

## 🚀 Features

* **Welcome Endpoint:** A root greeting route to verify the server is running.
* **View All Students:** Retrieve the complete list of stored students.
* **Search by ID:** Fetch details of a specific student using their unique ID.
* **Add a Student:** Append a new student record to the list.
* **Update a Student:** Modify an existing student's details by ID.
* **Delete a Student:** Remove a student record from the list by ID.

## 🛠️ Tech Stack

* **Python 3.x**
* **FastAPI** – Modern, fast web framework for building APIs.
* **Pydantic** – Data validation (used inside `models.py`).
* **Uvicorn** – ASGI web server to run the application.

## 📂 Project Structure

```text
├── main.py          # FastAPI application and route definitions
├── models.py        # Pydantic model definition for Students
└── README.md        # Project documentation
```

## ⚙️ Installation & Setup

1. **Clone the repository** (or navigate to your project folder):
   ```bash
   git clone <your-repository-url>
   cd <your-project-folder>
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install fastapi uvicorn
   ```

## ▶️ Running the Application

Start the local development server using Uvicorn (assuming your code is saved in `main.py`):

```bash
uvicorn main:app --reload
```

Once running, the API will be available at:
* **Base URL:** `http://127.0.0.1:8000`
* **Interactive API Docs (Swagger UI):** `http://127.0.0`
* **Alternative Docs (ReDoc):** `http://127.0.0`

## 📌 API Endpoints

| HTTP Method | Endpoint | Description | Request Body Example |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Returns a welcome message | *None* |
| `GET` | `/Students` | Retrieves all students | *None* |
| `GET` | `/Students/{id}` | Retrieves a student by `id` | *None* |
| `POST` | `/Students` | Adds a new student | `{"id": 2, "name": "Aarav"}` |
| `PUT` | `/Students/{id}` | Updates an existing student by `id` | `{"id": 1, "name": "Shreya Sharma"}` |
| `DELETE` | `/Students/{id}` | Deletes a student by `id` | *None* |

## 🧪 Example Usage

### Add a New Student (`POST /Students`)
**Request Body:**
```json
{
  "id": 5,
  "name": "Ananya"
}
```
**Response:**
```json
"student added successfully"
```

### Get Student by ID (`GET /Students/1`)
**Response:**
```json
{
  "id": 1,
  "name": "Shreya"
}
```

## 📝 Notes
* Data is currently stored **in-memory** using a Python list. Restarting the server will reset the list back to its initial state (`Shreya` and `Riya`).

## Author
* **Sneha Srivastava** - [GitHub](https://github.com/snehasrivastava1978-hub)
