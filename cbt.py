question_one = """What is 2 + 2?
a) 3
b) 4
c) 5
d) 6"""

question_two = """What color is the sky on a clear day?
a) Red
b) Blue
c) Green
d) Yellow"""

question_three = """How many legs does a spider have?
a) 6
b) 7
c) 8
d) 9"""

question_four = """What sound does a cow make?
a) Meow
b) Bark
c) Moo
d) Quack"""

question_five = """What is the opposite of 'hot'?
a) Warm
b) Cold
c) Cool
d) Boiling"""

question_bank = {
    """What is 2 + 2?
a) 3
b) 4
c) 5
d) 6""": "b",
    question_two: "b",
    question_two: "b",
    question_three: "c",
    question_four: "c",
    question_five: "b",
}


score = 0

for idx, (question, correct_answer) in enumerate(question_bank.items(), start=1):
    print(f"{idx}). {question}")
    answer = input("Enter an option from a to d: ").strip().lower()
    print()

    if answer == correct_answer:
        score += 1
    

print(f"At the end of the CBT exam, you scored {score} points.")
