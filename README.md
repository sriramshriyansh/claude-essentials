# Anthropic Streaming API Example (Python)

This project demonstrates how to use the **Anthropic Python SDK** to stream Claude's responses in real time using the `messages.stream()` method.

## Prerequisites

- Python 3.8 or later
- An Anthropic API key

## Install Required Packages

Before running the script, install the required Python packages:

```bash
pip install anthropic python-dotenv
```

## Project Structure

```
.
├── claude_essentials.py
├── .env
└── README.md
```

## Set Up Your API Key

Create a `.env` file in the project directory and add your Anthropic API key:

```env
ANTHROPIC_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Anthropic API key.

## How It Works

The script:

1. Loads your API key from the `.env` file.
2. Creates an Anthropic client.
3. Prompts the user for input.
4. Sends the prompt to Claude.
5. Streams the response back to the terminal as it is generated.

## Run the Script

```bash
python claude_essentials.py
```

Example:

```text
Enter your message: Explain quantum computing in simple terms.
```

The response will be streamed to your terminal in real time.

## Code Overview

### Import Required Modules

```python
import os
from dotenv import load_dotenv
import anthropic
```

### Load Environment Variables

```python
load_dotenv()
```

Loads your API key from the `.env` file.

### Create the Anthropic Client

```python
client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)
```

Authenticates your application using your API key.

### Stream Responses

```python
with client.messages.stream(...) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```

Instead of waiting for the entire response, Claude sends small chunks of text as they are generated, creating a real-time streaming experience.

## Example Output

```text
Enter your message: Tell me a joke.

Why don't programmers like nature?

Because it has too many bugs!
```

## Resources

- Anthropic Python SDK
- Anthropic API Documentation

## License

This project is provided for educational purposes.
