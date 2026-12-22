import pandas as pd

QUIZZES = {
    "Basics": [
        ("What does LAN mean?", ["Local Area Network", "Large Access Node", "Long Area Network"], 0),
        ("Which device connects different networks?", ["Switch", "Router", "Repeater"], 1)
    ],
    "Devices": [
        ("Which device connects computers in a LAN?", ["Switch", "Modem", "Printer"], 0),
        ("Which device regenerates a weak signal?", ["Router", "Repeater", "Scanner"], 1)
    ],
    "Protocols": [
        ("Which protocol is used to open web pages?", ["HTTP", "SMTP", "FTP"], 0),
        ("Which protocol is used to send email?", ["SMTP", "HTTP", "HTML"], 0)
    ]
}


def save_score(topic, score, total):
    try:
        history = pd.read_csv("history.csv")
    except FileNotFoundError:
        history = pd.DataFrame(columns=["Topic", "Score", "Total"])

    new_row = pd.DataFrame([[topic, score, total]],
                           columns=["Topic", "Score", "Total"])
    history = pd.concat([history, new_row], ignore_index=True)
    history.to_csv("history.csv", index=False)


def start_quiz(topic):
    score = 0
    questions = QUIZZES[topic]

    for number, question in enumerate(questions, 1):
        print("\n", number, question[0])
        for option_number, option in enumerate(question[1], 1):
            print(option_number, option)

        choice = int(input("Answer number: ")) - 1
        if choice == question[2]:
            print("Correct answer.")
            score = score + 1
        else:
            print("Correct answer:", question[1][question[2]])

    print("Your score:", score, "/", len(questions))
    save_score(topic, score, len(questions))


def show_history():
    try:
        history = pd.read_csv("history.csv")
        print(history)
    except FileNotFoundError:
        print("No quiz history is available.")


def main():
    while True:
        print("\nNETLEARN")
        print("1. Basics")
        print("2. Devices")
        print("3. Protocols")
        print("4. View quiz history")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            start_quiz("Basics")
        elif choice == "2":
            start_quiz("Devices")
        elif choice == "3":
            start_quiz("Protocols")
        elif choice == "4":
            show_history()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
