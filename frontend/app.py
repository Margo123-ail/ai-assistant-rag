import streamlit as st
import httpx
import json

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="AI Assistant with RAG", layout="wide")

# Инициализация состояния сессии
if "session_id" not in st.session_state:
    # Создаём новую сессию на бэкенде
    response = httpx.post(f"{API_URL}/sessions/new")
    st.session_state.session_id = response.json()["session_id"]
    st.session_state.messages = []
    st.session_state.sessions = []

def load_sessions():
    try:
        resp = httpx.get(f"{API_URL}/sessions")
        if resp.status_code == 200:
            st.session_state.sessions = resp.json()
    except:
        st.session_state.sessions = []

def load_messages(session_id):
    try:
        resp = httpx.get(f"{API_URL}/sessions/{session_id}/messages")
        if resp.status_code == 200:
            st.session_state.messages = resp.json()
            st.session_state.session_id = session_id
    except:
        st.session_state.messages = []

def send_message(message):
    try:
        resp = httpx.post(f"{API_URL}/chat", json={
            "session_id": st.session_state.session_id,
            "message": message
        }, timeout=60)
        if resp.status_code == 200:
            data = resp.json()
            # Добавляем сообщения в состояние
            st.session_state.messages.append({"role": "user", "content": message})
            st.session_state.messages.append({"role": "assistant", "content": data["response"]})
            # Обновляем список сессий
            load_sessions()
    except Exception as e:
        st.error(f"Ошибка: {e}")

# Загружаем список сессий при старте
load_sessions()

# Боковая панель
with st.sidebar:
    st.title("📚 База знаний")
    uploaded_file = st.file_uploader("Загрузите PDF или TXT", type=["pdf", "txt"])
    if uploaded_file:
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
        with st.spinner("Индексация файла..."):
            try:
                resp = httpx.post(f"{API_URL}/upload", files=files)
                if resp.status_code == 200:
                    st.success("✅ База знаний обновлена!")
                else:
                    st.error("Ошибка загрузки")
            except:
                st.error("Не удалось соединиться с сервером")
    
    st.divider()
    st.button("🔄 Новый диалог", on_click=lambda: (
        st.session_state.clear(),
        load_sessions(),
        st.rerun()
    ), use_container_width=True)
    
    st.subheader("📜 История диалогов")
    for s in st.session_state.sessions:
        title = s["title"] if s["title"] else f"Диалог {s['id']}"
        if st.button(title, key=s["id"]):
            load_messages(s["id"])
            st.rerun()

# Основной чат
st.title("💬 AI Ассистент")
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Задайте вопрос"):
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Думаю..."):
            send_message(prompt)
            st.rerun()
