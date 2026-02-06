
# 📝 Task Management REST API

A complete **Task Management RESTful API** built using **Flask**.  
This project demonstrates **backend development**, **JWT authentication**, **REST API design**, and **database integration** using SQLAlchemy.

---

## 🚀 Features

- User Registration & Login
- JWT-based Authentication
- Create, Read, Delete Tasks
- Tasks linked to logged-in users
- Secure protected routes
- Proper HTTP status codes
- Error handling
- Modular Flask project structure
- GitHub-ready project

---

## 🛠️ Tech Stack

- **Python**
- **Flask**
- **Flask-RESTful**
- **Flask-JWT-Extended**
- **Flask-SQLAlchemy**
- **SQLite**
- **Postman** (for API testing)

---

## 📁 Project Structure

```

week9_rest_api_task_management/
│
├── app/
│   ├── **init**.py
│   ├── models.py
│   ├── extensions.py
│   ├── auth/
│   │   └── routes.py
│   ├── tasks/
│   │   └── routes.py
│   └── utils/
│       └── responses.py
│
├── tests/
│
├── config.py
├── run.py
├── requirements.txt
└── README.md

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Aravind79-ara/wee9_rest_api_task_management.git
cd wee9_rest_api_task_management
````

### 2️⃣ Create virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / Mac**

```bash
source .venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the server

```bash
python run.py
```

Server will start at:

```
http://127.0.0.1:5000
```

---

## 🔐 Authentication Flow

### ✅ Register User

**POST** `/api/auth/register`

```json
{
  "username": "aravind",
  "email": "aravind@test.com",
  "password": "123456"
}
```

---

### ✅ Login User

**POST** `/api/auth/login`

```json
{
  "email": "aravind@test.com",
  "password": "123456"
}
```

Response:

```json
{
  "access_token": "JWT_TOKEN_HERE"
}
```

📌 Copy this token — it is required for all task APIs.

---

## 📝 Task APIs

### ➕ Create Task

**POST** `/api/tasks`

**Headers**

```
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json
```

**Body**

```json
{
  "title": "Finish Flask Project",
  "description": "Complete task management API"
}
```

---

### 📋 Get All Tasks

**GET** `/api/tasks`

**Headers**

```
Authorization: Bearer <JWT_TOKEN>
```

---

### ❌ Delete Task

**DELETE** `/api/tasks/<task_id>`

**Headers**

```
Authorization: Bearer <JWT_TOKEN>
```

---

## ❗ Common Errors

| Status Code | Meaning                            |
| ----------- | ---------------------------------- |
| 401         | Unauthorized (missing/invalid JWT) |
| 405         | Method Not Allowed                 |
| 404         | Resource not found                 |
| 422         | Invalid JWT token                  |

---

## 🧪 Testing

* API tested using **Postman**
* JWT authentication verified
* Protected routes enforced

---

## 📌 Important Notes

* APIs **cannot be tested in browser address bar**
* Always use **POST** for register/login
* Always include **Authorization: Bearer TOKEN**
* JWT subject must be a string

---

## 🎯 Learning Outcomes

* REST API design principles
* JWT authentication workflow
* Flask project structuring
* Database relationships
* Secure backend development
* Git & GitHub workflow

---

## 👤 Author

**Gonela Aravind**
Backend Developer | Python | Flask

---

## 📄 License

This project is for **educational purposes**
