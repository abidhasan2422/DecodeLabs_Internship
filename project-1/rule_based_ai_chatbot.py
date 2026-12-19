
import string


BOT_NAME = "Axon"


# Dictionary-Based Knowledge Base
KNOWLEDGE_BASE = {
    "hello": "Hello! How can I help you today?",
    "hi": "Hi there! Welcome to Axon.",
    "hey": "Hey! Nice to meet you.",

    "how are you": "I'm doing great! Thanks for asking. How about you?",
    "i am fine": "That's wonderful! How can I assist you?",
    "what is your name": "I'm Axon, your rule-based conversational assistant.",
    "who are you": "I'm Axon, a simple chatbot built with Python.",

    "what is python": "Python is a popular, high-level programming language.",
    "what is programming": "Programming is the process of creating instructions for computers.",
    "what can you do": "I can respond to predefined questions and have simple conversations.",

    "thank you": "You're welcome! Happy to help.",
    "thanks": "My pleasure!",
    "good morning": "Good morning! Have a wonderful day.",
    "good night": "Good night! Take care.",

    "bye": "Goodbye! Have a great day!",
    "exit": "Goodbye! Thanks for chatting with Axon.",
    "quit": "See you again! Have a nice day."
}


# Fallback Responses
FALLBACK_RESPONSES = [
    "I'm sorry, I don't understand that.",
    "Could you please rephrase your question?",
    "I don't have an answer for that yet.",
    "Interesting! Can you tell me more?"
]


# Input Sanitization
def sanitize_input(user_input):
    """
    Normalize user input by converting it to lowercase,
    removing punctuation, and handling extra whitespace.
    """
    user_input = user_input.lower()
    user_input = user_input.translate(
        str.maketrans("", "", string.punctuation)
    )
    return " ".join(user_input.split())


# Generate Chatbot Response
def get_response(user_input):
    """
    Match user input against predefined knowledge base.
    Return a fallback response if no match is found.
    """
    normalized_input = sanitize_input(user_input)

    return KNOWLEDGE_BASE.get(
        normalized_input,
        FALLBACK_RESPONSES[0]
    )


# Main Chatbot Function
def start_chatbot():
    """Start and maintain the interactive chatbot session."""

    print("=" * 48)
    print(f"       Welcome to {BOT_NAME}!")
    print("  Rule-Based Conversational Assistant")
    print("=" * 48)

    print("\nType 'bye', 'exit', or 'quit' to end the conversation.\n")

    try:
        while True:
            user_input = input("You: ").strip()

            if not user_input:
                print(f"{BOT_NAME}: Please enter something.")
                continue

            normalized_input = sanitize_input(user_input)

            if normalized_input in ("bye", "exit", "quit"):
                print(f"{BOT_NAME}: {get_response(normalized_input)}")
                break

            response = get_response(user_input)
            print(f"{BOT_NAME}: {response}")

    except KeyboardInterrupt:
        print(f"\n{BOT_NAME}: Chat interrupted. Goodbye!")

    except EOFError:
        print(f"\n{BOT_NAME}: Input ended. Goodbye!")


# Entry Point
if __name__ == "__main__":
    start_chatbot()
