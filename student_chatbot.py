# ==========================================
# SMARTASSIST 2.0
# STUDENT ASSISTANT CHATBOT
# SAM AI TECHNOLOGIES INTERNSHIP
# ==========================================

import datetime

# KNOWLEDGE BASE

knowledge = {

    "Python": {
        "python": "Python is a high-level, interpreted programming language.",
        "variables": "Variables store data values in Python.",
        "loops": "Loops execute a block of code repeatedly. Python has for and while loops.",
        "functions": "Functions are reusable blocks of code defined using the def keyword.",
        "list": "A list is an ordered and changeable collection of elements."
    },

    "Artificial Intelligence": {
        "artificial intelligence": "AI enables machines to perform tasks that normally require human intelligence.",
        "applications of ai": "AI is used in healthcare, education, robotics, transportation and virtual assistants.",
        "types of ai": "AI is commonly classified as Narrow AI, General AI and Super AI."
    },

    "Machine Learning": {
        "machine learning": "Machine Learning allows computers to learn patterns from data.",
        "supervised learning": "Supervised learning trains a model using labelled data.",
        "unsupervised learning": "Unsupervised learning finds patterns in unlabelled data."
    },

    "Data Structures": {
        "dsa": "DSA stands for Data Structures and Algorithms.",
        "stack": "A stack follows LIFO: Last In, First Out.",
        "queue": "A queue follows FIFO: First In, First Out.",
        "tree": "A tree is a hierarchical data structure consisting of nodes."
    },

    "Mathematics": {
        "percentage": "Percentage means a number expressed as a fraction of 100.",
        "average": "Average is calculated by dividing the sum of values by their count.",
        "prime number": "A prime number is greater than 1 and has exactly two factors."
    },

    "Computer Science": {
        "operating system": "An operating system manages computer hardware and software resources.",
        "database": "A database is an organised collection of information.",
        "network": "A computer network connects devices to share information and resources."
    },

    "Web Development": {
        "html": "HTML structures web pages.",
        "css": "CSS is used to style and design web pages.",
        "javascript": "JavaScript makes web pages interactive."
    },

    "Study Assistant": {
        "study tips": "Create a realistic timetable, study in focused sessions and revise regularly.",
        "exam preparation": "Understand important concepts, practise previous questions and revise regularly.",
        "concentration": "Study in a quiet environment, remove distractions and take short breaks."
    },

    "Career Guidance": {
        "career": "Explore your interests, develop technical skills and build practical projects.",
        "projects": "Start with a problem, plan a solution, develop it and test your work.",
        "programming": "Practise programming regularly and improve your problem-solving skills."
    },

    "General Knowledge": {
        "capital of india": "New Delhi is the capital of India.",
        "largest planet": "Jupiter is the largest planet in our solar system.",
        "inventor of computer": "Charles Babbage is widely known as the father of the computer."
    }
}


# DISPLAY WELCOME SCREEN

def welcome():

    print("\n")
    print("=" * 48)
    print("              SMARTASSIST 2.0")
    print("=" * 48)
    print("          YOUR PERSONAL LEARNING PARTNER")
    print("=" * 48)

    print("\nHello! Welcome to SmartAssist.")
    print("I am here to help you learn and explore new topics.")

    name = input("\nBot: May I know your name? ").strip()

    if not name:
        name = "Student"

    print("\nBot: Nice to meet you, " + name + "! 😊")
    print("Bot: Let's make learning easier together.")

    return name


# DISPLAY MAIN MENU

def show_categories():

    print("\n")
    print("-" * 42)
    print("             EXPLORE CATEGORIES")
    print("-" * 42)

    for number, category in enumerate(knowledge, 1):
        print(str(number) + ". " + category)

    print("-" * 42)
    print("Enter a category number or name.")


# DISPLAY TOPICS

def show_topics(category):

    print("\n" + "=" * 42)
    print("         " + category.upper())
    print("=" * 42)

    topics = knowledge[category]

    for number, topic in enumerate(topics, 1):
        print(str(number) + ". " + topic.title())

    print("\nBot: Which topic would you like to learn about?")


# FIND ANSWER

def get_answer(question):

    question = question.lower().strip()

    # GREETINGS

    greetings = [
        "hi", "hello", "hey", "hii",
        "good morning", "good afternoon", "good evening"
    ]

    if question in greetings:
        return (
            "Hello again! 😊 It's nice to chat with you.\n"
            "What would you like to learn today?\n"
            "You can type 'topics' to explore my categories."
        )

    # REMOVE PUNCTUATION

    for symbol in "?!.,;:":
        question = question.replace(symbol, "")

    # CATEGORY NAMES

    category_names = {
        "python": "Python",
        "ai": "Artificial Intelligence",
        "artificial intelligence": "Artificial Intelligence",
        "machine learning": "Machine Learning",
        "ml": "Machine Learning",
        "dsa": "Data Structures",
        "data structures": "Data Structures",
        "mathematics": "Mathematics",
        "maths": "Mathematics",
        "computer science": "Computer Science",
        "web development": "Web Development",
        "study assistant": "Study Assistant",
        "study": "Study Assistant",
        "career guidance": "Career Guidance",
        "career": "Career Guidance",
        "general knowledge": "General Knowledge"
    }

    # CATEGORY SELECTION

    if question in category_names:
        category = category_names[question]

        topics = ", ".join(
            topic.title() for topic in knowledge[category]
        )

        return (
            "Welcome to " + category + "! 😊\n"
            "Here are the available topics:\n"
            + topics +
            "\nAsk me about any of these topics."
        )

    # QUESTION ALIASES

    aliases = {
        "explain python": "python",
        "tell me about python": "python",
        "what is ai": "artificial intelligence",
        "explain ai": "artificial intelligence",
        "what is ml": "machine learning",
        "explain dsa": "dsa",
        "data structures": "dsa",
        "loop": "loops",
        "function": "functions",
        "give me study tips": "study tips",
        "how to prepare for exams": "exam preparation"
    }

    question = aliases.get(question, question)

    # SEARCH KNOWLEDGE BASE

    for category in knowledge:

        for key, answer in knowledge[category].items():

            if key in question:
                return answer

    # UNKNOWN QUESTION

    return (
        "I'm still learning! I don't have an answer for that yet.\n"
        "Try asking about one of my available topics.\n"
        "Type 'topics' to see the categories."
    )


# MAIN CHATBOT

def chatbot():

    name = welcome()

    history = []

    show_categories()

    print("\nBot: You can type 'help' to see available commands.")

    while True:

        user = input("\n" + name + ": ").strip()

        if not user:
            print("\nSmartAssist: Please enter something.")
            continue

        command = user.lower()

        # EXIT

        if command == "exit":

            print("\n" + "=" * 42)
            print("SmartAssist: Thank you, " + name + "!")
            print("It was great learning with you. 😊")
            print("Keep exploring and keep learning!")
            print("=" * 42)

            break

        # HELP

        elif command == "help":

            print("\nAVAILABLE COMMANDS")
            print("topics   - Show all categories")
            print("history  - Show conversation history")
            print("date     - Show today's date")
            print("menu     - Show main menu")
            print("help     - Show commands")
            print("exit     - Close SmartAssist")

            continue

        # TOPICS

        elif command == "topics" or command == "menu":

            show_categories()
            continue

        # HISTORY

        elif command == "history":

            print("\nCONVERSATION HISTORY")

            if not history:
                print("No conversation yet.")
            else:
                for item in history:
                    print(item)

            continue

        # DATE

        elif command == "date":

            response = datetime.datetime.now().strftime(
                "Today's date is %d-%m-%Y."
            )

        # NUMBERED CATEGORY SELECTION

        elif command.isdigit() and 1 <= int(command) <= len(knowledge):

            category = list(knowledge.keys())[int(command) - 1]

            show_topics(category)
            continue

        # CATEGORY NAME SELECTION

        elif command in [
            "python", "ai", "artificial intelligence",
            "machine learning", "ml", "dsa",
            "data structures", "mathematics", "maths",
            "computer science", "web development",
            "study assistant", "study", "career guidance",
            "career", "general knowledge"
        ]:

            category_map = {
                "python": "Python",
                "ai": "Artificial Intelligence",
                "artificial intelligence": "Artificial Intelligence",
                "machine learning": "Machine Learning",
                "ml": "Machine Learning",
                "dsa": "Data Structures",
                "data structures": "Data Structures",
                "mathematics": "Mathematics",
                "maths": "Mathematics",
                "computer science": "Computer Science",
                "web development": "Web Development",
                "study assistant": "Study Assistant",
                "study": "Study Assistant",
                "career guidance": "Career Guidance",
                "career": "Career Guidance",
                "general knowledge": "General Knowledge"
            }

            show_topics(category_map[command])
            continue

        # NORMAL QUESTION

        else:

            response = get_answer(user)

        print("\nSmartAssist: " + response)

        history.append(name + ": " + user)
        history.append("SmartAssist: " + response)

        print("\nBot: Would you like to explore another topic?")
        print("Bot: Type 'topics' to explore or ask another question.")


# START APPLICATION

if __name__ == "__main__":
    chatbot()