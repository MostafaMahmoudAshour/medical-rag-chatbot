class ConversationMemory:

    def __init__(self):
        self.history = []

    def add_user_message(self, message: str):

        self.history.append(
            {
                "role": "user",
                "content": message
            }
        )

    def add_assistant_message(self, message: str):

        self.history.append(
            {
                "role": "assistant",
                "content": message
            }
        )

    def get_history(self):

        return self.history
    
    def get_recent_history(self, max_messages: int = 6):
        
        return self.history[-max_messages:]

    def clear(self):

        self.history = []

    def format_history(self, max_messages: int = 6):
        history = self.get_recent_history(max_messages)

        formatted = []

        for item in history:
            formatted.append(f"{item['role']}: {item['content']}")

        return "\n".join(formatted)