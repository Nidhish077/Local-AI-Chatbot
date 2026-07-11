# Local AI Chatbot using Ollama

This project is a simple AI chatbot that runs completely on your local machine using **Ollama**, **Python**, and **Streamlit**. The goal of this project was to understand how local Large Language Models (LLMs) can be integrated into a web application without relying on cloud APIs or paid services.
The chatbot provides a clean chat interface where users can interact with locally installed Ollama models.

## Features

- Interactive chat interface built with Streamlit
- Supports locally installed Ollama models
- Runs completely offline
- Maintains conversation history during a session
- Option to clear the chat history
- Lightweight and easy to set up

## Tech Stack

- Python
- Streamlit
- Ollama

## Getting Started

### Prerequisites

Before running the project, make sure you have:

- Python 3.10 or above
- Ollama installed on your system
- At least one Ollama model downloaded 

### Installation

1. Clone this repository.

```bash
git clone https://github.com/<your-username>/Local-Ollama-Chatbot.git
```

2. Navigate to the project folder.

```bash
cd Local-Ollama-Chatbot
```

3. Install the required Python packages.

```bash
pip install -r requirements.txt
```

4. Make sure the Ollama service is running and that you have downloaded a model.

Example:

```bash
ollama pull llama3
```

5. Start the Streamlit application.

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

## Project Structure

```
Local-Ollama-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## What I Learned

While building this project, I gained hands-on experience with:

- Building web applications using Streamlit
- Running Large Language Models locally using Ollama
- Managing chat sessions in Streamlit
- Connecting Python applications with local AI models
- Using Git and GitHub for version control

## Future Improvements

Some features I plan to add in future versions include:

- Support for multiple Ollama models
- Streaming responses
- PDF question answering (RAG)
- Export chat history
- Dark mode
- Improved user interface

## License

This project is open-source and is available under the MIT License.