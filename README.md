# Osdag Authentication Task

A custom authentication and session management API built using Python, FastAPI, PostgreSQL, JWT, and Bcrypt.

## Features

- User registration
- Secure password hashing using Bcrypt
- User login
- JWT-based authentication
- Protected user endpoint
- Server-side session tracking
- Logout with session revocation
- PostgreSQL database integration
- API testing using Postman

---

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Passlib
- Bcrypt
- PyJWT
- Python Dotenv
- Uvicorn
- Postman

---

## Project Structure

```text
project/
│
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   └── users.py
│   │
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
## Installation
- 1. Clone the repository
 git clone https://github.com/mindx1/osdag-login-task
 cd YOUR_PROJECT_FOLDER

- 2. Create a virtual environment
 python -m venv venv
 Activate it on Windows:
 venv\Scripts\activate

- 3. Install dependencies
 pip install -r requirements.txt

##Environment Variables

 Create a .env file in the project root:

 DATABASE_URL=postgresql://USERNAME:PASSWORD@localhost:5432/osdag_auth
 JWT_SECRET=your_long_random_secret
 JWT_ALGORITHM=HS256
 JWT_EXPIRE_MINUTES=30

 Do not upload the real .env file to GitHub.

##Running the Application

- Start the FastAPI server:
 uvicorn app.main:app --reload

-The application will run at:
 http://127.0.0.1:8000

##Authentication Flow
Register
   ↓
Password hashed using Bcrypt
   ↓
User stored in PostgreSQL
   ↓
Login
   ↓
Password verified
   ↓
Generate JTI
   ↓
Generate JWT
   ↓
Store session in PostgreSQL
   ↓
Return JWT
   ↓
Access protected endpoint
   ↓
Verify JWT and session
   ↓
Return user information
   ↓
Logout
   ↓
Session revoked
   ↓
Token access denied
