from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(
        KeyboardButton("➕ Add Task"),
        KeyboardButton("📋 My Tasks")
    )

    markup.add(
        KeyboardButton("🎉 Completed"),
        KeyboardButton("⏳ Pending")
    )

    markup.add(
        KeyboardButton("📊 Statistics"),
        KeyboardButton("🔔 Reminders")
    )

    markup.add(
        KeyboardButton("⚙️ Settings"),
        KeyboardButton("❓ Help")
    )

    return markup


def tasks_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(
        KeyboardButton("✅ Mark Done"),
        KeyboardButton("🗑 Delete Task")
    )

    markup.add(
        KeyboardButton("🏠 Back to Menu")
    )

    return markup