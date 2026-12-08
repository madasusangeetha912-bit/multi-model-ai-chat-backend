from providers import ChatProvider
from conversation import Conversation


def main():

    print("=" * 40)
    print("      MULTI-MODEL AI CHAT BACKEND")
    print("=" * 40)

    print("\nAvailable Providers:")
    print("1. OpenAI")
    print("2. Gemini")

    provider_name = input("\nChoose provider: ").strip().lower()

    try:
        provider = ChatProvider(provider_name)

    except ValueError as error:
        print("Provider Error:", error)
        return

    conversation = Conversation()

    print("\nChat started successfully!")
    print("Type 'exit' to stop chatting.")
    print("-" * 40)

    while True:

        try:
            message = input("\nYou: ").strip()

            if message.lower() == "exit":
                print("\nChat ended. Goodbye!")
                break

            if not message:
                print("Please enter a valid message.")
                continue

            conversation.add_message("user", message)

            result = provider.generate(message)

            if result.success:
                print("\nAI:", result.text)

                conversation.add_message(
                    "assistant",
                    result.text
                )

            else:
                print("\nError:", result.error)

        except (KeyboardInterrupt, EOFError):
            print("\n\nChat interrupted. Goodbye!")
            break

        except Exception as error:
            print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()
