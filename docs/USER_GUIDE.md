# BloomSpace – Social Media Platform
## User Guide and Project Documentation

**Project:** BloomSpace – Social Media Platform  
**Developer:** Sakshi Dnyaneshwar Kamble  
**Backend:** Python, Django, Django REST Framework  
**Frontend:** HTML, CSS, JavaScript  
**Database:** SQLite (development configuration)  
**Repository:** https://github.com/Kamblesakshi/Social_Media_Platform

---

## 1. Introduction

BloomSpace is a Django-based social media platform that allows users to create accounts, manage profiles, publish posts, interact with other users, build friendships, and receive notifications. Its interface uses a dark black-and-burgundy visual theme.

## 2. Project Objectives

- Build a web-based social media application using Python and Django.
- Provide user registration, authentication, and profile management.
- Allow users to publish and manage posts.
- Support likes, comments, replies, and post sharing.
- Provide a friend-request workflow.
- Notify users about relevant social interactions.
- Organize the application into reusable Django apps.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Web application framework |
| Django REST Framework | REST API framework included in the project |
| SQLite | Development database |
| HTML | Page structure |
| CSS | Styling |
| JavaScript | Frontend interactions |
| Git | Version control |
| GitHub | Source-code hosting |

**Note:** The current development configuration uses SQLite. Production hosting and a production database are outside the scope of this guide.

## 4. Main Features

### 4.1 User Registration and Authentication
- New users can register for an account.
- Registered users can log in and log out.
- User-specific actions require authentication.

### 4.2 User Profiles
- Users have profile pages and can edit profile information.
- Users can add a biography and location.
- Users can upload a profile picture and cover photo.
- Profile pages display user information and posts.

### 4.3 Posts
- Authenticated users can create posts.
- Posts can include images.
- Users can edit or delete their own posts.
- The home page displays the feed of posts.

### 4.4 Likes
- Users can like and unlike posts.
- The interface displays like information, including usernames where available.

### 4.5 Comments and Replies
- Users can comment on posts.
- Users can reply to comments.
- Users can edit or delete their own comments and replies.

### 4.6 Post Sharing
- Users can share posts.
- The application tracks shares and displays a share count.
- Sharing does not create a separate repost in the feed.

### 4.7 Friends System
- Users can search for other users.
- Users can send friend requests.
- Recipients can accept or reject incoming requests.
- Users can view their friends list.

### 4.8 Notifications
Notifications inform users about friend requests, accepted requests, likes, comments, and replies. Users can view notifications and mark them as read. The application also displays unread notification information.

## 5. How to Run the Application Locally

These instructions describe the local Django development workflow on Windows.

1. Install Python and ensure it is available from Command Prompt.
2. Open Command Prompt or the VS Code terminal.
3. Navigate to the project directory:

   ```cmd
   cd /d "C:\Users\Admin\OneDrive\Desktop\Social_Media_Platform"
   ```

4. Activate the existing virtual environment:

   ```cmd
   venv\Scripts\activate
   ```

5. Install the project's dependencies if they are not already installed. Use the project's dependency list if one is provided.
6. Apply database migrations:

   ```cmd
   python manage.py migrate
   ```

7. Start the Django development server:

   ```cmd
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/` in your browser.

**Note:** Change the folder path if the project is stored elsewhere. The local database and uploaded media are not included in the GitHub source repository.

## 6. How to Use BloomSpace

### 6.1 Create an Account and Log In
1. Open the application in a browser.
2. Navigate to the registration page.
3. Enter the requested details and submit the form.
4. Log in with the registered account.

### 6.2 Update Your Profile
1. Open your profile page.
2. Choose the edit-profile option.
3. Update the available profile details.
4. Upload a profile picture or cover photo if desired.
5. Save the changes.

### 6.3 Create and Manage Posts
1. Open the home/news-feed page.
2. Enter content in the post form.
3. Attach an image if required.
4. Submit the post.
5. Use the available edit or delete actions to manage your own posts.

### 6.4 Interact With Posts
1. Use the like action to like or unlike a post.
2. Add a comment using the comment form.
3. Reply to an existing comment.
4. Use the share action to share a post.

### 6.5 Manage Friends
1. Open user search.
2. Search for another user.
3. Send a friend request.
4. Open friend requests to review incoming requests.
5. Accept or reject a request.
6. Open the friends list to view connected users.

### 6.6 View Notifications
1. Open the notifications page.
2. Review notifications about social activity.
3. Mark notifications as read where the option is available.

## 7. Django Application Organization

| Directory | Responsibility |
|---|---|
| `social_platform/` | Main Django project configuration and URL routing |
| `users/` | User registration, login, profiles, and related pages |
| `posts/` | Posts, comments, replies, likes, and sharing |
| `friends/` | User search, friend requests, and friends list |
| `notifications/` | Notification records and notification display |
| `api/` | API-related application code |
| `manage.py` | Django command-line utility |
| `media/` | User-uploaded media during local development |
| `db.sqlite3` | Local development database |

The project contains Django migrations for tracking database schema changes.

## 8. Data and Media

- SQLite is used by the current local development configuration.
- Django migrations define and update the database schema.
- Uploaded post images and profile images are stored under the configured media directory during local development.
- The local database and media directory are not included in the GitHub repository.
- When setting up the project on another computer, run migrations to create the database schema. Existing local user accounts and uploaded media are not automatically included in the source repository.

## 9. Security and Access Control

The application includes authentication and ownership checks for user-specific actions. Users should only edit or delete content they own.

The Django secret key is read from the `DJANGO_SECRET_KEY` environment variable rather than being written directly into the source code.

Do not publish secret keys, passwords, local database files, private user data, or uploaded media containing personal information.

## 10. Testing and Verification

During development, the following areas were manually exercised:

- Registration, login, and logout.
- Profile viewing and editing.
- Post creation and management.
- Likes, comments, replies, and sharing.
- Friend request sending and acceptance/rejection.
- Notifications.
- Ownership and permission checks.

The Django system check was run successfully, and database migrations were brought up to date. These are development checks, not a claim of a formal automated test suite or production security audit.

## 11. Current Project Scope

- The project source code has been pushed to GitHub.
- The GitHub repository was subsequently changed to private.
- The application is a local development project and is not documented here as a publicly deployed website.
- The local database and media uploads are not part of the GitHub source repository.

## 12. Future Enhancements

Possible future improvements include:
- Automated unit and integration tests.
- Additional API documentation.
- Production database configuration.
- Production media storage.
- Deployment and monitoring.
- Further accessibility and mobile usability testing.

## 13. Conclusion

BloomSpace demonstrates the development of a social media application using Python and Django. It brings together authentication, profiles, posts, likes, comments, replies, sharing, friend requests, and notifications.

The project provides practical experience with Django application structure, database models and migrations, user authentication, media uploads, frontend templates, and version control with Git and GitHub.

---

**Author:** Sakshi Dnyaneshwar Kamble  
**Project:** BloomSpace – Social Media Platform  
**GitHub:** https://github.com/Kamblesakshi/Social_Media_Platform
