from app.agent.memory import memory

memory.add_user_message("Hello")

memory.add_assistant_message("Hi!")

print(memory.get_messages())