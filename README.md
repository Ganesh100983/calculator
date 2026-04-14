# Devin-like Coding Assistant

A Streamlit-based AI coding assistant powered by Langchain and OpenAI, capable of writing, editing, running, and debugging code in any programming language, with GitHub integration.

## Features

- **Multi-language support**: Write and run code in Python, JavaScript, Java, C++, and more.
- **File editing**: Edit existing files with precise string replacements.
- **Code execution**: Run code snippets or scripts using built-in tools.
- **Git integration**: Commit changes and push to GitHub repositories.
- **Interactive UI**: Chat-based interface using Streamlit.

## Setup

1. **Install UV** (if not already installed):
   ```
   pip install uv
   ```

2. **Clone or navigate to the project**:
   ```
   cd d:\pythonwork\CodingAssistantBot
   ```

3. **Install dependencies**:
   ```
   uv sync
   ```

4. **Set up environment variables**:
   - Copy `.env` and add your Groq API key:
     ```
     GROQ_API_KEY=gsk-your-actual-api-key
     ```

5. **Set up Git** (if using GitHub integration):
   - Initialize git if not done: `git init`
   - Add remote: `git remote add origin https://github.com/yourusername/yourrepo.git`
   - Ensure you have push access.

## Running the App

```
uv run streamlit run main.py
```

Open the provided URL in your browser to interact with the assistant.

## Usage

- Type your coding requests in the chat input, e.g., "Create a Python function to calculate factorial."
- The assistant can:
  - Generate code
  - Edit files
  - Run code
  - Debug issues
  - Commit changes to git

## System Prompt

The agent uses a custom system prompt designed to handle coding tasks across languages, emphasizing best practices and tool usage.

## Requirements

- Python 3.11+
- Groq API key
- Git (for version control features)
