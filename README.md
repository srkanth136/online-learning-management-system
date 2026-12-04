# Online Learning Management System (LMS)

An Online Learning Management System developed using **Python, Streamlit, FastAPI, and Supabase**. This application allows trainers to create and manage courses and students to explore and access available courses.

## Project Overview

The Online Learning Management System provides a platform for trainers and students to manage online learning activities.

The application follows a **3-Tier Architecture**, separating the frontend, backend, and database.

## Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Database:** Supabase (PostgreSQL)
- **API Server:** Uvicorn
- **HTTP Requests:** Requests
- **Version Control:** Git and GitHub

## Project Architecture

The project follows a 3-tier architecture:

1. **Presentation Layer:** Streamlit provides the user interface.
2. **Application Layer:** FastAPI handles API requests and business logic.
3. **Database Layer:** Supabase PostgreSQL stores and manages application data.

### Application Workflow

```text
Student / Trainer
       |
       v
Streamlit Frontend
       |
       v
FastAPI Backend
       |
       v
Business Logic
       |
       v
Supabase Database
       |
       v
API Response
       |
       v
Streamlit Frontend
```

## Features

### Authentication
- User registration and login
- Role-based access for trainers and students

### Trainer Dashboard
- Add new courses
- View created courses
- Update course details
- Delete courses
- Search and filter courses
- Manage course categories

### Student Dashboard
- Student dashboard interface
- Access course-related information

*Note: Adjust the student features above to match the functionality implemented in your project.*

## Project Structure

```text
online-learning-management-system/
│
├── project/
│   ├── app.py
│   ├── helper.py
│   ├── main.py
│   │
│   ├── backend/
│   │   └── main.py
│   │
│   └── pages/
│       ├── StudentDashboard.py
│       └── TrainerDashboard.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/srkanth136/online-learning-management-system.git
```

### 2. Navigate to the project directory

```bash
cd online-learning-management-system
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file and add your Supabase project credentials:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_key
```

Do not upload your actual `.env` file to GitHub.

### 7. Run the Backend

Navigate to the backend directory:

```powershell
cd project/backend
```

Start the FastAPI server using:

```powershell
python -m uvicorn main:fastapi_obj --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 8. Run the Frontend

Open another terminal from the repository root and run:

```powershell
python -m streamlit run project/app.py
```

The Streamlit application will open in your browser.

## Learning Outcomes

- Understanding 3-tier application architecture
- Developing REST APIs using FastAPI
- Building interactive applications using Streamlit
- Connecting Python applications with Supabase
- Performing CRUD operations
- Understanding client-server communication
- Implementing role-based access

- ## Application Screenshots

### Login Page
![Login Page](screenshot/login.png)

### Trainer Dashboard
![Trainer Dashboard](screenshot/trainer_dashboard.png)

### Courses Details
![Courses Details](screenshot/courses_details.png)

## Author

**Srikanth Bheemagani**

- GitHub: https://github.com/srkanth136
- LinkedIn: https://www.linkedin.com/in/srikanth-bheemagani-a5258732b

---

⭐ If you find this project useful, feel free to explore the repository.
