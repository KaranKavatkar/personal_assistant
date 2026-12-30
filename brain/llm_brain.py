from config import PROVIDERS
from brain.claude_provider import ClaudeProvider
from brain.gemini_provider import GeminiProvider

CLASSES = {"claude": ClaudeProvider, "gemini": GeminiProvider}

SYSTEM_PROMPT = (
    "You are a friendly personal assistant. Replies may be spoken aloud, so keep "
    "them short, with no markdown or emojis. Use the tools whenever they help."
)


class LLMBrain:
    def __init__(self, tool_runner):
        self.tool_runner = tool_runner
        self.history = []   # plain text, so every provider can share it
        self.providers = [
            (p["name"], CLASSES[p["type"]](p["key"], p["model"]))
            for p in PROVIDERS if p["key"]
        ]
        self.current = 0

    def switch(self, wanted):
        for i, (name, _) in enumerate(self.providers):
            if name == wanted:
                self.current = i
                return f"Switched to {name}."
        return f"I don't have a key for {wanted}."

    def think(self, user_text):
        if user_text.startswith("switch to "):
            return self.switch(user_text.replace("switch to ", "").strip(" .!"))
        if not self.providers:
            return "No API key found. Please check your .env file."

        system = SYSTEM_PROMPT
        if self.history:
            system += "\nRecent conversation:\n" + "\n".join(self.history[-20:])

        done = []   # results of tools already run for this command

        def run_tool(name, args):
            try:
                output = str(self.tool_runner(name, args))
            except Exception as e:
                output = f"Tool failed: {e}"
            done.append(output)
            return output

        for _ in range(len(self.providers)):
            name, provider = self.providers[self.current]
            try:
                reply = provider.chat(system, user_text, run_tool)
                self.history += [f"User: {user_text}", f"Assistant: {reply}"]
                return reply
            except Exception as e:
                print(f"[{name} failed] {e}")
                self.current = (self.current + 1) % len(self.providers)
                if done:   # don't repeat actions, e.g. adding a task twice
                    return " ".join(done)

        return "All my API keys failed. Please check your limits or internet."