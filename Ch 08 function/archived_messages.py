def send_messages(messages, sent_messages):
    while messages:
        current_message = messages.pop(0)
        print(f"Sending: {current_message.upper()}")
        sent_messages.append(current_message)


sent_messages = []
messages = ["i love anime", "manga froshian is god",
            "lets go eat some pizza", "fuck homework"]
send_messages(messages[:], sent_messages)
print(messages, "\n", sent_messages)
