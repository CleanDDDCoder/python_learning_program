def send_welcome(user, sender):
    message = f"Welcome, {user['name']}!"
    return sender.send(user["email"], message)
