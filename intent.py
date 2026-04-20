def detect_intent(user_input):
    user_input = user_input.lower()
    words = user_input.split()

    if ("exit" in words):
        return "exit"
    elif ("search" in words or "find" in words or "show" in words):
        return "search"
    elif ("help" in words):
        return "help"
    elif ("hi" in words or "hello" in words ):
        return "greeting" 
    else:
        return "unknown"