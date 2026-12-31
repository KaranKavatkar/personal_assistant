import threading
from datetime import datetime, timedelta


class Reminders:
    def __init__(self, notify):
        self.notify = notify      # function used to say the reminder
        self.pending = []

    def set_reminder(self, message, minutes):
        minutes = float(minutes)
        if minutes <= 0:
            return "Please give me a time in the future."

        due = datetime.now() + timedelta(minutes=minutes)
        item = (due, message)
        self.pending.append(item)

        timer = threading.Timer(minutes * 60, self._fire, args=[item])
        timer.daemon = True       # don't block the program from closing
        timer.start()
        return f"Okay, I'll remind you at {due:%I:%M %p}: {message}"

    def show_reminders(self):
        if not self.pending:
            return "You have no pending reminders."
        return "\n".join(f"{due:%I:%M %p}: {msg}" for due, msg in sorted(self.pending))

    def _fire(self, item):
        self.pending.remove(item)
        self.notify(f"Reminder: {item[1]}")