import csv
from pathlib import Path
from datetime import datetime

QUIZZES = {
 "Basics": [
  ("What does LAN mean?", ["Local Area Network", "Large Access Node", "Long Area Network"], 0, "A LAN connects devices in a limited area such as a school."),
  ("Which device connects different networks?", ["Switch", "Router", "Repeater"], 1, "A router forwards packets between networks.")],
 "Devices": [
  ("Which device connects devices within a LAN?", ["Switch", "Modem", "Scanner"], 0, "A switch forwards data within a local network."),
  ("Which device regenerates a weakened signal?", ["Router", "Repeater", "Printer"], 1, "A repeater regenerates signals to extend their reach.")],
 "Protocols": [
  ("Which protocol is used to transfer web pages?", ["HTTP", "SMTP", "FTP"], 0, "HTTP transfers web resources."),
  ("Which protocol sends outgoing email?", ["SMTP", "POP3", "HTTP"], 0, "SMTP is commonly used to send email between servers.")]
}
HISTORY = Path("data/attempts.csv")

def save_score(topic, score, total):
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    new_file = not HISTORY.exists()
    with open(HISTORY, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(["date", "topic", "score", "total"])
        writer.writerow([datetime.now().isoformat(timespec="minutes"), topic, score, total])

def quiz(topic):
    score = 0
    for number, (question, options, answer, explanation) in enumerate(QUIZZES[topic], 1):
        print(f"\n{number}. {question}")
        for i, option in enumerate(options, 1):
            print(i, option)
        try:
            choice = int(input("Answer number: ")) - 1
        except ValueError:
            choice = -1
        if choice == answer:
            score += 1
            print("Correct.")
        else:
            print("Correct answer:", options[answer])
        print(explanation)
    save_score(topic, score, len(QUIZZES[topic]))
    print("Result:", score, "/", len(QUIZZES[topic]))

def history():
    if not HISTORY.exists():
        print("No saved attempts.")
        return
    with open(HISTORY, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            print(row["date"], row["topic"], row["score"] + "/" + row["total"])

def main():
    topics = list(QUIZZES)
    while True:
        print("\nNETLEARN")
        for i, topic in enumerate(topics, 1):
            print(i, topic)
        print("4 History | 0 Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        elif choice == "4":
            history()
        elif choice.isdigit() and 1 <= int(choice) <= len(topics):
            quiz(topics[int(choice)-1])
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()