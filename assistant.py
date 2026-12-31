import anthropic
from input.wake_word import extract_command
from input.voice_input import listen
from input.text_input import get_input
from output.speaker import speak
from brain.llm_brain import LLMBrain
from skills.time_skill import get_time
from skills.app_launcher import open_chrome
from skills.web_search import search
from skills.calculator import safe_calculate
from skills.weather import get_weather
from skills.todo import TodoList
from skills import notes, desktop
from skills.reminders import Reminders

EXIT_PHRASES = {"exit", "quit", "bye", "goodbye"}


class Assistant:
    def __init__(self):
        self.mode = None
        self.todo = TodoList()
        self.brain = LLMBrain(self.run_tool)
        self.reminders = Reminders(self.respond)

    def choose_mode(self):
        print("How would you like to talk to your assistant?")
        print("1. Speaking (voice)")
        print("2. Chatting (text)")
        choice = input("Enter 1 or 2: ").strip()
        self.mode = "voice" if choice == "1" else "text"

    def get_command(self):
        if self.mode == "text":
            return get_input()

        woke, command = extract_command(listen())
        if not woke:
            return ""              # ignore everything else
        if not command:            # you said only "Hey Assistant"
            speak("Yes?")
            command = listen()
        return command

    def respond(self, text):
        if self.mode == "voice":
            speak(text)
        else:
            print(f"Assistant: {text}")

    def run_tool(self, name, args):
        """Called by the brain whenever Claude wants to use a skill."""
        if name == "get_time":
            return get_time()
        elif name == "open_chrome":
            return open_chrome()
        elif name == "web_search":
            return search(args["query"])
        elif name == "calculate":
            result = safe_calculate(args["expression"])
            return "Could not parse that expression." if result is None else str(result)
        elif name == "add_task":
            return self.todo.add_task(args["task"])
        elif name == "show_tasks":
            return self.todo.show_tasks()
        elif name == "remove_task":
            return self.todo.remove_task(str(args["number"]))
        elif name == "get_weather":
            return get_weather(args["city"])
        elif name == "add_note":
            return notes.add_note(args["text"])
        elif name == "show_notes":
            return notes.show_notes()
        if name == "open_app":
            return desktop.open_app(args["name"])
        if name == "close_app":
            return desktop.close_app(args["name"])
        if name == "write_in_notepad":
            return desktop.write_in_notepad(args["text"])
        if name == "spotify_search":
            return desktop.spotify_search(args["query"])
        if name == "youtube_search":
            return desktop.youtube_search(args["query"])
        if name == "media_control":
            return desktop.media_control(args["action"])
        if name == "set_reminder":
            return self.reminders.set_reminder(args["message"], args["minutes"])
        if name == "show_reminders":
            return self.reminders.show_reminders()
        return f"Unknown tool: {name}"

    def run(self):
        self.choose_mode()
        # hint = "Say 'Hey Assistant' first." if self.mode == "voice" else "Type 'exit' to quit."
        self.respond(f"Assistant ready in {self.mode} mode. Say or type 'exit' to quit.")

        while True:
            command = self.get_command()
            if not command:
                continue

            if command.strip(" .!?") in EXIT_PHRASES:
                self.respond("Goodbye!")
                break

            # try:
            #     response = self.brain.think(command)
            # except anthropic.APIError as e:
            #     print(f"[API error] {e}")
            #     response = "Sorry, I couldn't reach my brain right now."

            # self.respond(response)
            self.respond(self.brain.think(command))
