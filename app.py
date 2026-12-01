import streamlit as st
from openai import OpenAI

# Инициализация клиента OpenAI для работы с локальной Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama не требует реального ключа, но параметр нужен
)

st.title("🤖 Локальный ИИ-Ассистент Лайт Ягами")

# Инициализация истории сообщений в сессии
if "messages" not in st.session_state:
    st.session_state.messages = []

# Отображение истории сообщений при перезагрузке страницы
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Ввод пользовательского сообщения
if prompt := st.chat_input("Задайте вопрос вашей модели..."):
    # Добавляем сообщение пользователя в историю
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Генерация ответа от модели в режиме стриминга
    with st.chat_message("assistant"):
        try:
            stream = client.chat.completions.create(
                model="mlops-bot",
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                stream=True,
                temperature=0.3,
            )

            # Используем st.write_stream для красивого вывода текста по мере генерации
            response = st.write_stream(stream)
            
            # Сохраняем ответ ассистента в историю
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            st.error(f"Ошибка при обращении к Ollama: {e}")