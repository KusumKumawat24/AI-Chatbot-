
# Temporary conversation memory

conversation_memory = {}

MAX_HISTORY = 10


def get_history(session_id):
    return conversation_memory.get(session_id, [])


def add_message(session_id, role, message):
    if session_id not in conversation_memory:
        conversation_memory[session_id] = []

    conversation_memory[session_id].append({
        "role": role,
        "parts": [{"text": message}]
    })

    # Keep only the latest 10 messages
    conversation_memory[session_id] = (
        conversation_memory[session_id][-MAX_HISTORY:]
    )


def clear_history(session_id):
    conversation_memory.pop(session_id, None)
