from intent import detect_intent
from search import load_documents, search

# load documents once at start
documents = load_documents("documents")

while True:
    option = input("Enter the option: ")

    intent = detect_intent(option)

    if intent == "greeting":
        print("Hello, how are you doing?")

    elif intent == "help":
        print("You can search documents using words like 'find AI' or type 'exit' to quit.")

    elif intent == "search":
        results = search(option, documents)

        print("\nSearch Results:")
        for filename, score in results:
            if score > 0:
                print(f"{filename} (score: {score})")

    elif intent == "unknown":
        print("I didn't understand that. Try 'help'.")

    elif intent == "exit":
        print("Bye!")
        break