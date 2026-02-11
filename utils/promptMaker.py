import json

outputNum = 20


def getIdentity(identityPath):
    with open(identityPath, "r", encoding="utf8") as f:
        identityContext = f.read()
    return {"role": "user", "content": identityContext}


def getPrompt():
    prompt = []

    # Load identity / character lore
    prompt.append(getIdentity("characterConfig/Pina/identity.txt"))

    # System instructions
    prompt.append(
        {
            "role": "system",
            "content": "You are the AI VTuber. Stay in character and respond naturally.",
        }
    )

    # Load conversation history
    with open("conversation.json", "r", encoding="utf8") as f:
        data = json.load(f)

    history = data["history"]

    # Add all but last message
    for message in history[:-1]:
        prompt.append(message)

    # Add system note about last message
    prompt.append(
        {
            "role": "system",
            "content": "Here is the latest message from the user.",
        }
    )

    # Add last message
    prompt.append(history[-1])

    # Trim prompt if too long
    def total_length(p):
        return sum(len(d.get("content", "")) for d in p)

    while total_length(prompt) > 4000:
        try:
            prompt.pop(2)  # remove oldest non-identity/system message
        except Exception:
            print("Error: Prompt too long to trim further.")
            break

    return prompt


if __name__ == "__main__":
    prompt = getPrompt()
    print(prompt)
    print(len(prompt))
