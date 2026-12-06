import csv
from datetime import date

FILE_NAME = "Study_log.csv"
FIELDNAMES = ["date", "topic", "minutes"]
def load_studies():
    studies = []

    try:
        with open(FILE_NAME,"r",newline="",encoding="utf-8") as file:
            for row in csv.DictReader(file):
                studies.append({
                    "date": row["date"],
                    "topic": row["topic"], 
                    "minutes":int(row["minutes"]),
                            })
    except FileNotFoundError:
        return[]
    
    return studies                
def save_studies(studies):
    with open(FILE_NAME,"w",newline="",encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(studies)

def get_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid Number. Try Again.")


def show_studies(studies):
    if not studies:
        print("No studies saved yet")
        return

    print("Your studying tasks:")
    for number, study in enumerate(studies, start=1):
        print(f"{number}. [{study['date']}] {study['topic']} - {study['minutes']} min")
def show_summary(studies):
    total_minutes = sum(s["minutes"] for s in studies)
    print(f"Total sessions: {len(studies)}")
    print(f"Total hours: {total_minutes / 60:.2f}")

def main():
    studies= load_studies()

    while True:
        print("\nStudy Task Tracker")
        print("1. Add a Topic")
        print("2. Show topics")
        print("3. Total Study Time")
        print("4. Quit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            topic = input("Enter a study topic:").strip()
            if topic:
                minutes = get_positive_int("Minutes studied: ")
                studies.append({
                "date": date.today().isoformat(),
                "topic": topic,
                "minutes": minutes,
    })
                save_studies(studies)
                print("Session saved.")
        elif choice == "2":
                show_studies(studies)
            
        elif choice == "3":
             show_summary(studies)  
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Choose 1,2,3 or 4.")

    

if __name__ == "__main__":
    main()