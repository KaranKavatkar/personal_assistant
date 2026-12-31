# TOOLS = [
#     {
#         "name": "get_time",
#         "description": "Get the current local time.",
#         "input_schema": {"type": "object", "properties": {}},
#     },
#     {
#         "name": "open_chrome",
#         "description": "Open the web browser.",
#         "input_schema": {"type": "object", "properties": {}},
#     },
#     {
#         "name": "web_search",
#         "description": "Search Google for a query in the browser.",
#         "input_schema": {
#             "type": "object",
#             "properties": {"query": {"type": "string", "description": "What to search for"}},
#             "required": ["query"],
#         },
#     },
#     {
#         "name": "calculate",
#         "description": "Calculate ONE operation between two numbers using + - * /. For longer expressions, call this several times.",
#         "input_schema": {
#             "type": "object",
#             "properties": {"expression": {"type": "string", "description": "e.g. '12 * 4'"}},
#             "required": ["expression"],
#         },
#     },
#     {
#         "name": "add_task",
#         "description": "Add an item to the user's to-do list.",
#         "input_schema": {
#             "type": "object",
#             "properties": {"task": {"type": "string"}},
#             "required": ["task"],
#         },
#     },
#     {
#         "name": "show_tasks",
#         "description": "Show all items on the to-do list.",
#         "input_schema": {"type": "object", "properties": {}},
#     },
#     {
#         "name": "remove_task",
#         "description": "Remove a to-do item by its number in the list.",
#         "input_schema": {
#             "type": "object",
#             "properties": {"number": {"type": "integer", "description": "1-based task number"}},
#             "required": ["number"],
#         },
#     },
#     {
#         "name": "get_weather",
#         "description": "Get the current temperature and wind speed for a city.",
#         "input_schema": {
#             "type": "object",
#             "properties": {"city": {"type": "string"}},
#             "required": ["city"],
#         },
#     },
#     {
#         "name": "add_note",
#         "description": "Save a note to the notes file.",
#         "input_schema": {
#             "type": "object",
#             "properties": {"text": {"type": "string"}},
#             "required": ["text"],
#         },
#     },
#     {
#         "name": "show_notes",
#         "description": "Read back all saved notes.",
#         "input_schema": {"type": "object", "properties": {}},
#     },
# ]

def tool(name, description, params=None):
    params = params or {}
    return {
        "name": name,
        "description": description,
        "input_schema": {
            "type": "object",
            "properties": {key: {"type": kind} for key, kind in params.items()},
            "required": list(params),
        },
    }

TOOLS = [
    tool("get_time", "Get the current local time."),
    tool("open_chrome", "Open the web browser."),
    tool("web_search", "Search Google in the browser.", {"query": "string"}),
    tool("calculate", "Calculate ONE operation between two numbers, e.g. '12 * 4'.", {"expression": "string"}),
    tool("add_task", "Add an item to the to-do list.", {"task": "string"}),
    tool("show_tasks", "Show the to-do list."),
    tool("remove_task", "Remove a to-do item by its 1-based number.", {"number": "integer"}),
    tool("get_weather", "Get current temperature and wind for a city.", {"city": "string"}),
    tool("add_note", "Save a note.", {"text": "string"}),
    tool("show_notes", "Read saved notes."),
    tool("open_app", "Open a Windows app: notepad, calculator, paint, spotify, chrome, vscode.", {"name": "string"}),
    tool("close_app", "Close one of those Windows apps.", {"name": "string"}),
    tool("write_in_notepad", "Write text in a new Notepad file.", {"text": "string"}),
    tool("spotify_search", "Search for a song or artist in the Spotify app.", {"query": "string"}),
    tool("youtube_search", "Search YouTube.", {"query": "string"}),
    tool("media_control", "Control media. action: play_pause, next, previous, volume_up, volume_down, mute.", {"action": "string"}),
    tool("set_reminder", "Remind the user after some minutes. For a clock time, call get_time first and work out the minutes.", {"message": "string", "minutes": "number"}),
    tool("show_reminders", "Show pending reminders."),
]
