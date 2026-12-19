# Axon – Rule-Based Conversational Assistant

**Axon** is a lightweight, interactive rule-based chatbot developed using Python. It simulates basic human-like conversations by identifying predefined user inputs and generating appropriate responses from a dictionary-based knowledge base.

The chatbot includes input normalization, continuous conversation handling, fallback responses, and graceful exit and error-handling mechanisms.

## Features

- **Rule-Based Responses:** Generates responses based on predefined user inputs and conversational patterns.
- **Input Sanitization:** Normalizes uppercase and lowercase letters, removes punctuation, and handles extra whitespace.
- **Continuous Conversation:** Maintains an interactive session using a continuous `while` loop.
- **Dictionary-Based Knowledge Base:** Organizes predefined intents and responses using Python dictionaries.
- **Fallback Mechanism:** Provides a default response when an input does not match any predefined rule.
- **Exit Commands:** Supports `bye`, `exit`, and `quit` to terminate the conversation.
- **Error Handling:** Gracefully handles keyboard interruptions (`KeyboardInterrupt`) and end-of-input (`EOFError`).

## Technologies Used

- **Programming Language:** Python 3
- **Core Concepts:** Dictionaries, Loops, Conditional Statements, Functions, String Manipulation, and Exception Handling.

## Project Structure

```text
Project-1/
│
├── rule_based_ai_chatbot.py
├── README.md

```

## Getting Started

### Prerequisites

Make sure Python 3 is installed on your system.

Check your Python version:

```bash
python --version
```

### Installation

1. Clone the repository:

```bash
git clone https://github.com/abidhasan2422/DecodeLabs_Internship.git
```

2. Navigate to the project directory:

```bash
cd project-1
```

3. Run the chatbot:

```bash
python chatbot.py
```

## Example Interaction

```text
====================================
       Welcome to Axon!
 Rule-Based Conversational Assistant
====================================

You: Hello
Axon: Hello! How can I help you today?

You: How are you?
Axon: I'm doing great! Thanks for asking.

You: What is Python?
Axon: Python is a popular, high-level programming language.

You: bye
Axon: Goodbye! Have a great day.
```



## How It Works

Axon follows a simple rule-based conversation workflow:

1. Receives input from the user.
2. Sanitizes the input by converting it to lowercase and removing unnecessary punctuation and whitespace.
3. Compares the normalized input against predefined conversational rules.
4. Returns the corresponding response if a matching rule is found.
5. Uses a fallback response if no matching rule exists.
6. Continues the conversation until the user enters an exit command.

## Learning Objectives

This project demonstrates practical implementation of fundamental Python programming concepts, including:

- Dictionary-based data management.
- String processing and input normalization.
- Conditional logic and pattern matching.
- Loop-based interactive applications.
- Exception handling and graceful program termination.
- Basic conversational system design.

## Future Improvements

Potential enhancements for future versions include:

- Adding more conversational intents and responses.
- Supporting keyword-based intent recognition.
- Implementing a graphical user interface (GUI).
- Integrating Natural Language Processing (NLP).
- Storing conversation history.
- Supporting multilingual conversations.

## License

This project is available under the MIT License. See the `LICENSE` file for details.

## Author

**Your Name**

Computer Science and Engineering

GitHub: [Your GitHub Profile](https://github.com/your-username)

---

⭐ If you find this project useful, consider giving it a star!