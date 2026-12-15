
# 🤖 AI Chatbot – ChatGPT-like Web Application

A conversational AI chatbot built using Python, Flask, Hugging Face Transformers, and BlenderBot. This project demonstrates how to integrate a pretrained language model with a web-based frontend to create an interactive chatbot application.

## 📸 Application Preview

![AI Chatbot Screenshot](screenshots/chatbot.png)

*The chatbot provides a simple web interface for interacting with an AI language model.*

## ✨ Features

- Interactive web-based chatbot interface.
- Pretrained BlenderBot language model.
- Flask backend for handling user messages.
- Conversation history to maintain conversational context.
- Real-time communication between frontend and backend.
- Loading animation while generating responses.
- Responsive dark-themed user interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Hugging Face Transformers | Language model integration |
| BlenderBot 400M Distill | Conversational AI model |
| PyTorch | Deep learning framework |
| HTML | Frontend structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |

## 📂 Project Structure

```text
Chatbot/
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── script.js
│   ├── Bot_logo.png
│   ├── Error.png
│   └── user.jpeg
│
├── templates/
│   └── index.html
│
├── chatbot.py
├── chatbot_llm.py
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/BinayRajThapa/Chatbot.git
```

### 2. Navigate to the project directory

```bash
cd Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv my_env
```

### 4. Activate the virtual environment

**Windows:**

```bash
my_env\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Visit the following address in your browser:

```text
http://127.0.0.1:5000/
```

The BlenderBot model will be downloaded automatically the first time the application runs.

## 🧠 Model Information

This project uses **facebook/blenderbot-400M-distill**, a distilled conversational language model available through Hugging Face Transformers.

The model is relatively lightweight compared to modern large language models, making it suitable for experimenting with locally running conversational AI applications.

## 🚧 Current Status and Future Improvements

The core chatbot application is functional, including model integration, Flask API communication, conversation history, and the web interface.

However, the project is still a work in progress.

Since the application currently uses a relatively small pretrained model, some responses may occasionally be generic, repetitive, or contextually inaccurate.

Future improvements may include:

- Integrating more capable language models.
- Improving response relevance and conversational quality.
- Enhancing conversation memory.
- Adding additional chatbot features and customization.

## 🎯 Learning Objectives

Through this project, I explored:

- Working with pretrained language models.
- Using Hugging Face Transformers.
- Building conversational AI applications.
- Integrating Python models with Flask.
- Connecting frontend and backend components.
- Managing conversational context and chat history.

---

⭐ If you find this project interesting, feel free to explore the repository!
