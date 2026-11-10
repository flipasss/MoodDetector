from transformers import pipeline

classifier = pipeline("text-classification",model="j-hartmann/emotion-english-distilroberta-base")

print("MOOD DETECTOR 🤖")
user_text = input("How are you feeling? ")

if user_text.strip() == "":
    print("Please enter a valid input.")
else:
    result = classifier(user_text)
    print("Detected emotion: " + result[0]["label"] + " (Confidence: " + str(result[0]["score"]) + ")")
