# 🤖 MoodDetector

A small AI-powered Python project that analyzes English text and detects the emotion expressed in it.

The model runs locally using PyTorch and Hugging Face Transformers.

## ✨ Features

- Detects emotions from English text
- Shows the most likely emotion and confidence score
- Displays alternative emotion predictions
- Uses emojis for each detected emotion
- Supports analyzing multiple texts in one session
- Runs the AI model locally

## 🧠 Detected Emotions

- 😊 Joy
- 😢 Sadness
- 🤬 Anger
- 😨 Fear
- 😲 Surprise
- 🤢 Disgust
- 😐 Neutral

## 🛠️ Technologies

- Python
- PyTorch
- Hugging Face Transformers
- python-dotenv

## 🤖 Model

This project uses the Hugging Face model:

**j-hartmann/emotion-english-distilroberta-base**

The model classifies English text into seven different emotion categories.

## 🚀 Setup

Clone the repository and create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

The model will be downloaded automatically the first time the application is started.

## 💻 Example

```text
MOOD DETECTOR 🤖

How are you feeling?
> I finally finished my project and I'm really proud of it!

Detected mood:
😊 JOY
Confidence: 96.8%

Other possibilities:
😲 surprise: 1.7%
😐 neutral: 0.8%
😢 sadness: 0.3%
🤬 anger: 0.2%
🤢 disgust: 0.1%
😨 fear: 0.1%
```

## 🔒 Environment Variables

A Hugging Face token can optionally be stored in a `.env` file:

```env
HF_TOKEN=your_token_here
```

The `.env` file is excluded from Git and should never be committed.

## 🌱 Future Improvements

- Graphical user interface
- Visual emotion bars
- Support for additional languages
- Text history and statistics