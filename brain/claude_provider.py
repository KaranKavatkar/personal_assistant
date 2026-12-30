import anthropic
from brain.tools import TOOLS


class ClaudeProvider:
    def __init__(self, key, model):
        self.client = anthropic.Anthropic(api_key=key, max_retries=0)
        self.model = model

    def chat(self, system, user_text, run_tool):
        messages = [{"role": "user", "content": user_text}]
        while True:
            response = self.client.messages.create(
                model=self.model, max_tokens=500, system=system,
                tools=TOOLS, messages=messages,
            )
            if response.stop_reason != "tool_use":
                return "".join(b.text for b in response.content if b.type == "text")

            messages.append({"role": "assistant", "content": response.content})
            results = [
                {"type": "tool_result", "tool_use_id": b.id,
                 "content": run_tool(b.name, b.input)}
                for b in response.content if b.type == "tool_use"
            ]
            messages.append({"role": "user", "content": results})