from dotenv import load_dotenv
from transformers import pipeline

load_dotenv()

emojis = {
    "joy": "😊",
    "sadness": "😢",
    "anger": "🤬",
    "fear": "😨",
    "surprise": "😲",
    "disgust": "🤢",
    "neutral": "😐"
}

classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")

print("MOOD DETECTOR 🤖")

while True:
    user_text = input("\nHow are you feeling? ")

    if user_text.strip() == "":
        print("Please enter a valid input.")
        continue

    results = classifier(user_text, top_k=None)

    main_emotion = results[0]
    label = main_emotion["label"]
    score = main_emotion["score"] * 100

    print("\nDetected mood:")
    print(f"{emojis[label]} {label.upper()}")
    print(f"Confidence: {score:.1f}%")

    print("\nOther possibilities:")

    for emotion in results[1:]:
        label = emotion["label"]
        score = emotion["score"] * 100

        print(f"{emojis[label]} {label}: {score:.1f}%")

    again = input("\nAnalyze another text? (y/n) ")

    if again.lower() == "n":
        break

print("\nGoodbye!")