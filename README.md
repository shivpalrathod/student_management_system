# 🎓 Student Management System (Django)

Student Management System is a Django-based web application designed to manage student records digitally with full CRUD operations (Create, Read, Update, Delete).

This project allows users to add new students, view all students, edit student information, and delete records through a simple and clean web interface.  
It is mainly developed to understand Django fundamentals, database integration, and frontend–backend communication.

---
## 📌 Project Overview
The Student Management System provides a centralized dashboard where student data can be managed efficiently.  
Instead of maintaining student information manually, this application stores data in a database and displays it through a web interface.

The system includes:
- Dashboard for navigation  
- Add Student form  
- Students list with Edit and Delete options  

This project is suitable for beginners who are learning Django and want hands-on experience with real-world web development concepts.

---

## 🚀 Features
- Dashboard page
- Add new students
- View all students in table format
- Edit student details
- Delete student records
- Success message after adding student
- Clean and responsive UI
- SQLite database integration
- Django template rendering
- Modular Django app structure (`students` app)

---
## 🛠️ Tech Stack
- Python  
- Django  
- HTML  
- CSS  
- JavaScript  
- SQLite  

---
## 📸 Project Screenshots
### 🖥️ Dashboard  
Main dashboard showing options to add students and view all students.

![Dashboard](screenshots/dashboard.png)

---
### ➕ Add Student Page  
Form to enter student details such as name, email, age, and course.
![Add Student](screenshots/add_student.png)
---
### 📋 Students List  
Displays all students stored in database with Edit and Delete options.
![Students](screenshots/students.png)

## 📁 Project Structure
student_management_system/
│
├── student_management/ # Main Django project
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── students/ # Students application
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── admin.py
│ └── migrations/
│
├── templates/ # HTML templates
│ ├── base.html
│ ├── dashboard.html
│ ├── add_student.html
│ ├── edit_student.html
│ └── list_student.html
│
├── screenshots/ # Project screenshots
│ ├── dashboard.png
│ ├── add_student.png
│ └── students.png
│
├── db.sqlite3 # Database
├── manage.py # Django runner
└── README.md

---

## ⚙️ How to Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/shivpalrathod/Student_Management_System.git

2. Navigate to Project Folder 
cd student_management_system

3. Install Django
pip install django

4. Run Server
python manage.py runserver

5. Open in Browser
http://127.0.0.1:8000

## 🧠 How It Works

- User interacts with HTML templates.
- Requests are handled by Django views.
- Student data is stored in SQLite database.
- CRUD operations are performed using Django models.
- Updated data is rendered back to templates.

---

## 📌 Learning Outcomes

From this project, I learned:

- Django project structure  
- Creating Django apps  
- CRUD operations  
- URL routing  
- Models and Views  
- Template rendering  
- Database handling using SQLite  
- Frontend–backend integration  
- GitHub project management  

---

## 🔮 Future Enhancements

- User authentication (login/signup)
- Search and filter students
- Pagination
- Role-based access
- Improved UI
- Export student data
- Cloud deployment

---

## 👨‍💻 Author

Shivpal Rathod  
Computer Science Engineering Student  

---

⭐ If you like this project, feel free to star the repository!
