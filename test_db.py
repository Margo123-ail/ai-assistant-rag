from backend.db.sqlite_crud import init_db, create_session, add_message, get_messages, get_all_sessions

# Инициализация базы данных (создаст файл chat_history.db)
init_db()

# Создаём новую сессию
session_id = create_session("Тестовый диалог")
print(f"Создана сессия с ID = {session_id}")

# Добавляем два сообщения
add_message(session_id, "user", "Привет!")
add_message(session_id, "assistant", "Здравствуйте! Чем могу помочь?")

# Получаем сообщения сессии
messages = get_messages(session_id)
print("Сообщения в сессии:")
for msg in messages:
    print(f"{msg['role']}: {msg['content']}")

# Получаем список всех сессий
sessions = get_all_sessions()
print("\nВсе сессии:")
for s in sessions:
    print(f"ID={s['id']}, Title={s['title']}, Created={s['created_at']}")