<<<<<<< HEAD
# 📝 Django Todo List – Task Manager

A simple and user-friendly **Todo List / Task Manager web application** built using Python and Django. This project helps users organize daily activities, manage tasks, track progress, and improve productivity.

## 🚀 Features

- Create, Read, Update, and Delete (CRUD) tasks
- User Registration and Login Authentication
- Task Title and Description
- Task Category Management
- Task Priority (Low, Medium, High)
- Task Status (To Do, In Progress, Completed)
- Task Creation and Update Date Tracking
- Due Date and Completed Date
- Search tasks by title
- Filter tasks by Status, Priority, and Category
- Pagination for task listing
- Dashboard with task statistics
- Completion Progress Percentage
- Bulk Delete Tasks
- Django Admin Panel for task management
- Success and Error Messages
- Responsive and user-friendly interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Django | Backend Framework |
| HTML5 | Web Page Structure |
| CSS3 | Styling and Design |
| JavaScript | Frontend Interactions |
| SQLite3 | Database |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
todo_list/
│
├── .gitignore
├── README.md
│
├── src/
│   ├── manage.py
│   ├── db.sqlite3
│   │
│   ├── tasks/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── tasks/
│   │   │       └── list.html
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   └── admin.py
│   │
│   └── todo/
│       ├── settings.py
│       ├── urls.py
│       ├── asgi.py
│       └── wsgi.py
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/harinip0021-ux/todo_list.git
```

### 2. Navigate to Project Folder

```bash
cd todo_list
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Linux / Fedora:

```bash
source .venv/bin/activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Navigate to Django Source Folder

```bash
cd src
```

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create Admin User

```bash
python manage.py createsuperuser
```

### 9. Run Development Server

```bash
python manage.py runserver
```

### 10. Open in Browser

Main Application:

http://127.0.0.1:8000/

Django Admin:

http://127.0.0.1:8000/admin/

## 📋 Task Management

Each task contains the following information:

- Task ID
- Task Name
- Description
- Category
- Priority
- Status
- Created At
- Updated At
- Due Date
- Completed Date

## 🎯 Project Objective

The main objective of this project is to develop a task management application using Django while learning:

- Django MVT Architecture
- Models and Database Relationships
- Django ORM
- CRUD Operations
- Forms and Validation
- Authentication
- Search and Filtering
- Pagination
- Django Admin Customization
- Git and GitHub

## 👩‍💻 Developer

**Harini P**

GitHub: [harinip0021-ux](https://github.com/harinip0021-ux)

Project Repository: [Todo List – GitHub](https://github.com/harinip0021-ux/todo_list)

## 📌 Future Improvements

- User-specific task management
- Task reminder notifications
- Calendar view
- REST API integration
- Advanced dashboard analytics

---

⭐ If you find this project useful, feel free to explore the repository!
=======
# todo_list
>>>>>>> 527f5e7 (Initial commit)
