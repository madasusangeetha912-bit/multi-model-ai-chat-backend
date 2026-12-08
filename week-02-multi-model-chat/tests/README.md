
# Multi-model AI Chat Backend

## 1. Project Overview

This project implements an interactive command-line AI chat backend
that supports multiple AI providers such as OpenAI and Gemini.

Users can select a provider, enter messages, receive normalized
responses, and exit the application safely.

## 2. Features

- Interactive command-line chat
- OpenAI and Gemini provider selection
- API key validation
- Normalized chat responses
- Independent conversation management
- Async streaming support
- Error handling
- Automated unit testing

## 3. Project Architecture

```text
User
 |
 v
Command Line Interface
 |
 v
Application Server
 |
 +------ OpenAI Provider
 |
 +------ Gemini Provider
 |
 v
Normalized Chat Response
```

### API Key Security

The API key is stored in environment variables.
The application server reads the key and sends authenticated
requests to the selected AI provider.

The API key should never be exposed to users or uploaded to GitHub.

## 4. Technologies Used

- Python 3.13
- OpenAI API
- Google Gemini API
- Python unittest
- Asyncio
- JSON
- CSV

## 5. Installation

Install the required packages:

```bash
py -m pip install openai google-genai
```

## 6. Run the Application

```bash
py chat_backend.py
```

Select a provider:

```text
openai
```

or

```text
gemini
```

Enter a message and type `exit` to stop chatting.

## 7. Run Automated Tests

```bash
py -m unittest discover -s tests -v
```

### Test Results

8 automated tests executed successfully.

- Conversation clear
- Conversation separation
- Empty response
- Interrupted stream
- Missing API key
- Three streaming chunks
- Unknown provider
- Valid mocked response

## 8. Evaluation

Refer to `evaluation.csv` for the test cases,
expected results, actual results and status.

## 9. Key Observations

1. API credentials must be configured before making API calls.
2. Independent conversation objects maintain separate message histories.
3. Async generators can combine multiple text chunks and handle interruptions.

## 10. Project Structure

```text
week-02-multi-model-chat/
|
|-- chat_backend.py
|-- config.py
|-- providers.py
|-- conversation.py
|-- streaming.py
|-- README.md
|-- evaluation.csv
|
|-- fixtures/
|   |-- responses.json
|
|-- tests/
    |-- test_chat_backend.py
```

## 11. Conclusion

This project demonstrates a multi-model AI chat backend
with provider selection, credential validation,
conversation management, streaming and automated testing.
