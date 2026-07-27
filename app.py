import os
from dotenv import load_dotenv
from google import genai
from memory import load_memory, save_memory

# Load API Key
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Load previous history
history = load_memory()

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    history.append({"role": "user", "text": user})

    prompt = ""

    for msg in history:
        prompt += f"{msg['role']}: {msg['text']}\n"

    try:
        response = client.models.generate_content(
           model="gemini-flash-latest",
            contents=prompt
        )

        reply = response.text

        print("AI:", reply)

        history.append({"role": "assistant", "text": reply})

        save_memory(history)

    except Exception as e:
        print("\n❌ Error:", e)
        print("Google server busy hai ya quota temporarily exceed hua hai.")
        continue