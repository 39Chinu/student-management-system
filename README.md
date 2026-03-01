# 🎓 Student Management System

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-orange)

A command-line based **Student Management System** built with Python. This project manages Students, Teachers, and Courses using a clean modular architecture — each entity has its own dedicated module with full CRUD operations.

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [How to Use](#-how-to-use)
- [Sample Output](#-sample-output)
- [Tech Stack](#-tech-stack)
- [Known Issues & Fixes](#-known-issues--fixes)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## ✨ Features

- 👨‍🎓 **Student Management** — Add, view, and delete student records (name, age, marks)
- 👨‍🏫 **Teacher Management** — Add, view, and delete teacher records (name, subject)
- 📚 **Course Management** — Add, view, and delete courses (course name, faculty)
- 👁️ **View All Records** — See all students, teachers, and courses in one go
- ✅ **Input Validation** — Prevents empty or invalid entries
- 🗂️ **Modular Architecture** — Clean separation of concerns across files

---

## 📁 Project Structure

```
student-management-system/
│
├── mainSMS.py        # 🚀 Entry point — main menu and navigation
├── student.py        # 👨‍🎓 Student module (add, view, delete)
├── teacher.py        # 👨‍🏫 Teacher module (add, view, delete)
├── course.py         # 📚 Course module (add, view, delete)
└── __init__.py       # 📦 Package initializer
```

---

## 🚀 Getting Started

### Prerequisites
- Python **3.x** installed on your system
- No external libraries required — uses only built-in Python

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/39Chinu/student-management-system.git

# 2. Navigate into the project folder
cd student-management-system

# 3. Run the program
python mainSMS.py
```

---

## 🖥️ How to Use

When you run `mainSMS.py`, a menu appears:

```
please enter a choice
1. For Student
2. For Teacher
3. For Course
4. To See All
0. For Delete
5. Exit
```

| Option | Action | Input Required |
|--------|--------|---------------|
| `1` | Add a new student | Name, Age, Marks |
| `2` | Add a new teacher | Name, Subject |
| `3` | Add a new course | Course Name, Faculty |
| `4` | View all records | None |
| `0` | Delete menu | Choose Student / Teacher / Course |
| `5` | Exit program | None |

### Delete Submenu
When you press `0`, a sub-menu appears:
```
1. Student
2. Teacher
3. Course
```

---

## 📸 Sample Output

```
please enter a choice
1. For Student
...
enter your choice: 1

enter the student name: Chinmaya
enter students age: 20
enter students mark: 92
added Chinmaya

enter your choice: 4
[{'name': 'Chinmaya', 'age': 20, 'mark': 92}]
list is empty
list is empty
```

---

## 🛠️ Tech Stack

| Technology | Usage |
|-----------|-------|
| Python 3 | Core language |
| Modules / Packages | Modular project structure |
| Lists & Dictionaries | Data storage |
| Functions | Logic separation |
| Input Validation | Error handling |

---

## 🐛 Known Issues & Fixes

| Issue | Status |
|-------|--------|
| Delete crashes on empty list | 🔧 To be fixed — missing `return` after empty check |
| Data lost on program exit | 🔧 JSON persistence planned |
| Delete removes last item, not by name | 🔧 Search-based delete planned |

---

## 🔮 Future Improvements

- [ ] 💾 Save data to JSON files (persistence across sessions)
- [ ] 🔍 Search student / teacher by name
- [ ] 🗑️ Delete records by name instead of last entry
- [ ] 📊 Grade calculator and performance report
- [ ] 🌐 Web interface using Flask
- [ ] 🖼️ GUI version using Tkinter

---

## 👨‍💻 Author

**Chinmaya Bindhani**
🔗 [GitHub](https://github.com/39Chinu)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ **If you found this project helpful, please give it a star!**
