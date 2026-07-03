# Install the required packages before running this script:
# pip install anthropic python-dotenv

import os
from dotenv import load_dotenv
import anthropic

# Load environment variables from the .env file
load_dotenv()

# Create an Anthropic client using the API key stored in the environment
client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

def stream_response(prompt):
    """
    Sends the user's prompt to the Claude model and streams
    the response back to the console in real time.
    """
    with client.messages.stream(
        # Specify the Claude model to use
        model="claude-3-opus-20240229",

        # Maximum number of tokens Claude can generate
        max_tokens=1024,

        # Conversation history (just a single user message here)
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    ) as stream:

        # Print each chunk of the response as it is generated
        for text in stream.text_stream:
            print(text, end="", flush=True)


# Entry point of the program
if __name__ == "__main__":

    # Ask the user for a prompt
    user_input = input("Enter your message: ")

    # Send the prompt to Claude and stream the response
    stream_response(user_input)