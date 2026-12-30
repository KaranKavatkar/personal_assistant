from google import genai
from brain.tools import TOOLS

# Gemini calls the schema "parameters" instead of "input_schema"
GEMINI_TOOLS = [
    {"type": "function", "name": t["name"], "description": t["description"],
     "parameters": t["input_schema"]}
    for t in TOOLS
]


class GeminiProvider:
    def __init__(self, key, model):
        self.client = genai.Client(api_key=key)
        self.model = model

    def chat(self, system, user_text, run_tool):
        data, previous_id = user_text, None
        while True:
            interaction = self.client.interactions.create(
                model=self.model, input=data, system_instruction=system,
                tools=GEMINI_TOOLS, previous_interaction_id=previous_id,
            )
            results = []
            for step in interaction.steps:
                if step.type == "function_call":
                    output = run_tool(step.name, step.arguments)
                    results.append({
                        "type": "function_result", "name": step.name,
                        "call_id": step.id,
                        "result": [{"type": "text", "text": output}],
                    })
            if not results:
                return interaction.output_text
            data, previous_id = results, interaction.id