# Social Media Platform

A web-based social media application developed using Python and Django. It allows users to connect with friends, share posts, interact through likes and comments, and receive notifications.

## 🚀 Features

- User Registration and Login
- User Profile Management
- Create Posts with Images
- News Feed
- Like and Unlike Posts
- Comment on Posts
- Search Users
- Send, Accept and Reject Friend Requests
- Friends List
- Notifications for Likes, Comments and Friend Requests
- Mark Notifications as Read

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| Django REST Framework | API Development |
| SQLite | Database |
| HTML | Frontend Structure |
| CSS | Styling |
| JavaScript | Frontend Functionality |
| Git & GitHub | Version Control |

## 📁 Project Structure

```text
Social_Media_Platform/
│
├── api/
├── friends/
├── notifications/
├── posts/
├── users/
├── social_platform/
├── media/
├── manage.py
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kamblesakshi/Social_Media_Platform.git
```

### 2. Navigate to the Project Folder

```bash
cd Social_Media_Platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows CMD:

```cmd
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install Django==6.1.3 djangorestframework==3.18.3
```

### 6. Configure Environment Variable

Set your own Django secret key in the `DJANGO_SECRET_KEY` environment variable before running the application.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

### 9. Open in Browser

```text
http://127.0.0.1:8000/
```

## 👩‍💻 Author

**Sakshi Dnyaneshwar Kamble**

GitHub: [Kamblesakshi](https://github.com/Kamblesakshi)

## 📌 Project Repository

[Social Media Platform - GitHub](https://github.com/Kamblesakshi/Social_Media_Platform)