def main():
    subjects=[]
    while True:
        lesson=get_subject()
        subjects.append(lesson)
        while True:
            answer=input("Do you want to add another subject? y/n ").strip().lower()
            if answer in ("y", "n"):
                break
            print("Please enter 'y' or 'n'.")
        if answer=="n" and len(subjects)>=2:
            break
        elif len(subjects)<2 and answer=="n":
            print("You should enter at least 2 subjects.")
    for subject in subjects:
        subject["urgency"]=calculate_urgency(subject["difficulty"], subject["hours"], subject["material"])
    ranked=rank_subjects(subjects)
    for i, subject in enumerate(ranked, start=1):
        print(f"{i}. {subject['name']}: {subject['urgency']:.2f}")



def get_subject():
    while True:
        subject=input("Enter the name of the subject:").strip()
        if subject:
            break
        print("Subject name cannot be empty")
    difficulty=get_number(("Enter the difficulty level of the subject between 1-10:"), 1, 10)
    hours=get_number(("How many hours do you have to study?"), 0.1)
    material=get_number(("Enter the number of pages you should study:"), 0.1)
    return {
        "name": subject,
        "difficulty": difficulty,
        "hours": hours,
        "material": material,
    }

def get_number(prompt, minimum, maximum=None):
    while True:
        try:
            value=float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if not is_valid(value, minimum, maximum):
            print("Value is out of range.")
            continue
        return value


def is_valid(value, minimum, maximum=None):
    if minimum is not None and value<minimum:
        return False
    if maximum is not None and value>maximum:
        return False
    return True


def calculate_urgency(difficulty, hours, material):
    return (difficulty*material)/hours


def rank_subjects(subjects):
    return sorted(subjects, key=lambda subject:subject["urgency"], reverse=True)


if __name__ == "__main__":
    main()
