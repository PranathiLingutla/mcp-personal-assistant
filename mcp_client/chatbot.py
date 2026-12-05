
import ollama


def main():
    print("\nWelcome to your AI Personal Assistant!")
    print("Type 'exit' to quit.\n")

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI Personal Assistant. "
                "Answer questions clearly and in simple language. "
                "You can answer general questions, but do not claim "
                "to perform actions such as saving notes or managing "
                "tasks because those tools are not connected yet."
            )
        }
    ]

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Assistant: Goodbye!")
            break

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input
        })

        response = ollama.chat(
            model="llama3.2:3b",
            messages=messages
        )

        assistant_reply = response["message"]["content"]

        print("\nAssistant:", assistant_reply, "\n")

        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })


if __name__ == "__main__":
    main()
