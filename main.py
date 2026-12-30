
# def get_input():
#     # Get text command from user
#     return input("You: ").strip().lower()

# def decide_action(command):
#     # Very simple keyword-based intent matching
#     if "time" in command:
#         return "get_time"
#     elif "open" in command and "chrome" in command:
#         return "open_chrome"
#     elif "search" in command:
#         return "web_search"
#     elif "exit" in command or "quit" in command:
#         return "exit"
#     elif "calculate" in command or "calc" in command:
#         return "calculator"
#     else:
#         return "unknown"

# def run_action(action, command):
#     # Perform the action/skills and return a response
#     if action == "get_time":
#         from datetime import datetime
#         now = datetime.now().strftime("%I:%M %p")
#         return f"It's currently {now}."
#     elif action == "open_chrome":
#         import webbrowser
#         webbrowser.open("https://google.com")
#         return "Opening Chrome for you."
#     elif action == "web_search":
#         import webbrowser
#         query = command.replace("search", "").strip()
#         webbrowser.open(f"https://www.google.com/search?q={query}")
#         return f"Searching for '{query}'."
    # elif action == "calculator":
    #     expression = command.replace("calculate", "").replace("calc", "").strip()
    #     try:
    #         result = eval(expression, {"__builtins__": {}}, {})
    #         return f"The answer is {result}"
    #     except Exception:
    #         return "I couldn't understand that expression. Try something like 'calculate 5 + 3'."
#     elif action == "exit":
#         return "EXIT"
#     else:
#         return "Sorry, I didn't understand that."

# def main():
#     print("Assistant ready. Type 'exit' to quit.\n")
#     while True:
#         command = get_input()
#         action = decide_action(command)
#         response = run_action(action, command)
#         if response == "EXIT":
#             print("Assistant: Goodbye!")
#             break
#         print(f"Assistant: {response}")

# if __name__ == "__main__":
#     main()









# from input.voice_input import listen
# from input.text_input import get_input
# from output.speaker import speak
# from brain.intent_parser import decide_action
# from skills.time_skill import get_time
# from skills.app_launcher import open_chrome
# from skills.web_search import search
# # from skills.calculator import safe_calculate
# from skills import todo
# from skills.weather import get_weather
# from skills import notes

# def choose_mode():
#     print("How would you like to talk to your assistant?")
#     print("1. Speaking (voice)")
#     print("2. Chatting (text)")
#     choice = input("Enter 1 or 2: ").strip()
#     return "voice" if choice == "1" else "text"

# def get_command(mode):
#     return listen() if mode == "voice" else get_input()

# def respond(mode, text):
#     if mode == "voice":
#         speak(text)
#     else:
#         print(f"Assistant: {text}")

# def run_action(action, command):
#     if action == "get_time":
#         return get_time()
#     elif action == "open_chrome":
#         return open_chrome()
#     elif action == "web_search":
#         query = command.replace("search", "").strip()
#         return search(query)
#     elif action == "calculator":
#         expression = command.replace("calculate", "").replace("calc", "").strip()
#         try:
#             result = eval(expression, {"__builtins__": {}}, {})
#             return f"The answer is {result}"
#         except Exception:
#             return "I couldn't understand that expression. Try something like 'calculate 5 + 3'."
#     elif action == "add_task":
#         task = command.replace("add task", "").replace("add todo", "").strip()
#         return todo.add_task(task)
#     elif action == "show_tasks":
#         return todo.show_tasks()
#     elif action == "remove_task":
#         text = command.replace("remove task", "").replace("delete task", "").strip()
#         return todo.remove_task(text)
#     elif action == "get_weather":
#         city = command.replace("weather in", "").replace("weather", "").strip()
#         return get_weather(city)
#     elif action == "add_note":
#         text = command.replace("add note", "").replace("note down", "").strip()
#         return notes.add_note(text)
#     elif action == "show_notes":
#         return notes.show_notes()
#     elif action == "exit":
#         return "EXIT"
#     else:
#         return "Sorry, I didn't understand that."

# def main():
#     mode = choose_mode()
#     respond(mode, f"Assistant ready in {mode} mode. Say or type 'exit' to quit.")

#     while True:
#         command = get_command(mode)
#         if not command:
#             continue

#         action = decide_action(command)
#         response = run_action(action, command)

#         if response == "EXIT":
#             respond(mode, "  Goodbye!, You may have a nice day ahead... ")
#             break
#         respond(mode, response)

# if __name__ == "__main__":
#     main()







from assistant import Assistant

if __name__ == "__main__":
    Assistant().run()
