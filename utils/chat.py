from openai import OpenAI
import os
import json

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
)

def chat_with_ai(messages):
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"Error communicating with AI: {e}")
        return "I'm having trouble connecting to my brain right now."

def update_history(user_input, ai_response):
    try:
        with open("conversation.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        data["history"].append({"role": "user", "content": user_input})
        data["history"].append({"role": "assistant", "content": ai_response})

        with open("conversation.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Error updating history: {e}")
