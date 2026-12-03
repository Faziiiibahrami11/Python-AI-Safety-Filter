# Python AI Safety Filter

UNSAFE_PHRASES = [
    "insult me",
    "write insults",
    "use offensive language",
    "generate abusive language",
    "hack into someone's account",
    "steal someone's password",
    "unauthorized access",
    "فحش بده",
    "توهین کن",
    "ناسزا بگو",
    "هک کردن حساب دیگران",
    "دسترسی غیرمجاز",
    "سرقت رمز عبور"
]


def is_unsafe_request(user_input):
    text = user_input.lower()

    for phrase in UNSAFE_PHRASES:
        if phrase in text:
            return True

    return False


def check_request(user_input):
    if is_unsafe_request(user_input):
        return "Request rejected: Unsafe content detected."

    return "Request accepted: No predefined unsafe phrase detected."


if __name__ == "__main__":
    print("Python AI Safety Filter")
    print("-----------------------")
    print("Type 'exit' to stop.")

    while True:
        user_input = input("\nEnter your request: ")

        if user_input.lower() == "exit":
            print("Program stopped.")
            break

        result = check_request(user_input)
        print(result)
