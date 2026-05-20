from telebot.types import Message

from bot.text import *
from bot.keyboards import main_menu, tasks_menu
from services.task_service import *


def register_handlers(bot):

    user_state = {}

    # ================= START =================
    @bot.message_handler(commands=['start'])
    def start(message: Message):
        bot.send_message(
            message.chat.id,
            WELCOME_TEXT,
            reply_markup=main_menu()
        )

    # ================= MENU =================
    @bot.message_handler(commands=['menu'])
    def menu(message: Message):
        bot.send_message(
            message.chat.id,
            MENU_TEXT,
            reply_markup=main_menu()
        )

    # ================= TEXT =================
    @bot.message_handler(content_types=['text'])
    def handle_text(message: Message):

        chat_id = message.chat.id
        text = message.text

        # ================= ADD TASK =================
        if text == "➕ Add Task":

            user_state[chat_id] = {
                "step": "task"
            }

            bot.send_message(
                chat_id,
                ADD_TASK_TEXT
            )
       #MY TASKS
        elif text == "📋 My Tasks":

            try:
                tasks = get_tasks(chat_id)

                if not tasks:
                    bot.send_message(
                        chat_id,
                        "📭 No tasks found"
                    )
                    return

                msg = "📋 Your Tasks\n\n"

                for index, t in enumerate(tasks, start=1):

                    task_text = t[1]
                    deadline = t[2]

                    if deadline == "No deadline":
                        deadline_text = "No deadline"
                    else:
                        deadline_text = f"Deadline: {deadline}"

                    msg += f"🆔 {index}. {task_text}\n⏰ {deadline_text}\n\n"

                msg += "🚀 Keep going"

                bot.send_message(
                    chat_id,
                    msg,
                    reply_markup=tasks_menu()
                )

            except:
                bot.send_message(
                    chat_id,
                    "❌ Error loading tasks"
                )


        # ================= COMPLETED =================
        elif text == "🎉 Completed":

            try:
                tasks = get_tasks(chat_id)

                done_tasks = [
                    t for t in tasks if t[3] == "done"
                ]

                if not done_tasks:
                    bot.send_message(
                        chat_id,
                        "📭 No completed tasks"
                    )
                    return

                msg = "🎉 Completed Tasks\n\n"

                for index, t in enumerate(done_tasks, start=1):

                    task_text = t[1]
                    deadline = t[2]

                    if deadline == "No deadline":
                        deadline_text = "No deadline"
                    else:
                        deadline_text = f"Deadline: {deadline}"

                    msg += f"🆔 {index}. {task_text}\n⏰ {deadline_text}\n\n"

                msg += "🚀 Keep going"

                bot.send_message(chat_id, msg)

            except:
                bot.send_message(
                    chat_id,
                    "❌ Error loading completed tasks"
                )

        # ================= PENDING =================
        elif text == "⏳ Pending":

            try:
                tasks = get_tasks(chat_id)

                pending_tasks = [t for t in tasks if t[3] != "done"]

                if not pending_tasks:
                    bot.send_message(chat_id, "📭 No pending tasks")
                    return

                msg = "⏳ Pending Tasks\n\n"

                for index, t in enumerate(pending_tasks, start=1):

                    task_text = t[1]
                    deadline = t[2]

                    if deadline == "No deadline":
                        deadline_text = "No deadline"
                    else:
                        deadline_text = f"Deadline: {deadline}"

                    msg += f"🆔 {index}. {task_text}\n⏰ {deadline_text}\n\n"

                msg += "🚀 Keep going"

                bot.send_message(chat_id, msg)

            except:
                bot.send_message(chat_id, "❌ Error loading pending tasks")

        # ================= STATISTICS =================
        elif text == "📊 Statistics":

            try:
                total, done, pending = get_stats(chat_id)

                msg = (
                    "📊 Your Statistics\n\n"
                    f"📌 Total: {total}\n"
                    f"✅ Completed: {done}\n"
                    f"⏳ Pending: {pending}\n\n"
                    "Productivity Level: Strong 🚀"
                )

                bot.send_message(chat_id, msg)

            except:
                bot.send_message(
                    chat_id,
                    "❌ Error loading statistics"
                )

        # ================= REMINDERS =================
        elif text == "🔔 Reminders":

            user_state[chat_id] = {
                "step": "reminder"
            }

            bot.send_message(
                chat_id,
                "🔔 Set Reminder\n\nSend date and time in this format:\n\n25.05 18:00"
            )

        # ================= HELP =================
        elif text == "❓ Help":

            bot.send_message(
                chat_id,
                HELP_TEXT
            )

        # ================= SETTINGS =================
        elif text == "⚙️ Settings":

            bot.send_message(
                chat_id,
                SETTINGS_TEXT
            )

        # ================= BACK TO MENU =================
        elif text == "🏠 Back to Menu":

            bot.send_message(
                chat_id,
                MENU_TEXT,
                reply_markup=main_menu()
            )

        # ================= DELETE TASK =================
        elif text == "🗑 Delete Task":

            tasks = get_tasks(chat_id)

            if not tasks:
                bot.send_message(chat_id, "📭 No tasks yet")
                return

            user_state[chat_id] = {
                "step": "delete"
            }

            msg = "🗑 Delete Task\n\nSend task ID to remove it 👇\n\n📋 Your tasks:\n\n"

            for index, t in enumerate(tasks, start=1):
                msg += f"🆔 {index}. {t[1]}\n"

            bot.send_message(chat_id, msg)

        # ================= MARK DONE =================
        elif text == "✅ Mark Done":

            tasks = get_tasks(chat_id)

            if not tasks:
                bot.send_message(chat_id, "📭 No tasks yet")
                return

            user_state[chat_id] = {
                "step": "done"
            }

            msg = "Send task ID to mark as DONE 👇\n\n"

            for index, t in enumerate(tasks, start=1):
                msg += f"🆔 {index}. {t[1]}\n"

            bot.send_message(chat_id, msg)

        # ================= STATES =================
        elif chat_id in user_state:

            state = user_state[chat_id]

            # ================= ADD STEP 1 =================
            if state["step"] == "task":

                state["task"] = text
                state["step"] = "deadline"

                bot.send_message(
                    chat_id,
                    """🔔 Set Deadline

Set deadline for your task 👇

Example:
24.05
or type:
none"""
                )

            # ================= ADD STEP 2 =================
            elif state["step"] == "deadline":

                deadline = (
                    text
                    if text.lower() != "none"
                    else "No deadline"
                )

                add_task(
                    chat_id,
                    state["task"],
                    deadline
                )

                user_state.pop(chat_id)

                bot.send_message(
                    chat_id,
                    ADD_TASK_SUCCESS
                )

            # ================= DELETE STEP =================
            elif state["step"] == "delete":

                try:
                    tasks = get_tasks(chat_id)

                    visual_index = int(text) - 1

                    task_id = tasks[visual_index][0]

                    delete_task(task_id, chat_id)

                    bot.send_message(
                        chat_id,
                        """🗑 Task Deleted

            The selected task was removed successfully."""
                    )

                except IndexError:
                    bot.send_message(
                        chat_id,
                        "❌ Task number does not exist"
                    )

                except ValueError:
                    bot.send_message(
                        chat_id,
                        "❌ Please send a valid number"
                    )

                except:
                    bot.send_message(
                        chat_id,
                        "❌ Error deleting task"
                    )

                user_state.pop(chat_id)

            # ================= DONE STEP =================
            elif state["step"] == "done":

                try:
                    tasks = get_tasks(chat_id)

                    visual_index = int(text) - 1

                    task_id = tasks[visual_index][0]

                    mark_done(task_id, chat_id)

                    bot.send_message(
                        chat_id,
                        DONE_TEXT
                    )

                except IndexError:
                    bot.send_message(
                        chat_id,
                        "❌ Task number does not exist"
                    )

                except ValueError:
                    bot.send_message(
                        chat_id,
                        "❌ Please send a valid number"
                    )

                except:
                    bot.send_message(
                        chat_id,
                        "❌ Error updating task"
                    )

                user_state.pop(chat_id)

            #REMINDER STEP
            elif state["step"] == "reminder":

                try:
                    text_value = text.strip()

                    # split date and time
                    parts = text_value.split()

                    if len(parts) != 2:
                        raise ValueError

                    date_part = parts[0]
                    time_part = parts[1]

                    # simple validation
                    if ":" not in time_part or "." not in date_part:
                        raise ValueError

                    # if everything ok
                    user_state.pop(chat_id)

                    bot.send_message(
                        chat_id,
                        f"""⏰ Reminder Saved

            Date: {date_part}
            Time: {time_part}

            You will receive a notification 📬"""
                    )

                except:
                    bot.send_message(
                        chat_id,
                        """❌ Invalid format

            Please use:
            25.05 18:00"""
                    )

                # ================= UNKNOWN INPUT =================
            else:
                bot.send_message(
                    chat_id,
                    """❌ Unknown command or incorrect input

    Please choose an option from the menu 👇""",
                    reply_markup=main_menu()
                )