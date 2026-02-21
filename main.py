import os
from dotenv import load_dotenv
from agent import parse_call_instruction
from caller import make_call

load_dotenv()

def main():
    print("Call Assistant — type your instruction and press Enter.")
    print("Format: +1xxxxxxxxxx | your message here")
    print("Example: +14031234567 | I'll be 20 minutes late")
    print("Type 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye.")
            break

        print("Parsing instruction...")
        try:
            result = parse_call_instruction(user_input)
        except Exception as e:
            print(f"Error parsing instruction: {e}\n")
            continue

        phone = result.get("phone_number")
        message = result.get("message")

        if not phone:
            print("Could not find a phone number in your message. Please include one.\n")
            continue
        if not message:
            print("Could not determine the message to deliver. Please be more specific.\n")
            continue

        print(f"\nCalling:  {phone}")
        print(f"Message:  {message}")
        confirm = input("Confirm? (y/n): ").strip().lower()
        if confirm != "y":
            print("Cancelled.\n")
            continue

        try:
            call_sid = make_call(phone, message)
            print(f"Call placed. SID: {call_sid}\n")
        except Exception as e:
            print(f"Failed to place call: {e}\n")

if __name__ == "__main__":
    main()
