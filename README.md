# 📝 React + FastAPI Todo List App

A full-stack **Todo List** application built using **React (Frontend)** and **FastAPI (Backend)**, demonstrating smooth integration between modern frontend and backend technologies.

---

## 🚀 Project Overview

This project showcases:

- ✅ **React-FastAPI Integration**
- 🔗 **API Client Setup with Axios**
- 🔄 **Full CRUD Operations (Create, Read, Update, Delete)**
- 🔁 **State Synchronization Between UI & API**
- ⚙️ **Error Boundaries for Robust Handling**

Frontend runs on **port 3000**, and backend runs on **port 8000**.

---

## 📂 Folder Structure

react-fastapi-example/
│
├── frontend/ # React Frontend (port 3000)
│ ├── public/
│ │ └── index.html
│ ├── src/
│ │ ├── App.jsx # Main component
│ │ ├── index.js # React entry point
│ │ ├── api/
│ │ │ └── client.js # Axios setup to connect FastAPI
│ │ └── components/
│ │ └── TodoList.jsx # Todo list rendering & actions
│ ├── package.json
│ └── .gitignore
│
├── backend/ # FastAPI Backend (port 8000)
│ ├── app/
│ │ ├── main.py # Entry point with API routes
│ │ ├── models.py # Database models
│ │ ├── schemas.py # Pydantic schemas for validation
│ │ ├── crud.py # CRUD logic for todos
│ │ └── database.py # SQLite database connection
│ ├── requirements.txt
│ ├── todos.db
│ └── .gitignore
│
├── .gitignore # Global ignore
└── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Backend (FastAPI)

### 🔧 Setup
```bash
cd backend
python -m venv venv
source venv/Scripts/activate  # (Windows)
pip install -r requirements.txt
▶️ Run the server
bash
Copy code
uvicorn app.main:app --reload
API runs on: http://127.0.0.1:8000

Example endpoints:

GET /todos → Get all todos

POST /todos → Create new todo

PUT /todos/{id} → Update a todo

DELETE /todos/{id} → Delete a todo

💻 Frontend (React)
🔧 Setup
bash
Copy code
cd frontend
npm install
npm start
React app runs on: http://localhost:3000

🔗 React–FastAPI Integration
The frontend communicates with FastAPI through a custom Axios client.

frontend/src/api/client.js:

javascript
Copy code
import axios from "axios";

export default axios.create({
  baseURL: "http://127.0.0.1:8000",
});
🧠 CRUD Operations Flow
Operation	Frontend Action	Backend Route	Description
Create	Add Todo Button	POST /todos	Adds new todo to DB
Read	Fetch on Load	GET /todos	Fetches all todos
Update	Toggle/ Edit	PUT /todos/{id}	Updates todo’s completion
Delete	Delete Button	DELETE /todos/{id}	Removes todo

🔄 State Synchronization
React uses useState and useEffect to keep UI synced with backend data.

Whenever CRUD actions occur, React triggers an API call and updates state accordingly.

🛡️ Error Boundaries
Handled gracefully in the frontend with:

API errors (network/database) caught in try-catch blocks.

Fallback UI or console messages shown to keep app stable.

📜 Tech Stack
Frontend:

React (Vite or CRA)

Axios

CSS

Backend:

FastAPI

SQLAlchemy

SQLite

Pydantic

🤝 How It Works
User interacts with the React UI (add/delete/update todo).

Frontend calls FastAPI using Axios.

FastAPI processes request → CRUD in SQLite.

Response returned → React updates its state.

UI always stays in sync with database.

🧩 Example Run
Start backend:

bash
Copy code
cd backend
uvicorn app.main:app --reload
Start frontend:

bash
Copy code
cd frontend
npm start
Then open → http://localhost:3000

📘 Author
👤 Shaik Sumaiah
💻 Full Stack Developer
📧 [YourEmail@example.com]
🌐 GitHub: shaiksumaiah

⭐ Conclusion
This project demonstrates a clean and efficient way to connect React (frontend) with FastAPI (backend) using RESTful APIs, maintaining a simple architecture while ensuring smooth state synchronization and reliable CRUD functionality.

yaml
Copy code
