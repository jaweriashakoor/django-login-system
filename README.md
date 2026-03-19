
🔐 Django User Authentication & Profile System
🔍 Project Overview
A streamlined User Management and Profile System built with Django and Django Rest Framework (DRF). This project focuses on structured data handling, featuring custom models for user credentials, extended profiles, and a tagging system. It utilizes REST Serializers to handle data validation and complex model relationships efficiently.

💡 Key Achievement: Implemented a dual-layer serialization strategy using both manual serializers.Serializer for granular control and serializers.ModelSerializer for automated, efficient data mapping.

✨ Features
👤 Extended User Profiles – Custom Profile and Credentials models to store detailed user metadata beyond the default Django user.

🏷️ Tagging System – A flexible Tag model and serializer to categorize users or content dynamically.

🛠️ Advanced Serialization – Custom create() methods in serializers to handle complex data logic and validation during API requests.

📂 Media Handling – Configured to manage and store user-uploaded profile images securely.

🏗️ Clean Architecture – Separated logic into accounts (core settings) and loginpage (app logic) for better scalability.

🛠️ Tech Stack
Framework: Django 5.1

API Engine: Django Rest Framework (DRF)

Database: SQLite (Development) / PostgreSQL (Production ready)

Environment: Virtual Environment (.venv) for isolated dependency management.

📦 Installation & Usage
Clone the repository

Bash

git clone https://github.com/jaweriashakoor/django-login-system.git
cd django-login-system
Set up the Virtual Environment

Bash

python -m venv .venv
# Activate on Windows:
.venv\Scripts\activate
Install Dependencies

Bash

pip install django djangorestframework
Apply Migrations

Bash

python manage.py migrate
Run the Server

Bash

python manage.py runserver
How to push this update:
Open your README.md file in VS Code.

Paste the content above into the file and Save.

Run these commands in your terminal:

PowerShell

git add README.md
git commit -m "Update README with professional badges"
git push origin main
