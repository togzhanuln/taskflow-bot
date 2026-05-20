# 🌟 TaskFlow Bot

Smart Telegram chatbot for task management, reminders and productivity tracking.

---

## 📌 Description

TaskFlow Bot helps users manage daily tasks, track deadlines, and monitor productivity in an interactive Telegram interface.

It supports:
- Task creation
- Task deletion
- Marking tasks as completed
- Pending tasks tracking
- Statistics system
- Reminder system

---

## ⚙️ Technologies Used

- Python 3.11
- pyTelegramBotAPI
- SQLite3
- Telegram Bot API

---


## 📦 Installation

### 1. Clone or download the project
If using GitHub:
```bash
git clone https://github.com/your-username/taskflow-bot.git
cd taskflow-bot
```
### 2.Create a virtual environment
```bash
python -m venv venv
```
### 3.Activate the virtual environment
```bash
source venv/bin/activate
```
### 4.Install dependencies
```bash
pip install -r requirements.txt
```
### 5. Add your bot token
```bash
BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
```
### 6. Run the bot
```bash
python main.py
```
## 💡 Examples of Chatbot Usage

### ➕ Adding a task
User:

Finish Python project

Bot:

✅ Task Added Successfully
Your task has been saved to the list 📌

### 📋 Viewing tasks
User:

📋 My Tasks


Bot:

🆔 1. Read a book

⏰ Deadline: 24.05

🆔 2. Finish Python project

⏰ No deadline

🚀 Keep going

---
### 📊 Statistics
User:

📊 Statistics

Bot:

📊 Your Statistics

📌 Total: 5

✅ Completed: 2

⏳ Pending: 3

---
### 🗑 Deleting a task
User:

🗑 Deleting a task
User:
Delete Task

Bot:

Send task ID to remove it

User:
2

Bot:
🗑 Task Deleted

The selected task was removed successfully

## 📸 Screenshots of Interface

Below are screenshots of the TaskFlow Bot interface:

### 🟢 Start menu
(Add screenshot here)

### 📋 Task list
(Add screenshot here)

### ➕ Adding a task
(Add screenshot here)

### 📊 Statistics
(Add screenshot here)