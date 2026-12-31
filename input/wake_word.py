WAKE_WORDS = ("hey assistant", "hey", "hi assistant", "hello assistant",)


def extract_command(text):
    """Return (woke_up, command_after_wake_word)."""
    for word in WAKE_WORDS:
        if word in text:
            return True, text.split(word, 1)[1].strip(" ,.!?")
    return False, ""