# 📦 Django File Upload & Download System

A simple yet powerful **Django + Django REST Framework** based file sharing system.

Users can:
- Upload **multiple files**
- Automatically receive a **ZIP download link**
- Copy and share the link
- View & download uploaded files from a list page

---

## ✨ Features

- 📁 Multiple file upload
- 📦 Automatic ZIP creation per upload
- 🔗 Shareable ZIP download link
- 📄 File listing page with search
- 🚀 REST API powered
- 🎯 Clean separation of HTML & API views

---

## 🖼 Screenshots

### Upload Page
![Upload Page](static/images/upload.png)


---

## 🧱 Tech Stack

- **Backend:** Django, Django REST Framework
- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Storage:** Local Media Storage
- **Archive:** Python `shutil` (ZIP)

---

## 📂 Project Structure

## Project:
    -home
        -models
        -serializers
        -urls
        -views

    -project
        -setting
        -urls

    -static
        -css
            -home
            -upload
        -images

    -templates
        -home
        -upload
    -db
    -manage.py

## Md Nahid Hossain